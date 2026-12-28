import sys
import main20 as m
from main20 import *
for sd in range(1,int(sys.argv[1])+1):
    g=np.random.default_rng(sd+5); x=speech(S,r,sd+20)+.001*g.standard_normal(S*r); L=Log(sd+2000,.02,S+5); L2=Log(sd+3000,.02,S+5); rms=np.sqrt((x*x).mean())
    def h(f0,L,ks,db): y=hum(S,r,f0,L,{k:1. for k in ks},sd); return y*rms*10**(db/20)/y.std()
    one('loud 50 (1-3) + quiet 60 (1-20, -38 dB)',x+h(50,L2,(1,2,3),-20)+h(60,L,range(1,21),-38),60,L,sd)
    one('loud 50 + quiet 60 on 1-10 only',x+h(50,L2,(1,2,3),-20)+h(60,L,range(1,11),-38),60,L,sd)
for k,v in T.items(): print('==',k,v)
