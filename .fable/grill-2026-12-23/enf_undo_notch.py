"""Can the trace be read inside the notch, or the notch undone? (ADR-0013, grill G9). Needs numpy.
Run: python3 .fable/grill-2026-12-23/enf_undo_notch.py code/target/debug/subrosa-enf EMPTY_DIR"""
import numpy as np, struct, subprocess, sys, re, os, concurrent.futures as cf
B,D=sys.argv[1:3]; R=8000; SEC=120; N=SEC*R; t=np.arange(N)/R
def mk(seed,lvl):
    r=np.random.default_rng(seed); w=np.cumsum(r.standard_normal(SEC+2)); w-=np.linspace(w[0],w[-1],len(w)); w=(w-w.mean())/w.std()*.02
    f=np.interp(t,np.arange(SEC+2),w); ph=2*np.pi*np.cumsum(60+f)/R
    return .01*r.standard_normal(N)+lvl*(np.sin(ph)+np.sin(2*ph+1)+np.sin(3*ph+2)), f
def save(p,x,fl):
    raw=(x.astype('<f4') if fl else np.round(x*32767).astype('<i2')).tobytes(); w=4 if fl else 2
    open(p,"wb").write(b"RIFF"+struct.pack("<I",36+len(raw))+b"WAVEfmt "+struct.pack("<IHHIIHH",16,3 if fl else 1,1,R,R*w,w,w*8)+b"data"+struct.pack("<I",len(raw))+raw)
def load(p,fl):
    b=open(p,"rb").read()[44:]; return np.frombuffer(b,'<f4').astype(float) if fl else np.frombuffer(b,'<i2')/32768
def corr(x,f,k,eps,c):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(N,1/R); m=abs(q-k*60)<k*.4; Y=np.zeros(len(X),complex); Y[m]=X[m]
    if eps:
        w=2*np.pi*q[m]/R; w0=2*np.pi*k*c/R; a=np.sin(w0)/(2*c); z=np.exp(-1j*w)
        H=abs((1-2*np.cos(w0)*z+z*z)/((1+a)-2*np.cos(w0)*z+(1-a)*z*z))**4; Y[m]*=H/(H*H+eps*eps)
    z=(np.fft.irfft(Y,N)*np.exp(-2j*np.pi*k*60*t)).reshape(-1,2000).mean(1); w=32; h=np.hanning(w)
    F=np.linspace(-.12*k,.12*k,241); E=np.exp(-2j*np.pi*np.outer(F,np.arange(w)/4)); I=range(0,len(z)-w,4)
    tr=[F[np.argmax(abs(E@(z[i:i+w]*h)))]/k for i in I]; tt=[f[i*2000:(i+w)*2000].mean() for i in I]
    return 0 if np.std(tr)==0 else np.corrcoef(tr,tt)[0,1]
def job(a):
    seed,fl,lvl=a; x,f=mk(seed,lvl); p=f"{D}/{seed}{fl}{lvl}"; save(p+".wav",x,fl)
    if os.path.exists(p+".o.wav"): os.remove(p+".o.wav")
    s=subprocess.run([B,"scrub",p+".wav",p+".o.wav"],capture_output=True,text=True); c=float(re.search(r"of ([\d.]+) Hz\n",s.stdout).group(1))
    y=load(p+".o.wav",fl); g=[max(corr(y,f,k,e,c+d) for k in(1,2,3)) for e in(1e-6,1e-5,1e-4,1e-3) for d in(0,)]
    return fl,lvl,s.returncode,max(corr(x,f,k,0,60) for k in(1,2,3)),max(corr(y,f,k,0,60) for k in(1,2,3)),g
J=[(s,fl,l) for fl in(0,1) for l in(.02,.002) for s in range(4)]
print("format  hum    exits  before  scrubbed  undone at gain limit 1e-6 / 1e-5 / 1e-4 / 1e-3   (medians of 4)")
with cf.ThreadPoolExecutor(4) as ex: Rz=list(ex.map(job,J))
for fl in(0,1):
    for l in(.02,.002):
        r=[z for z in Rz if z[0]==fl and z[1]==l]; md=lambda i:np.median([z[i] for z in r])
        print(f"{'float32' if fl else 'int16  '} {l:<6} {[z[2] for z in r]} {md(3):.2f}  {md(4):.2f}   ",np.round(np.median([z[5] for z in r],axis=0),2))
