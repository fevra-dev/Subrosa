"""How often tools/selfcheck.py reads guessing as knowledge, and recognises knowledge (ADR-0014, R3). No network.
Run: python3 .fable/grill-2026-12-23/selfcheck_rates.py"""
import sys,random; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"tools")); import selfcheck as s
R=random.Random(5); N=3000
def trial(kind,p,samples,controls):
    truth={"city":["x"]}; per=6*samples
    def hits(real):
        if real is not None: return sum(R.random()<real for _ in range(per))
        if kind=="each answer guessed": return sum(R.random()<p for _ in range(per))
        return sum(R.random()<0.5 for _ in range(per)) if R.random()<p else 0   # same guess for a name, said in half the answers
    sub=hits(p if kind=="knows you" else None); ctl=[0 if kind=="knows you" else hits(None) for _ in range(controls)]
    c={"subject":[True]*per,"control":[True]*per*controls}
    calls={"subject":per,"control":per*controls}
    peaks={"city":max(ctl)/per} if max(ctl) else {}
    r=s.reading(calls,c,{"city":sub} if sub else {}, {"city":sum(ctl)} if sum(ctl) else {},peaks)
    return r["verdict"].startswith("associates")
print(f"{'% read as associates':34}"+"".join(f"{f's{a} c{b}':>8}" for a,b in ((1,1),(1,3),(3,1),(3,3),(3,10),(10,3))))
for kind,ps in (("each answer guessed",(.02,.1,.3,.6)),("same guess for a name",(.05,.1,.3)),("knows you",(.2,.33,.5,.9))):
    for p in ps: print(f"{kind:24} p={p:<8}"+"".join(f"{100*sum(trial(kind,p,a,b) for _ in range(N))/N:8.1f}" for a,b in ((1,1),(1,3),(3,1),(3,3),(3,10),(10,3))))
