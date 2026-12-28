"""False alarms: harmonics above 6 dB, whitened against today's list. Candidates 49.6/50/50.4 and 59.6/60/60.4, harmonics 1-20."""
import numpy as np, random, os, subprocess, a_white as A
from enflib import *; from attack import logs_for
A_n = 60*8000
src = open('a_white.py').read().replace("np.arange(-8, 9)/10", "np.array([-.4, 0, .4])").replace("R, S = 8000, 120", "R, S = 8000, 60")
ns = {"__name__": "x"}; exec(src, ns); stft, scores, R, n = ns['stft'], ns['scores'], ns['R'], ns['n']
def row(tag, ch):
    V = stft(ch); t, w = scores(V, False), scores(V, True)
    print(f"{tag:34} above 6 dB: today {int((t>6).sum()):3} white {int((w>6).sum()):3} only white {int(((w>6)&(t<=6)).sum()):3} only today {int(((t>6)&(w<=6)).sum()):3} | max today {t.max():5.1f} white {w.max():5.1f}", flush=True)
for seed in range(5):
    rng = np.random.default_rng(900+seed); C = .05*rng.standard_normal(n); e = lambda a=.001: a*rng.standard_normal(n)
    row("no hum, panned", [C+e(), .6*C+e()]); row("no hum, separate", [e(.05), e(.05)])
    row("no hum, 6 channels", [C*g+e(.01) for g in (1, .8, .6, .4, .2, 0)])
    q = np.round(C*32767)/32768; row("no hum, dual mono 16-bit", [q, q.copy()])
    row("CONTROL hum .002 in both", [e(.01)+hum(n, R, 50., logs_for(seed)[0], [1, 2, 3], .002) for _ in range(2)])
fs = subprocess.run(["find", os.path.expanduser("~/Music"), os.path.expanduser("~/Desktop"), os.path.expanduser("~/Documents"), "-iname", "*.wav", "-size", "+3M", "-size", "-80M"], capture_output=True, text=True).stdout.splitlines()
random.Random(7).shuffle(fs); done = 0; print("wav files found:", len(fs))
for f in fs:
    if done == 24: break
    try: x, r = load(f)
    except Exception: continue
    if len(x) != 2 or x.shape[1] < 60*r: continue
    x = x[:, :60*r]; X = np.fft.rfft(x)[:, :n//2+1]; X[:, -1] = 0; y = np.fft.irfft(X, n)*n/x.shape[1]
    if np.abs(y).max() < 1e-4: continue
    done += 1; row(f"real {done}", y)
