"""Rank rule where it should be weakest: short files, and a grid that hardly moves. Leak = gain ride .02 (X1) after scrub; clean = steady hum after scrub."""
import numpy as np, os
from enflib import *; from attack import logs_for; from b_side import agc, shell; import c_lib as C
R = 8000
def run_one(secs, rms, leak, s):
    n = secs*R; r = np.random.default_rng(s); lg = logs_for(s, rms); x = .01*r.standard_normal(n)+hum(n, R, 50., lg[0], [1, 2, 3], .02)
    if leak:
        e = r.standard_normal(n); X = np.fft.rfft(e); q = np.fft.rfftfreq(n, 1/R); X[(q < 1.5) | (q > 8)] = 0; e = np.fft.irfft(X, n); x = x*np.exp(.35*e/e.std())
    o = "audio/j.o.wav"
    if os.path.exists(o): os.remove(o)
    save("audio/j.wav", [x], R); run("scrub", "audio/j.wav", o); y = load(o)[0][0]
    C.S = secs; out = []
    for L in (C.own_logs(x, 1), lg):
        b = np.zeros(len(L))
        for k in (1, 2, 3): v = shell(y, k, L, 1, 16, seg=min(10., secs/4)); b += v/v[1:].mean()
        j = judge(b); out += [j['rank'], j['z']]
    return len(C.own_logs(x, 1))-1, out
for secs in (30, 45, 120):
    for rms in (.03, .003):
        for leak in (True, False):
            v = [run_one(secs, rms, leak, s) for s in range(1, 7)]
            print(f"{secs:4} s, grid rms {rms*1000:3.0f} mHz, {'LEAK ' if leak else 'clean'}: decoys {v[0][0]:3}, own trace first in {sum(a[1][0] == 0 for a in v)}/6 (ranks {[a[1][0] for a in v]}), true-log z {np.round([a[1][3] for a in v], 1)}", flush=True)
