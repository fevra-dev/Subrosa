"""Speed wander: worst case. The attacker reads the output's hum frequency perfectly, knows the wander's statistics (not its values)
and matches optimally (GLS) against the true log and 200 wrong ones. No audio needed: this bounds every attack that has no
other steady reference in the file. ratio = wander rms / grid rms, both relative to nominal."""
import numpy as np
def ar(r, n, tau, rms):
    a = np.exp(-1/tau); e = r.standard_normal(n)*np.sqrt(1-a*a); e[0] = r.standard_normal(); x = np.empty(n); x[0] = e[0]
    for i in range(1, n): x[i] = a*x[i-1]+e[i]
    return rms*x
grid = lambda r, n: ar(r, n, 20, .7)+ar(r, n, 300, .7)           # rms about 1, fast and slow parts
TAUS = (2, 10, 40, 150, 600)
warp = lambda r, n: sum(ar(r, n, t, 1/np.sqrt(len(TAUS))) for t in TAUS)
def cov(n):
    d = np.abs(np.subtract.outer(np.arange(n), np.arange(n))); return sum(np.exp(-d/t) for t in TAUS)/len(TAUS)
def z(n, ratio, seed, step):
    r = np.random.default_rng(seed); L = np.array([grid(r, n)[::step] for _ in range(201)])
    f = L[0]+ratio*warp(r, n)[::step]
    m = len(f); d = np.abs(np.subtract.outer(np.arange(m), np.arange(m)))*step
    C = ratio**2*sum(np.exp(-d/t) for t in TAUS)/len(TAUS)+1e-4*np.eye(m)+1e3   # +1e3: unknown constant offset
    W = np.linalg.solve(C, L.T).T; s = W@f-.5*(W*L).sum(1)                       # log-likelihood of each log
    s = (W@f)/np.sqrt((W*L).sum(1)); w = s[1:]; return (s[0]-w.mean())/w.std(), int((w >= s[0]).sum())
print("median z of the true log (rank 0 count) over 12 runs")
for secs, step in ((120, 1), (600, 1), (3600, 4)):
    for ratio in (0, 2, 4, 8, 16):
        v = [z(secs, max(ratio, 1e-3), s, step) for s in range(12)]
        print(f"{secs:5} s  ratio {ratio:3}: z {np.median([a for a, _ in v]):5.1f}  max {max(a for a, _ in v):5.1f}  first in {sum(b == 0 for _, b in v)}/12", flush=True)
