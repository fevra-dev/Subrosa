"""real_dates.py's question, on speech, with hum on harmonics 1..TOP (total level LEVEL dB below the recording), --always."""
from sweep2 import *
r=8000;S=60;T={}
def one(tag,x,f0,L,sd,off=0):
    class O:
        def __init__(s,l): s.l=l
        def cycles(s,t): return s.l.cycles(t)+off*t
    ls=[L]+[Log(90_000+sd*1000+i,.02,S+5) for i in range(NW)];C=cyc([O(l) for l in ls],S)
    save(AUD+'/m.wav',x[None],r,'f32'); ck,_=run('check',AUD+'/m.wav')
    b=attack(x[None],r,f0,C); c,t,y=scrub(x[None],r,'--always',tag='m20'); a=attack(y,r,f0,C); w=M(attack(y,r,f0,np.roll(C,-5,0)))
    main=lambda o:max(o[n][0] for n in('lo','hi','all')); top=min(o for o in (a[n][2] for n in('hi','all')))
    v=T.setdefault(tag,dict(n=0,before=0,found=0,exits={},exit0=0,leak=0,lo_only=0,wrong=0)); v['n']+=1; v['before']+=M(b)>1.3; v['found']+=ck==1; v['exits'][c]=v['exits'].get(c,0)+1
    if c==0: v['exit0']+=1; v['leak']+=M(a)>1.3; v['lo_only']+=a['lo'][0]>1.3; v['wrong']+=w>1.3
    print(tag,sd,'check',ck,'exit',c,f'before {M(b):.2f} after',fmt(a),f'wrong {w:.2f}',[l[19:70] for l in t.splitlines() if 'replaced harm' in l and 'not' not in l],flush=True)
if __name__=='__main__':
    ns=int(sys.argv[1])
    for mode in sys.argv[2:]:
      for sd in range(1,ns+1):
        g=np.random.default_rng(sd+5); x=speech(S,r,sd+20)+.001*g.standard_normal(S*r); L=Log(sd+2000,.02,S+5); L2=Log(sd+3000,.02,S+5); rms=np.sqrt((x*x).mean())
        def h(f0,L,ks,db): 
            y=hum(S,r,f0,L,{k:1. for k in ks},sd); return y*rms*10**(db/20)/y.std()
        if mode[0]=='T': top,db=mode[1:].split(':'); one(f'hum 1-{top} at {db} dB',x+h(60,L,range(1,int(top)+1),-float(db)),60,L,sd)
        if mode=='near': one('loud 60.15 (1-3, -20 dB) + quiet 60.00 (1-20, -38 dB)',x+h(60.15,L2,(1,2,3),-20)+h(60,L,range(1,21),-38),60,L,sd)
        if mode=='near_ctl': one('control: quiet 60.00 alone (1-20, -38 dB)',x+h(60,L,range(1,21),-38),60,L,sd)
        if mode=='near_same': one('control: same supply loud+quiet',x+h(60,L,(1,2,3),-20)+h(60,L,range(1,21),-38),60,L,sd)
    for k,v in T.items(): print('==',k,v)
