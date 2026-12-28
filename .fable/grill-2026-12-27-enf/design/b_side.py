"""X1: how far from the harmonic the trace reaches, by shell, for two gain riders and several hum levels.
z of the true log against 200 wrong ones; hum-free control beside it."""
import numpy as np
from enflib import *; from attack import *
R, S = 8000, 120; n = R*S
SH = [(1, 2), (2, 4), (4, 8), (8, 16), (16, 24)]
def shell(x, k, logs, lo, hi, seg=10.):
    z, br = baseband(x, R, k*50., hi, out_rate=128)
    Z = np.fft.fft(z); fr = np.fft.fftfreq(len(z), 1/br); Z[np.abs(fr) < lo] = 0; z = np.fft.ifft(Z)
    t = np.arange(len(z))/br; L = int(seg*br); m = len(z)//L; out = []
    for lg in logs:
        d = z*np.exp(-2j*np.pi*k*lg.cycles(t)); out.append(np.abs((d[:m*L]**2).reshape(m, L).sum(1)).sum())
    return np.array(out)
def comb(x, lg, lo, hi):
    tot = np.zeros(len(lg))
    for k in (1, 2, 3): s = shell(x, k, lg, lo, hi); tot += s/s[1:].mean()
    return judge(tot)['z']
def agc(rng, x):
    env = rng.standard_normal(n); X = np.fft.rfft(env); q = np.fft.rfftfreq(n, 1/R); X[(q < 1.5) | (q > 8)] = 0
    env = np.fft.irfft(X, n); return np.exp(.35*env/env.std())
def compressor(rng, x):
    """4:1 above -30 dBFS, 5 ms attack, 100 ms release, driven by syllable-like bursts."""
    lev = 20*np.log10(np.abs(x)+1e-6); g = np.zeros(n); s = 0.; a, r = np.exp(-1/(R*.005)), np.exp(-1/(R*.1))
    want = np.maximum(lev+30, 0)*.75
    for i in range(n):
        c = a if want[i] > s else r; s = c*s+(1-c)*want[i]; g[i] = s
    return 10**(-g/20)
if __name__ == "__main__":
    for name, ride in (("gain ride", agc), ("compressor", compressor)):
        for lev in (.02, .005, .001, .0005, .00025, 0):
            rows = []
            for seed in (1, 2, 3):
                rng = np.random.default_rng(seed); lg = logs_for(seed)
                t = np.arange(n)/R; syl = np.convolve(np.repeat(rng.random(S*5) > .5, R//5).astype(float), np.hanning(400)/200, 'same')
                body = .01*rng.standard_normal(n) + (.15*syl*rng.standard_normal(n) if name == "compressor" else 0)
                x = body+hum(n, R, 50., lg[0], [1, 2, 3], lev)
                y = x*ride(rng, x); rows.append([comb(y, lg, *s) for s in SH])
            print(f"{name:10} hum {lev:<8} " + "  ".join(f"{lo}-{hi}Hz {np.round([r[i] for r in rows], 1)}" for i, (lo, hi) in enumerate(SH)), flush=True)
