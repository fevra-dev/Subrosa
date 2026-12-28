"""One file of main20.py again and again: does the same log come first each time (a leak), or another harmonic or none (chance)?
again.py SEED TIMES; also with the hum left out, which cannot leak."""
from main20 import *
sd,n=int(sys.argv[1]),int(sys.argv[2])
g=np.random.default_rng(sd+5); x=speech(S,r,sd+20)+.001*g.standard_normal(S*r); L=Log(sd+2000,.02,S+5); rms=np.sqrt((x*x).mean())
y=hum(S,r,60,L,{k:1. for k in range(1,21)},sd); y=x+y*rms*10**(-35/20)/y.std()
for i in range(n):
    one('hum',y,60,L,sd); one('no hum',x,60,L,sd)
for k,v in T.items(): print('==',k,v)
