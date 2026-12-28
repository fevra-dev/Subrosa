from sweep2 import *
import re
S=60;r=8000;T={}
ns=int(sys.argv[1])
# 50 Hz supply; loud 300 Hz (6-pulse rectifier), quiet other harmonics. control A: loud 100 Hz instead (grid unambiguous)
for nm,loud in (('300',{6:.004}),('300+600',{6:.004,12:.002}),('100 control',{2:.004,4:.003})):
  for lv in (.00006,.0001,.00015):
    for sd in range(1,ns+1):
        L=Log(sd+1300,.02,S+5);C=cyc([L]+[Log(90_000+sd*1000+i,.02,S+5) for i in range(NW)],S); g=np.random.default_rng(sd)
        lev={k:lv for k in range(11,21)}; lev.update(loud); x=(.01*g.standard_normal(S*r)+hum(S,r,50,L,lev,sd))[None]
        c,t,y=scrub(x,r,'--always',tag='gr'); a=attack(y,r,50,C); w=M(attack(y,r,50,np.roll(C,-5,0)))
        grids=re.findall(r'replaced harmonics (\[.*?\]) of (\d+\.\d+)',t); wrong=bool(grids) and all(abs(float(h)-60)<2 for _,h in grids)
        print(nm,lv,sd,'exit',c,fmt(a),'wrong log',round(w,2),grids,flush=True)
        v=T.setdefault((nm,lv),[0,0,0,0]);v[0]+=c==0;v[1]+=c==0 and M(a)>1.3;v[2]+=wrong;v[3]+=c==0 and w>1.3
for k,v in T.items(): print('==',k,f'n {ns} exit0 {v[0]} datable {v[1]} only-60Hz-named {v[2]} wrong-log>1.3 {v[3]}')
