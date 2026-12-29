"""g3: stronger loudness attacks on the design as proposed (all steps, normal speech, no silence trick).
g3_design.py FIRST LAST WAY HUM_DB random|pulses [scrubs]   : single file, coherent sum over bins, and loudness averaged over many scrubs"""
from g_lib import *
way,hdb,kind=sys.argv[3],float(sys.argv[4]),sys.argv[5]; many=int(sys.argv[6]) if len(sys.argv)>6 else 0
for seed in range(int(sys.argv[1]),int(sys.argv[2])+1):
    g=np.random.default_rng(seed+5000); logs_=logs(seed+700,S); C=cyc(logs_,S)
    clean=talk(seed)+.001*g.standard_normal(R*S); h=buzz(logs_[0],50,seed,kind=='pulses'); h*=10**(hdb/20)*clean.std()/h.std(); x=clean+h
    t0=time.time(); f=lambda ys,co: loud_attack(ys,C,50,coherent=co,ps=(0,1,2))
    show=lambda nm,b: print(f"{S}s {way} {hdb:.0f}dB {kind} file {seed} {nm:22} true {b[0][0]:.2f} ({b[1]}) wrong {' '.join(f'{v:.2f}' for v in b[0][1:])} | {time.time()-t0:.0f}s",flush=True)
    co=kind=='pulses'
    show('untouched',f([x],co))
    zs=[]; z0,code=plain(x); print(f"  plain scrub: exit {code}, {time.time()-t0:.0f}s",flush=True)
    for i in range(max(1,many)): z=untone(z0,g)[0]; zs.append(drawn(z,g,way).astype('f4'))
    show('one scrub',f(zs[:1],co))
    if many: show(f'{many} scrubs',f(zs,co))
