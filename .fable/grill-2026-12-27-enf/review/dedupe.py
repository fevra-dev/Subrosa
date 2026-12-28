import lib,sys
from sweep2 import *
S=60;r=8000;off=.15
def K(ks,l): return {k:l for k in ks}
class Off:
    def __init__(s,l): s.l=l
    def cycles(s,t): return s.l.cycles(t)+off*t
T={}
for sd in range(2,int(sys.argv[1])+2):
    L=Log(sd+700,.02,S+5);L2=Log(sd+800,.02,S+5); x=.01*np.random.default_rng(sd).standard_normal(S*r)
    x=x+hum(S,r,60,L,K((1,2,3),.02),sd)+hum(S,r,60+off,L2,{**K((1,2,3),.012),**K(range(11,21),.00012)},sd+1)
    C=cyc([Off(l) for l in [L2]+[Log(90_000+sd*1000+i,.02,S+5) for i in range(NW)]],S)
    for b in ('enf_same','enf_split'):
        lib.BIN=lib.R+'/'+b; c,t,y=scrub(x[None],r,'--always',tag='dd'); a=attack(y,r,60,C); w=M(attack(y,r,60,np.roll(C,-5,0)))
        n=[l[19:] for l in t.splitlines() if 'replaced harm' in l and 'not' not in l]; k='both found' if len({round(float(q.split('of ')[1].split()[0])*20) for q in n})>1 else 'one found'
        v=T.setdefault((b,k),[0,0,0,0]); v[0]+=1;v[1]+=c==0;v[2]+=c==0 and M(a)>1.3;v[3]+=w>1.3
        print(sd,b,c,fmt(a),f'wrong {w:.2f}',n,flush=True)
for k,v in T.items(): print('==',k,'files %d exit0 %d datable %d wronglog %d'%tuple(v))
