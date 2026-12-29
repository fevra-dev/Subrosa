"""g1: when does the gate keep 16 ms? and what do 44.1 kHz cell sizes do?  g1_gate.py FIRST LAST HUM_DB"""
from g_lib import *
for seed in range(int(sys.argv[1]),int(sys.argv[2])+1):
    g=np.random.default_rng(seed+5000); logs_=logs(seed+700,S); C=cyc(logs_,S)
    clean=talk(seed)+.001*g.standard_normal(R*S); h=buzz(logs_[0],50,seed); h*=10**(float(sys.argv[3])/20)*clean.std()/h.std()
    x0=clean+h
    mute=x0.copy(); mute[:int(.12*R*S)]=0
    quant=np.round(mute*32767)/32767
    for name,x,mode in (('untouched',x0,None),('normal',x0,'pauses'),('12% digital silence',quant,'pauses'),('44.1k rounding 11.6/23.2/46.4',x0,(11.6,23.2,46.4))):
        t0=time.time()
        if mode is None: y=x
        else: z,code=plain(x); z=untone(z,g)[0]; y=drawn(z,g,'five',mode)
        ns=(128,256) if not isinstance(mode,tuple) else (128,184,256)
        b,nm=loud_attack([y],C,50,ns)
        print(f"{S}s {sys.argv[3]}dB file {seed} {name:32} true {b[0]:.2f} | wrong {' '.join(f'{v:.2f}' for v in b[1:])} | {nm} | 16ms share {0 if mode is None else share16(z).mean():.2f} | {time.time()-t0:.0f}s",flush=True)
