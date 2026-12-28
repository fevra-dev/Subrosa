"""Speed wander on what scrub leaves behind. Attack: true log against 200 wrong ones, coherent carrier (segments 10, 3, 1 s) and
sidebands 1-16 Hz; the best of the four is reported. wander given as rms % of speed (grid here: .06 %)."""
import numpy as np, os
from enflib import *; from attack import *; from b_side import shell, agc
from e_bound_lib import warp
R, S = 8000, 120; n = R*S
def wander(x, pct, seed):
    if pct == 0: return x
    r = np.random.default_rng(7000+seed); d = warp(r, S+1)*pct/100; d -= d.mean()
    pos = np.concatenate([[0], np.cumsum(1+np.interp(np.arange(n-1)/R, np.arange(S+1), d))])
    pos = np.clip(pos, 16, n-18); i = pos.astype(int); fr = pos-i; y = np.zeros(n)
    for j in range(-15, 17): a = j-fr; y += x[i+j]*np.sinc(a)*(.5+.5*np.cos(np.pi*np.clip(a/16, -1, 1)))
    return y
def attack_all(x, lg, ks, f0=50.):
    v = []
    for seg in (10., 3., 1.):
        t = np.zeros(len(lg))
        for k in ks: s = coherent_scores(x, R, f0, k, lg, seg=seg); t += s/s[1:].mean()
        v.append(judge(t)['z'])
    t = np.zeros(len(lg))
    for k in ks[:3]: s = shell(x, k, lg, 1, 16); t += s/s[1:].mean()
    return v+[judge(t)['z']]
def go(tag, make, always, ks):
    for seed in (1, 2, 3):
        rng = np.random.default_rng(seed); ch, lg, w = make(rng, seed); p, o = "audio/w.wav", "audio/w.o.wav"
        if os.path.exists(o): os.remove(o)
        save(p, ch, R, "f32"); rc, _ = run("scrub", *(["--always"] if always else []), p, o); y = np.tensordot(w, load(o)[0], 1)
        print(f"{tag:22} seed {seed} rc={rc} | "+" | ".join(f"{pct}%: {max(a):5.1f} {np.round(a, 1)}" for pct in (0, .1, .3, .5) for a in [attack_all(wander(y, pct, seed), lg, ks)]), flush=True)
def x1(r, s): lg = logs_for(s); x = .01*r.standard_normal(n)+hum(n, R, 50., lg[0], [1, 2, 3], .02); return [x*agc(r, x)], lg, [1.]
def x2(r, s):
    lg = logs_for(s); C = .05*r.standard_normal(n); h = hum(n, R, 50., lg[0], [1, 2, 3], .0003); e = lambda: .001*r.standard_normal(n)
    return [C+h+e(), .5*C+h+e()], lg, [1., -2.]
def g10(r, s): lg = logs_for(s); return [.01*r.standard_normal(n)+hum(n, R, 50., lg[0], list(range(1, 21)), .00025)], lg, [1.]
def x4(r, s): lg = logs_for(s+3, .2); return [.01*r.standard_normal(n)+hum(n, R, 50., lg[0], [1, 2, 3], .02)], lg, [1.]
def none(r, s): return [.01*r.standard_normal(n)], logs_for(s), [1.]
if __name__ == "__main__":
    go("no hum (control)", none, False, [1, 2, 3]); go("X1 gain ride", x1, False, [1, 2, 3]); go("X2 panned", x2, False, [1, 2, 3])
    go("G10 quiet, 20 harm.", g10, True, list(range(1, 21))); go("X4 wide wander", x4, False, [1, 2, 3])
