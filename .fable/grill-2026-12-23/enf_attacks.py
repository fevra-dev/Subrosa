"""Break attempts against subrosa-enf (ADR-0013 grill), written for the tool at 71c516d. Needs numpy; synthetic audio only.
Build: (cd code && cargo build --release -p subrosa-enf)
Run: python3 .fable/grill-2026-12-23/enf_attacks.py code/target/release/subrosa-enf EMPTY_DIR"""
import numpy as np, struct, subprocess, sys, concurrent.futures as cf
B=sys.argv[1]; W=sys.argv[2]; R=8000; rng=np.random.default_rng(7)
def wander(n,f0,amp=.02):
    w=np.cumsum(rng.standard_normal(n//R+2)); w=(w-w.mean())/(w.std()+1e-9)*amp
    return f0+np.interp(np.arange(n)/R,np.arange(len(w)),w)
def hum(sec,f0,ks,a=.02,amp=.02):
    n=sec*R; ph=2*np.pi*np.cumsum(wander(n,f0,amp))/R
    return sum(a*np.sin(k*ph+k) for k in ks)
def nz(sec,a=.01): return a*rng.standard_normal(sec*R)
def save(name,chs,flt=False,rate=R):
    x=np.stack(chs,1); raw=(x.astype('<f4') if flt else (np.clip(x,-1,1)*32767).round().astype('<i2')).tobytes(); w=4 if flt else 2; c=x.shape[1]
    open(f"{W}/{name}.wav","wb").write(b"RIFF"+struct.pack("<I",36+len(raw))+b"WAVEfmt "+struct.pack("<IHHIIHH",16,3 if flt else 1,c,rate,rate*c*w,c*w,w*8)+b"data"+struct.pack("<I",len(raw))+raw)
D=40
save("control_hum",[hum(D,60,[1,2,3])+nz(D)])
save("control_clean",[nz(D)])
save("short_6s",[hum(6,60,[1,2,3],.1)+nz(6)])
h=hum(D,60,[1,2,3]); save("stereo_antiphase",[h+nz(D),-h+nz(D)])
x=nz(D*2); x[:30*R]+=hum(30,60,[1,2,3]); save("partial_30_of_80s",[x])
save("phone_band_h6_8_10",[hum(D,60,[6,8,10])+nz(D)])
save("offgrid_50.6Hz",[hum(D,50.6,[1,2,3])+nz(D)])
save("both_grids",[hum(D,50,[1,2,3])+hum(D,60,[1,2,3],.03)+nz(D)])
y=hum(D,60,[1,2,3])+nz(D); y[5000]=np.nan; save("float_one_nan",[y],True)
def run(n):
    c=subprocess.run([B,"check",f"{W}/{n}.wav"],capture_output=True,text=True)
    s=subprocess.run([B,"scrub",f"{W}/{n}.wav",f"{W}/{n}.out.wav"],capture_output=True,text=True)
    extra=""
    if s.returncode in(0,3):
        for g in("50","60"):
            k=subprocess.run([B,"check",f"{W}/{n}.out.wav","--grid",g],capture_output=True,text=True); extra+=f" out@{g}={k.returncode}"
    if n=="float_one_nan" and s.returncode in(0,3):
        o=np.frombuffer(open(f"{W}/{n}.out.wav","rb").read()[44:],'<f4'); extra+=f" NaN samples out={np.isnan(o).sum()}/{o.size}"
    nt=[l for l in s.stdout.splitlines() if "notched" in l]
    return f"{n:22} check rc={c.returncode} ({c.stdout.splitlines()[0].split(': ')[-1] if c.stdout else c.stderr[:60]}) | scrub rc={s.returncode} {nt}{extra}"
names="control_hum control_clean short_6s stereo_antiphase partial_30_of_80s phone_band_h6_8_10 offgrid_50.6Hz both_grids float_one_nan".split()
with cf.ThreadPoolExecutor(4) as ex:
    for l in ex.map(run,names): print(l)

# Does the trace survive in files the tool called clean? Measured by an independent tracker.
def trace(x,f,sec=8):               # independent tracker: demodulate, then phase slope per window
    n=np.arange(len(x))/R; z=x*np.exp(-2j*np.pi*f*n)
    k=R//4; z=z[:len(z)//k*k].reshape(-1,k).mean(1)          # 4 Hz baseband
    w=sec*4; win=np.hanning(w); F=np.linspace(-1,1,801); t=np.arange(w)/4; E=np.exp(-2j*np.pi*np.outer(F,t))
    return np.array([F[np.argmax(abs(E@(z[i:i+w]*win)))] for i in range(0,len(z)-w,4)])
def mk(sec,f0,ks,a=.02):
    f=wander(sec*R,f0); ph=2*np.pi*np.cumsum(f)/R; return sum(a*np.sin(k*ph+k) for k in ks), f
def corr(x,f,k,f0,a=0,b=None):
    x=x[a:b]; f=f[a:b] if len(f)>len(x) else f; tr=trace(x,k*f0)/k
    tt=np.array([(f[int(i*R/4):int(i*R/4)+8*R]).mean()-f0 for i in range(0,len(tr)*4,4)])
    return np.corrcoef(tr,tt)[0,1]
def rd(n,c=1): return np.frombuffer(open(f"{W}/{n}","rb").read()[44:],'<i2').reshape(-1,c)/32768
J=[]
h,f=mk(60,60,[1,2,3]); save("v_control",[h+nz(60)]); J.append(("v_control",1,f,1,60,0,None))
h,f=mk(60,60,[1,2,3]); save("v_antiphase",[h+nz(60),-h+nz(60)]); J.append(("v_antiphase",2,f,1,60,0,None))
h,f=mk(60,60,[6,8,10]); save("v_phoneband",[h+nz(60)]); J.append(("v_phoneband",1,f,6,60,0,None))
h,f=mk(60,50.6,[1,2,3]); save("v_offgrid",[h+nz(60)]); J.append(("v_offgrid",1,f,1,50.6,0,None))
h,f=mk(50,60,[1,2,3]); x=nz(130); x[:50*R]+=h; save("v_partial",[x]); J.append(("v_partial",1,f,3,60,0,50*R))
def go(j):
    n,c,f,k,f0,a,b=j; s=subprocess.run([B,"scrub",f"{W}/{n}.wav",f"{W}/{n}.out.wav"],capture_output=True,text=True)
    i,o=rd(n+".wav",c)[:,0],rd(n+".out.wav",c)[:,0]
    return f"{n:12} scrub rc={s.returncode} | correlation with true hum: before {corr(i,f,k,f0,a,b):.3f}, after {corr(o,f,k,f0,a,b):.3f}"
with cf.ThreadPoolExecutor(4) as ex:
    for l in ex.map(go,J): print(l)
