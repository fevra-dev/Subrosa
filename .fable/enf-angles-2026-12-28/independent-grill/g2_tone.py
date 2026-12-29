"""g2: tones under speech, read in the pauses.  g2_tone.py FIRST LAST WAY HUM_DB TONE_DB HZ[,HZ...]|comb:SPACING [quiet|speech]
The tone(s) are steady, pitch known. Attacker: loudness near the tone, weighted 1/local loudness^p, against each harmonic within 60 Hz."""
from g_lib import *
from scipy.ndimage import uniform_filter1d
def beat_scores(ys,C,f0,tones,ps=(0,1,2),win=.15,ns=(128,256)):
    """incoherent sum over (tone, harmonic) pairs"""
    c=decim(C); res={}
    for n in ns:
        P=0
        for y in ys: Q,t=power(y,n,n//4); P=P+Q
        side=int(round(win/(t[1]-t[0])))*2+1; fb=(np.arange(n//2)+1)*R/n
        a=uniform_filter1d(P.mean(1),side,mode='constant')
        for p in ps:
            wgt=(np.median(a)/(a+.02*np.median(a)))**p
            tot=0
            for hz in tones:
                j=np.argsort(np.abs(fb-hz))[:2 if n==128 else 3]; v=(P[:,j].sum(1))
                sl=uniform_filter1d(v,side,mode='constant'); v=((v-sl)/np.median(a)*wgt)[:,None]
                for k in range(1,79):
                    d=f0*k-hz
                    if abs(d)>60*128/n or abs(d)<1/600: continue
                    D=demod(v,t,d,1)[:,0]
                    s=np.abs(np.exp(-2j*np.pi*k*c)@D)**2; s2=np.abs(np.exp(2j*np.pi*-k*c)@D)**2
                    tot=tot+s/s[1:].mean()
            res[f'n{n}p{p}']=tot
    return res
def leads(res,shifts=(0,7,60,130)):
    b=[]
    for k in shifts: b.append(max((stat(np.roll(s,-k))[0],nm) for nm,s in res.items()))
    return b
if __name__=="__main__":
    way,hdb,tdb,spec,what=sys.argv[3],float(sys.argv[4]),float(sys.argv[5]),sys.argv[6],sys.argv[7]
    tones=[v for v in np.arange(1,400)*float(spec[5:]) if 750<v<3800] if spec.startswith('comb') else [float(v) for v in spec.split(',')]
    for seed in range(int(sys.argv[1]),int(sys.argv[2])+1):
        t0=time.time(); g=np.random.default_rng(seed+50); logs_=logs(seed+700,S); C=cyc(logs_,S)
        sp=talk(seed); loud=sp.std(); base=.001*g.standard_normal(R*S)+(sp if what=='speech' else 0)
        h=buzz(logs_[0],50,seed); h*=10**(hdb/20)*loud/h.std(); tt=np.arange(R*S)/R
        T=sum(np.sin(2*np.pi*f*tt+i*1.7) for i,f in enumerate(tones)); T*=10**(tdb/20)*loud/T.std()
        for nm,x in (('with hum',base+h+T),('no hum',base+T),('hum, no tone',base+h))[:int(os.environ.get('CASES','3'))]:
            r0=leads(beat_scores([x],C,50,tones)); z,code=plain(x); z,took=untone(z,g); y=drawn(z,g,way); r=leads(beat_scores([y],C,50,tones))
            print(f"{S}s {way} hum {hdb:.0f} tone {tdb:.0f} {spec} {what} file {seed} {nm:12} untouched {r0[0][0]:.2f} | scrubbed true {r[0][0]:.2f} ({r[0][1]}) wrong {' '.join(f'{v[0]:.2f}' for v in r[1:])} | scrub exit {code}, untone took {took:.4f} | {time.time()-t0:.0f}s",flush=True)
