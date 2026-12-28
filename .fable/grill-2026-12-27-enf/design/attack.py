import numpy as np, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from enflib import *
NW = 200
def logs_for(seed, rms=0.03, secs=180):
    return [Log(seed, rms, secs)] + [Log(10_000 + seed * 1000 + i, rms, secs) for i in range(NW)]

def evaluate(x, rate, f0, logs, ks, inv_for=None, seg=10.0):
    """x: 1-D signal. Returns best single-harmonic judge and combined judge."""
    per = {}
    tot = np.zeros(len(logs))
    for k in ks:
        sc = coherent_scores(x, rate, f0, k, logs, seg=seg, inv=None if inv_for is None else inv_for(k))
        per[k] = judge(sc)
        tot += sc / sc[1:].mean()
    return per, judge(tot)

def summary(tag, per, comb):
    best = max(per.items(), key=lambda kv: kv[1]['z'])
    print(f"{tag}: combined z={comb['z']:.1f} lead={comb['lead']:.2f} rank={comb['rank']}; best k={best[0]} z={best[1]['z']:.1f} lead={best[1]['lead']:.2f} rank={best[1]['rank']}", flush=True)
