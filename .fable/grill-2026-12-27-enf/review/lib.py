"""The independent reviewer's attack, 2026-12-28 (ADR-0013, Z1 to Z6). Ranks the true log against 200 wrong ones on harmonics 1 to 20.
Copy this folder's scripts beside a release binary `enf` and an empty folder `audio`; run: main20.py N KIND ..., near6050.py N,
sweep2.py moving N, grid.py, dedupe.py N (needs enf_same, the code at 3d30215, and enf_split, the code to compare). Logs: same names."""
import sys,os,subprocess
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'design' if os.path.isdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'design')) else '../design'))
sys.dont_write_bytecode=True
import numpy as np, enflib
from enflib import save,load,Log
R=os.path.dirname(os.path.abspath(__file__)); AUD=R+'/audio'; BIN=R+'/enf'
def run(*a):
    p=subprocess.run([BIN,*map(str,a)],capture_output=True,text=True); return p.returncode,p.stdout+p.stderr
NW=200
def logs(seed,secs,rms=.02): return [Log(seed,rms,secs+5)]+[Log(50_000+seed*1000+i,rms,secs+5) for i in range(NW)]
_c={}
def cyc(ls,secs,br=64):
    tb=np.arange(int(secs*br))/br; return np.array([l.cycles(tb) for l in ls])
def band(X,secs,fc,hw,br=64):
    n=int(secs*br); w=int(hw*secs); d=np.arange(-w,w+1); Z=np.zeros(n,complex); Z[d%n]=X[int(round(fc*secs))+d]; return np.fft.ifft(Z)*n
def stat(s):  # power per log -> lead(amplitude), z, rank
    return float(np.sqrt(s[0]/s[1:].max())),float((s[0]-s[1:].mean())/s[1:].std()),int((s[1:]>=s[0]).sum())
def attack(x,rate,f0,C,ks=range(1,21),br=64,segs=(10,30,None),side=True):
    """dict name-> (lead,z,rank), best over mixes and seg lengths. C: phases per log, truth first."""
    secs=int(x.shape[1]//rate); x=x[:,:secs*rate]
    mix=list(x)+([x[0]+x[1],x[0]-x[1]] if len(x)>1 else [])
    C=C[:,:secs*br]; out={}
    def put(n,s):
        v=stat(s)
        if n not in out or v[0]>out[n][0]: out[n]=v
    for m in mix:
        X=np.fft.rfft(m)
        tot={}
        for k in ks:
            if f0*k+2+.5*k>rate/2*.95: break
            z=band(X,secs,f0*k,1.0+.25*k)
            e=np.convolve(np.abs(z)**2,np.ones(4*br)/(4*br),'same'); zw=z/np.sqrt(e+1e-3*e.mean()+1e-30)
            rot=np.exp(-2j*np.pi*k*C)
            for wn,zz in (('raw',z),('wh',zw)):
                D=rot*zz[None]
                for sg in segs:
                    L=(sg or secs)*br; ns=max(1,D.shape[1]//L); s=(np.abs(D[:,:ns*L].reshape(len(C),ns,-1).sum(2))**2).sum(1)
                    s=s/(s[1:].mean()+1e-30); put(f'k{k}',s); g='lo' if k<=10 else 'hi'
                    for n in (g,'all'): tot[(n,wn,sg)]=tot.get((n,wn,sg),0)+s
            if side:
                zz=band(X,secs,f0*k,16)-band(X,secs,f0*k,.75+.25*k); 
                D=np.exp(-4j*np.pi*k*C)*(zz*zz)[None]; L=10*br; ns=secs//10
                s=(np.abs(D[:,:ns*L].reshape(len(C),ns,-1).sum(2))).sum(1); s=s/s[1:].mean(); tot[('side','',0)]=tot.get(('side','',0),0)+s
        for (n,_,_),s in tot.items(): put(n,s)
    ksn=[n for n in out if n[0]=='k']; 
    if ksn: b=max(ksn,key=lambda n:out[n][0]); out['best']=out[b]; out['bestk']=b
    return out
def fmt(o): return ' '.join(f"{n}:{o[n][0]:.2f}/{o[n][1]:.0f}/{o[n][2]}" for n in ('lo','hi','all','side','best') if n in o)+' '+str(o.get('bestk'))
def hum(secs,rate,f0,log,levels,seed=0):
    t=np.arange(secs*rate)/rate; c=f0*t+log.cycles(t); r=np.random.default_rng(seed+99)
    return sum(a*np.sin(2*np.pi*k*c+r.uniform(0,6.28)) for k,a in levels.items())
_sp=None
def speech(secs,rate,seed):
    global _sp
    if _sp is None:
        f=AUD+'/sp.npy'
        if not os.path.exists(f):
            txt=" ".join(f"The committee met on day {i} to discuss budget item {i*37%91}. Witnesses said the road was closed, and nobody could explain why the lights had failed. [[slnc 700]]" for i in range(1,45)); parts=[]
            for v in ('Samantha','Daniel'):
                subprocess.run(['say','-v',v,'-o',AUD+'/s.wav','--data-format=LEI16@16000',txt],check=True); parts.append(load(AUD+'/s.wav')[0][0])
            os.remove(AUD+'/s.wav'); np.save(f,np.concatenate(parts).astype('f4'))
        _sp=np.load(f).astype(float)
    n=secs*16000; r=np.random.default_rng(seed); i=r.integers(0,len(_sp)-n); y=_sp[i:i+n]
    if rate!=16000: Y=np.fft.rfft(y); y=np.fft.irfft(np.pad(Y,(0,max(0,secs*rate//2+1-len(Y))))[:secs*rate//2+1],secs*rate)*rate/16000
    return y/np.sqrt((y*y).mean())*.05
def scrub(x,rate,*opt,enc='f32',tag='x',keep=False):
    p,q=f'{AUD}/{tag}.wav',f'{AUD}/{tag}.out.wav'
    for f in (p,q):
        if os.path.exists(f): os.remove(f)
    save(p,x,rate,enc); code,txt=run('scrub',*opt,p,q); y=load(q)[0] if os.path.exists(q) and os.path.getsize(q) else None
    for f in (p,q):
        if os.path.exists(f): os.remove(f)
    return code,txt,y
