from lib import *
import sweep, sys
M=lambda o:max(o[n][0] for n in ('lo','hi','all','side','best') if n in o)
def aac(x,rate,br,fmtd='aac'):
    save(AUD+'/c.wav',x,rate,'i16')
    a=subprocess.run(['afconvert','-f','m4af','-d',fmtd,'-b',str(br),AUD+'/c.wav',AUD+'/c.m4a'],capture_output=True,text=True)
    b=subprocess.run(['afconvert','-f','WAVE','-d','LEI16@%d'%rate,AUD+'/c.m4a',AUD+'/c2.wav'],capture_output=True,text=True)
    if a.returncode or b.returncode: raise SystemExit(a.stderr+b.stderr)
    y=load(AUD+'/c2.wav')[0]; [os.remove(AUD+'/'+f) for f in ('c.wav','c.m4a','c2.wav')]; return y
def test(tag,x,rate,f0,L,S,sd,opts=([],['--always']),enc='i16',T=None,ks=range(1,21)):
    ls=[L]+[Log(90_000+sd*1000+i,.02,S+5) for i in range(NW)]; C=cyc(ls,S)
    b=attack(x,rate,f0,C,ks); line=f'{tag} s{sd} before {fmt(b)}'
    for o in opts:
        c,txt,y=scrub(x,rate,*o,enc=enc,tag=tag.replace('/','_')); a=attack(y,rate,f0,C,ks); w=M(attack(y,rate,f0,np.roll(C,-5,0),ks))
        line+=f'\n    {"always" if o else "plain "} exit {c} after {fmt(a)} wrong {w:.2f}'
        T=T if T is not None else {}
        k=(tag,'always' if o else 'plain'); v=T.setdefault(k,[0,0,0,0,{}]); v[4][c]=v[4].get(c,0)+1
        if c==0: v[0]+=1; v[1]+=M(a)>1.3; v[2]+=w>1.3
        v[3]+=M(b)>1.3
    print(line,flush=True); return T
def done(T):
    for k,v in T.items(): print(f'== {k} exits {v[4]} datable before {v[3]}; exit 0: {v[0]}, of those datable {v[1]}, wrong log {v[2]}',flush=True)
def codec(ns):
    T={}; S=60; r=16000
    for sd in range(1,ns+1):
        L=Log(seed:=sd+300,.02,S+5); n=S*r
        for kind in ('sp','noise'):
            x=speech(S,r,sd)+.001*np.random.default_rng(sd).standard_normal(n) if kind=='sp' else .01*np.random.default_rng(sd).standard_normal(n)
            for lev,nm in ((.0,'nohum'),(.0015,'mid'),(.015,'loud')):
                if nm=='nohum' and sd>2: continue
                h=hum(S,r,50,L,{k:lev/k**.5 for k in range(1,21)},sd); y=aac((x+h)[None],r,24000)[:, :n]
                test(f'aac24k/{kind}/{nm}',y,r,50,L,S,sd,T=T)
    done(T)
def moving(ns):
    T={}; S=60; r=8000; n=S*r; t=np.arange(n)/r
    for sd in range(1,ns+1):
        L=Log(sd+400,.02,S+5); sp=speech(S,r,sd); R=np.random.default_rng(sd); h=hum(S,r,50,L,{k:.0006 for k in range(1,11)},sd)
        def rev(x,s):
            q=np.random.default_rng(s); m=int(.6*r); ir=q.standard_normal(m)*np.exp(-np.arange(m)/(.15*r)); ir[0]=4; N=2*n; return np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(ir,N),N)[:n]/5
        for kind in ('fixed','moving','fast','reverb','movrev'):
            p=np.pi/4+(.3 if kind in('fixed','reverb') else .6*np.sin(2*np.pi*t/(12 if kind!='fast' else 1.7)))
            l,q=np.cos(p)*sp,np.sin(p)*sp
            if 'rev' in kind: l,q=rev(l,sd+7)+rev(q,sd+8)*.4,rev(q,sd+9)+rev(l,sd+10)*.4
            x=np.stack([l,q])+.0005*R.standard_normal((2,n))
            for nm,hh in (('hum',h),('nohum',0*h)):
                if nm=='nohum' and sd>2: continue
                save(AUD+'/ck.wav',x+hh,r,'f32'); c,_=run('check',AUD+'/ck.wav'); print(f'{kind}/{nm} check exit {c}',flush=True)
                test(f'pan-{kind}/{nm}',x+hh,r,50,L,S,sd,T=T,enc='f32',ks=range(1,11))
    done(T)
def short(ns):
    T={}; r=8000
    for S in (28,29,30,31,33,35):
        for sd in range(1,ns+1):
            L=Log(sd+500,.02,S+5); n=S*r; x=.01*np.random.default_rng(sd).standard_normal(n); t=np.arange(n)/r
            am=np.exp(.35*sum(np.sin(2*np.pi*f*t) for f in (1.7,2.9,4.3,5.9,7.6))/1.58)
            h=hum(S,r,50,L,{1:.02,2:.02,3:.02},sd); test(f'{S}s/steady',(x+h)[None],r,50,L,S,sd,T=T,opts=([],)); test(f'{S}s/ridden',(x+h*am)[None],r,50,L,S,sd,T=T,opts=([],['--always']))
    done(T)
def long(ns):
    T={}; S=600; r=4000
    for sd in range(1,ns+1):
        L=Log(sd+600,.02,S+5); n=S*r; x=.01*np.random.default_rng(sd).standard_normal(n)
        for nm,lv in (('loud3+hi',{**{k:.02 for k in(1,2,3)},**{k:.0004 for k in range(11,21)}}),('quiet20',{k:.0001 for k in range(1,21)}),('quiet20b',{k:.00005 for k in range(1,21)}),('none',{1:0})):
            test(f'600s/{nm}',(x+hum(S,r,50,L,lv,sd))[None],r,50,L,S,sd,T=T,opts=(['--always'],),enc='f32')
    done(T)
if __name__=='__main__': globals()[sys.argv[1]](int(sys.argv[2]))
