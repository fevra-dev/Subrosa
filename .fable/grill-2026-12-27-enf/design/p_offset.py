"""X5: how far from 50 or 60 Hz `scrub --always` still covers hum too quiet to be found.
p_offset.py WORK FILES LEVEL   WORK holds the release binary as `enf` and a folder `audio`. Log: p.log.
Hum at LEVEL on harmonics 1 to 10, noise at 0.01 rms, 120 s, wander 0.02 Hz rms round 60 Hz plus the offset. Printed: exit codes, and
the true log's lead over the best of 100 wrong ones with the same offset, all ten harmonics together; above 1.3 is a leak."""
import os, sys
import numpy as np
import enflib
from enflib import save, load, Log
W = os.path.abspath(sys.argv[1]); enflib.BIN = W + "/enf"; R, S = 8000, 120; n = R * S; t = np.arange(n) / R; br = 32; tb = np.arange(S * br) / br

def lead(x, logs, offset):
    X = np.fft.rfft(x); cyc = np.array([l.cycles(tb) + offset * tb for l in logs]); total = 0
    for k in range(1, 11):
        w = int((1.5 + .5 * k) * S); d = np.arange(-w, w + 1); Z = np.zeros(len(tb), complex); Z[d % len(tb)] = X[60 * k * S + d]
        s = np.abs((np.fft.ifft(Z)[None] * np.exp(-2j * np.pi * k * cyc)).sum(1)) ** 2; total = total + s / s[1:].mean()
    return float(np.sqrt(total[0] / total[1:].max()))

for offset in (0, .05, .1, .15, .2, .25, .3):
    codes, before, after = [], [], []
    for seed in range(1, int(sys.argv[2]) + 1):
        logs = [Log(seed, .02, S + 5)] + [Log(10_000 + 1000 * seed + i, .02, S + 5) for i in range(100)]
        cyc = (60 + offset) * t + logs[0].cycles(t); x = .01 * np.random.default_rng(seed).standard_normal(n) + float(sys.argv[3]) * sum(np.sin(2 * np.pi * k * cyc + k) for k in range(1, 11))
        p, q = W + "/audio/p.wav", W + "/audio/p.out.wav"
        if os.path.exists(q): os.remove(q)
        save(p, x, R, "f32"); codes.append(enflib.run("scrub", "--always", p, q)[0]); before.append(lead(x, logs, offset)); after.append(lead(load(q)[0][0], logs, offset))
    print(f"offset {offset:4} Hz: exit {codes} | before {np.round(np.sort(before), 2).tolist()} | after {np.round(np.sort(after), 2).tolist()}", flush=True)
