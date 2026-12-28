"""Attacker who knows the method: Viterbi track of the hum over all harmonics at once, then optimal matching (GLS, wander statistics
known) to the true log and 200 wrong ones. 10-minute files. 'oracle' = the same matching with the hum frequency read perfectly."""
import numpy as np, os, sys
from enflib import *; from b_side import agc
from e_bound_lib import warp, TAUS
R, S = 8000, 600; n = R*S
def logs(seed): return [Log(seed, .03, S+20)]+[Log(10_000+seed*1000+i, .03, S+20) for i in range(200)]
def wander(x, pct, seed):
    if pct == 0: return x, np.zeros(S+1)
    d = warp(np.random.default_rng(7000+seed), S+1)*pct/100; d -= d.mean()
    pos = np.clip(np.concatenate([[0], np.cumsum(1+np.interp(np.arange(n-1)/R, np.arange(S+1), d))]), 16, n-18)
    i = pos.astype(int); fr = pos-i; y = np.zeros(n)
    for j in range(-15, 17): a = j-fr; y += x[i+j]*np.sinc(a)*(.5+.5*np.cos(np.pi*np.clip(a/16, -1, 1)))
    return y, d
def track_all(x, ks, win, span=.6):
    X = np.fft.rfft(x); m = int(1250*S); dec = np.fft.irfft(X[:m+1], 2*m); r = 2*m/S   # to 2500 Hz
    L = int(win*r); w = np.hanning(L); N = 1 << int(np.ceil(np.log2(L*8))); g = np.arange(50-span, 50+span, .004)
    E = []
    for c in range(S):
        s = int(c*r+r/2-L/2); a = np.zeros(L); lo, hi = max(s, 0), min(s+L, len(dec)); a[lo-s:hi-s] = dec[lo:hi]
        P = np.abs(np.fft.rfft(a*w, N))**2; e = np.zeros(len(g))
        for k in ks:
            b = np.round(g*k*N/r).astype(int); q = P[b]; e += np.log1p(q/np.median(P[b.min()-40:b.max()+40]))
        E.append(e)
    E = np.array(E); D = np.abs(np.subtract.outer(g, g)); best = None
    pen = (D/.03)*1.0; V = E[0]; B = []
    for e in E[1:]:
        t = V[None]-pen; j = t.argmax(1); B.append(j); V = t[np.arange(len(g)), j]+e
    j = int(V.argmax()); p = [j]
    for b in B[::-1]: j = b[j]; p.append(j)
    return g[np.array(p[::-1])]
def match(f, lg, pct, noise):
    t = np.arange(S)+.5; Lm = np.array([l.dev(t) for l in lg]); d = np.abs(np.subtract.outer(t, t))
    C = (50*pct/100)**2*sum(np.exp(-d/u) for u in TAUS)/len(TAUS)+noise**2*np.eye(S)+1e3
    W = np.linalg.solve(C, Lm.T).T; s = (W@f)/np.sqrt((W*Lm).sum(1)); w = s[1:]; return (s[0]-w.mean())/w.std(), int((w >= s[0]).sum())
def go(tag, make, args, ks):
    for seed in (1, 2, 3):
        rng = np.random.default_rng(seed); lg = logs(seed); ch, w = make(rng, lg); p, o = "audio/g.wav", "audio/g.o.wav"
        if os.path.exists(o): os.remove(o)
        save(p, ch, R, "f32"); rc = run(*args, p, o)[0] if args else "-"; y = np.tensordot(w, load(o if args else p)[0], 1); out = []
        for pct in (0, .1, .3, .6):
            v, d = wander(y, pct, seed); t = np.arange(S)+.5; true = lg[0].dev(t)+50*np.interp(t, np.arange(S+1), d); b = (-99, 0, 0)
            for win in (2, 4, 8):
                f = track_all(v, ks, win)-50
                for nz in (.01, .05): z, r = match(f, lg, pct, nz); b = max(b, (z, r, np.median(np.abs(f-true))*1000))
            oz, _ = match(true, lg, pct, .001); out.append(f"{pct}%: z {b[0]:4.1f} (off {b[2]:4.0f} mHz) oracle {oz:4.1f}")
        print(f"{tag:24} seed {seed} rc={rc} | "+" | ".join(out), flush=True)
    for f in (p, o):
        if os.path.exists(f): os.remove(f)
H = list(range(1, 21))
def quiet(lev): return lambda r, lg: ([.01*r.standard_normal(n)+hum(n, R, 50., lg[0], H, lev)], [1.])
def x2(r, lg):
    C = .05*r.standard_normal(n); h = hum(n, R, 50., lg[0], [1, 2, 3], .0003); e = lambda: .001*r.standard_normal(n); return [C+h+e(), .5*C+h+e()], [1., -2.]
if __name__ == "__main__":
    go("no hum (control)", quiet(0), None, H)
    go("X2 panned, plain scrub", x2, ["scrub"], [1, 2, 3])
    go("G10 .00025, no scrub", quiet(.00025), None, H)
    go("G10 .000125, no scrub", quiet(.000125), None, H)
    go("G10 .00025, --always", quiet(.00025), ["scrub", "--always"], H)
