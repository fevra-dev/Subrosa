"""Task 5: can the hum added to a real recording still be dated after `scrub`, and does the exit code say so?
real_dates.py WORK FILES FROM_FILE LEVEL [--always | control]   `control` adds no hum and does not scrub. WORK as for real_sweep.py; the material, the hum and its log are the same.
One line per file: exit code, and the true log's lead over the best of 100 wrong ones, harmonics 1 to 10 together, in the best of left,
right, sum and difference, before and after. Above 1.3 is a leak; a file not above it before cannot show one. Log: the end of r.log."""
import os, sys
import numpy as np
ARGS = sys.argv[:]; sys.argv = [ARGS[0], *ARGS[1:4]]
import real_sweep as r
from enflib import save, load, Log
LEVEL = float(ARGS[4]); W = r.WORK; br = 32

def lead(x, rate, f0, logs):
    S = x.shape[1] // rate; tb = np.arange(S * br) / br; cyc = np.array([l.cycles(tb) for l in logs]); best = 0
    mixes = list(x) + ([x[0] + x[1], x[0] - x[1]] if len(x) > 1 else [])
    for m in mixes:
        X = np.fft.rfft(m[:S * rate]); total = 0
        for k in range(1, 11):
            w = int((1.5 + .5 * k) * S); d = np.arange(-w, w + 1); Z = np.zeros(len(tb), complex); Z[d % len(tb)] = X[f0 * k * S + d]
            s = np.abs((np.fft.ifft(Z)[None] * np.exp(-2j * np.pi * k * cyc)).sum(1)) ** 2; total = total + s / (s[1:].mean() + 1e-30)
        best = max(best, float(np.sqrt(total[0] / total[1:].max())))
    return best

for n, name, x, rate in r.material():
    t = np.arange(x.shape[1]) / rate; f0 = (50, 60)[n % 2]; logs = [Log(n, .02, 65)] + [Log(10_000 + 1000 * n + i, .02, 65) for i in range(100)]
    hum = sum(np.sin(2 * np.pi * k * (f0 * t + logs[0].cycles(t)) + k * k) for k in range(1, 11)); hum *= np.sqrt(np.mean(x * x)) / hum.std(); x = x + 10 ** (LEVEL / 20) * hum
    if ARGS[5:] == ['control']: print(f'file {n:2} no hum added | lead {lead(x - 10 ** (LEVEL / 20) * hum, rate, f0, logs):.2f}', flush=True); continue
    p, q = f"{W}/d{r.START}.wav", f"{W}/d{r.START}.out.wav"
    if os.path.exists(q): os.remove(q)
    save(p, x, rate, "f32"); code, _ = r.run("NEW", "scrub", *ARGS[5:], p, q); after = lead(load(q)[0], rate, f0, logs) if os.path.exists(q) and os.path.getsize(q) else float("nan")
    print(f"file {n:2} hum {f0} Hz {LEVEL:.0f} dB | exit {code} | lead {lead(x, rate, f0, logs):.2f} -> {after:.2f}", flush=True)
for f in () if ARGS[5:] == ['control'] else (p, q):
    if os.path.exists(f): os.remove(f)
