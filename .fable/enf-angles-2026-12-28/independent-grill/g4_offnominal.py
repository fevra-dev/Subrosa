"""g4: loud hum of a 50.6 Hz supply on harmonics 1-3, faint on 4-13. Today's --always also replaces the faint ones (ADR-0013 Decision 9, Y5).
g4_offnominal.py FIRST LAST LOUD_DB FAINT_DB"""
from g_lib import *
rows={}
for seed in range(int(sys.argv[1]),int(sys.argv[2])+1):
    g=np.random.default_rng(seed); logs_=logs(seed+300,S); C=cyc(logs_,S); clean=speech(S,R,seed+60)+.001*g.standard_normal(R*S)
    a,b=(10**(float(v)/20)*clean.std()*2**.5 for v in sys.argv[3:5])
    h=hum(S,R,50.6,logs_[0],{k:(a if k<4 else b) for k in range(1,14)},seed); x=clean+h
    for nm,way in (('untouched',lambda x,g:(x,'')),('today --always',lambda x,g:tool(x)),('new --always',lambda x,g:(chain(four)(x,g),plain(x)[1])),('any-supply',lambda x,g:(chain(five)(x,g),''))):
        y,code=way(x,g); l=[max(v[0] for k,v in attack(y[None],R,50.6,np.roll(C,s,0),ks=range(1,14)).items() if k!='bestk') for s in (0,7,60)] if y is not None else [0,0,0]
        rows.setdefault(nm,[]).append(l); print(seed,nm,code,*(f'{v:.2f}' for v in l),flush=True)
for nm,r in rows.items(): r=np.array(r); print(f"{S}s loud {sys.argv[3]} faint {sys.argv[4]} {nm:15} true leaks {(r[:,0]>1.3).sum()} of {len(r)}, median {np.median(r[:,0]):.2f} most {r[:,0].max():.2f} | wrong most {r[:,1:].max():.2f}")
