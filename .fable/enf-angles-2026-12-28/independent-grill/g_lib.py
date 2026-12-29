"""Grill helpers. Fast loudness attack: demodulate loudness at m*f0, bin to 4 Hz, correlate with the logs."""
import sys
_a=sys.argv; 
from whole import *
import whole as w, time
def decim(C,q=4): # logs at q Hz bin centres
    n=C.shape[1]//(64//q)*(64//q); return C[:,:n].reshape(len(C),-1,64//q).mean(2)
def demod(v,t,f0,m,q=4):
    n=S*q; idx=np.floor(t*q).astype(int); ok=(idx>=0)&(idx<n)
    z=v[ok]*np.exp(-2j*np.pi*m*f0*t[ok])[:,None]; out=np.empty((n,v.shape[1]),complex)
    for j in range(v.shape[1]): out[:,j]=np.bincount(idx[ok],z[:,j].real,n)+1j*np.bincount(idx[ok],z[:,j].imag,n)
    return out
def power(y,n,hop,off=0):
    Z=np.lib.stride_tricks.sliding_window_view(np.pad(y,n),n)[off::hop]; win=np.sin(np.pi*(np.arange(n)+.5)/n)
    P=np.concatenate([(np.abs(np.fft.rfft(Z[i:i+50000]*win,axis=1))**2)[:,1:] for i in range(0,len(Z),50000)])
    return P,(off+np.arange(len(P))*hop-n/2)/R
def demods(ys,n,hop,f0,p,ms=(1,2,3,4)):
    """ys: list of signals whose loudness is averaged. p: extra weight 1/around^p (pauses count more)."""
    P=0
    for y in ys: Q,t=power(y,n,hop); P=P+Q
    side=int(round(.2/(t[1]-t[0])))*2+1
    from scipy.ndimage import uniform_filter1d
    a=uniform_filter1d(P,side,axis=0,mode='constant'); mean=P.mean(0)
    v=(P-a)/(a+1e-3*mean+1e-30)
    if p: v=v*(np.median(a,0)/(a+.05*np.median(a,0)+1e-30))**p
    return [demod(v,t,f0,m) for m in ms]
def score(Ds,c,ms=(1,2,3,4),coherent=False):
    """s per log, per variant"""
    out={}; tot=0
    for m,D in zip(ms,Ds):
        A=np.exp(-2j*np.pi*m*c)@D; s=np.abs(A)**2; s=s/(s[1:].mean(0)+1e-30)
        out[f'm{m}']=s.sum(1); out[f'm{m}hi']=s[:,s.shape[1]//3:].sum(1); tot=tot+s.sum(1)
        if coherent:
            sd=np.sqrt((np.abs(D)**2).sum(0))+1e-30; B=A/sd
            # adjacent-bin sign alternates with cell centre convention: try both
            alt=(-1.)**np.arange(B.shape[1])
            for nm,q in (('c',B.sum(1)),('a',(B*alt).sum(1))): out[f'm{m}{nm}']=np.abs(q)**2
    out['tot']=tot; return out
def loud_attack(ys,C,f0,ns=(128,256),finest=4,ps=(0,1),shifts=(0,7,60,130),coherent=False):
    """leads: true log first, then wrong logs in its place; best variant each, plus the fixed variant tot,p=1,n=last."""
    c=decim(C); best=np.zeros(len(shifts)); names=['']*len(shifts); fixed=None
    for n in ns:
        for hop in {n//2,n//finest}:
            for p in ps:
                D=demods(ys,n,hop,f0,p)
                sc=score(D,c,coherent=coherent)
                for i,k in enumerate(shifts):
                    for nm,s in sc.items():
                        r=np.roll(s,-k); l=stat(r)[0]
                        if l>best[i]: best[i],names[i]=l,f'n{n}h{hop}p{p}{nm}'
    return best,names[0]
def talk(seed): return np.concatenate([speech(60,R,seed*100+i) for i in range(S//60)])
def buzz(log,f0,seed,pulses=False,top=60):
    if not pulses: return hum(S,R,f0,log,{k:1. for k in range(1,top+1)},seed)
    t=np.arange(R*S)/R; c=f0*t+log.cycles(t); return sum(np.cos(2*np.pi*k*c) for k in range(1,top+1))
def drawn(x,g,way,mode='pauses'):
    """the design; mode 'pauses' | '16' | '32' | (loud ms, pause ms, low ms) for other rounding"""
    if mode=='pauses': return four(x,g) if way=='four' else five(x,g)
    sh=(comb(1,3),np.maximum(comb(4,14),ramp(F,700,60))) if way=='four' else (1-ramp(F,190,40),np.ones(len(F)))
    if isinstance(mode,str): return replaced(x,g,sh,(64,mode))
    a_,b_,lo=mode; keep=w.cells
    w.cells=lambda x,r,ms,low: keep(x,r,{16:a_,32:b_,64:lo}[ms],low)
    try: return replaced(x,g,sh,(64,'pauses'))
    finally: w.cells=keep
def share16(x):
    ww=np.hanning(R//20); db=10*np.log10(np.convolve(x**2,ww/ww.sum(),'same')+1e-12)
    return np.clip((db-np.quantile(db,.1)-12)/6,0,1)
