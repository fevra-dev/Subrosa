"""Which part of `scrub --always` removed the quiet hum of p_offset.py: the search ("found") or the fixed bands (nothing found).
p_who.py WORK   WORK as for p_offset.py. Log: the last part of p.log."""
import re, sys
src = open(__file__.replace("p_who", "p_offset")).read().split("for offset in (0,")[0]
sys.argv = ["x", sys.argv[1], "1", "0"]; exec(src)
for level in (.0001,.00004):
  for offset in (.1,.2,.3,.5):
    for seed in (1,2):
        logs=[Log(seed,.02,S+5)]+[Log(10_000+1000*seed+i,.02,S+5) for i in range(100)]
        cyc=(60+offset)*t+logs[0].cycles(t); x=.01*np.random.default_rng(seed).standard_normal(n)+level*sum(np.sin(2*np.pi*k*cyc+k) for k in range(1,11))
        p,q=W+"/audio/p.wav",W+"/audio/p.out.wav"
        if os.path.exists(q): os.remove(q)
        save(p,x,R,"f32"); c,text=enflib.run("scrub","--always",p,q)
        print(level,offset,seed,"exit",c,"| found:",re.findall(r"replaced harmonics (\[.*?\]) of ([\d.]+)",text),"| lead",round(lead(x,logs,offset),2),"->",round(lead(load(q)[0][0],logs,offset),2),flush=True)
