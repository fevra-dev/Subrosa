"""Can scrub judge its own output with the trace it extracted from the input, no grid log needed?
'self' = z of the extracted trace against time-shifted, reversed and inverted copies of itself. 'true' = z of the real log."""
import numpy as np, os
from enflib import *; from attack import *; from b_side import shell, agc, compressor
R, S = 8000, 120; n = R*S
class Own:
    def __init__(s, f): s.c = np.concatenate([[0], np.cumsum(f)])/32.
    def cycles(s, t): return np.interp(t, np.arange(len(s.c))/32., s.c)
def own_logs(x, k):
    z, br = baseband(x, R, k*50., .5*k+.5, out_rate=32)
    f = np.diff(np.unwrap(np.angle(z)), append=np.angle(z[-1]))*32/2/np.pi/k
    f[-1] = f[-2]; f = np.convolve(np.pad(f, 32, 'edge'), np.hanning(65)/np.hanning(65).sum(), 'same')[32:-32]
    m = np.median(f); f = np.clip(f, m-.6, m+.6); d = f-m
    var = [d]+[np.roll(v, r*32) for v in (d, d[::-1], -d, -d[::-1]) for r in range(10, S-10, 4)]
    return [Own(m+v) for v in var]
def both(y, lg):
    a, b = np.zeros(len(lg)), np.zeros(len(lg))
    for k in (1, 2, 3):
        s = coherent_scores(y, R, 50., k, lg, seg=10.); a += s/s[1:].mean()
        s = shell(y, k, lg, 1, 16); b += s/s[1:].mean()
    return judge(a)['z'], judge(b)['z']
def case(tag, make):
    for seed in (1, 2, 3, 4):
        rng = np.random.default_rng(seed); x, lg = make(rng, seed)
        p = "audio/c.wav"; o = "audio/c.o.wav"
        if os.path.exists(o): os.remove(o)
        save(p, [x], R); rc, _ = run("scrub", p, o); y = load(o)[0][0]
        P = [np.abs(coherent_scores(x, R, 50., k, lg[:1]))[0] for k in (1, 2, 3)]; k = int(np.argmax(P))+1
        s, t = both(y, own_logs(x, k)), both(y, lg)
        print(f"{tag:26} seed {seed} scrub rc={rc} | carrier self {s[0]:5.1f} true {t[0]:5.1f} | sidebands self {s[1]:5.1f} true {t[1]:5.1f}", flush=True)
def mk(lev, ride=None, rms=.03):
    def f(rng, seed):
        lg = logs_for(seed, rms); x = .01*rng.standard_normal(n)+hum(n, R, 50., lg[0], [1, 2, 3], lev)
        return (x*ride(rng, x) if ride else x), lg
    return f
case("steady .02", mk(.02)); case("steady .002", mk(.002)); case("steady .0005", mk(.0005))
case("gain ride .02", mk(.02, agc)); case("gain ride .005", mk(.005, agc)); case("gain ride .001", mk(.001, agc))
case("wide wander .15 Hz .02", mk(.02, None, .15)); case("wide wander .2 Hz .02", mk(.02, None, .2))
