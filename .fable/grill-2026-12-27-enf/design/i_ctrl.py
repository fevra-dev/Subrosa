"""1. Positive control: 60 Hz hum added to real files, blind tracker against today's check. Level relative to the file's own rms.
2. Self-check by rank: does the extracted trace beat all of its own shifted, reversed and inverted copies?"""
import numpy as np, os, random, subprocess
from enflib import *; from attack import logs_for; from b_side import agc, compressor, shell; from h_blind import z, comb, side, H
import c_lib as C
R = 8000
fs = subprocess.run(["find", *[os.path.expanduser(f"~/{d}") for d in ("Music", "Desktop", "Documents")], "-iname", "*.wav", "-size", "+3M", "-size", "-80M"], capture_output=True, text=True).stdout.splitlines()
random.Random(7).shuffle(fs); k = 0
for f in fs:
    if k == 12: break
    try: x, r = load(f)
    except Exception: continue
    if len(x) != 2 or x.shape[1] < 60*r: continue
    x = x[0, :60*r]; X = np.fft.rfft(x)[:30*R+1]; X[-1] = 0; y = np.fft.irfft(X, 60*R)*60*R/len(x)
    if np.abs(y).max() < 1e-4: continue
    k += 1; rms = y.std(); out = []
    for db in (-30, -40, -50):
        v = y+hum(len(y), R, 60., logs_for(k)[0], H[:10], rms*10**(db/20)); v *= .9/max(np.abs(v).max(), .9)
        save("audio/i.wav", [v], R, "f32"); out.append(f"{db} dB: comb {z(comb, v, H)[1]:5.1f} check rc={run('check', 'audio/i.wav')[0]}")
    print(f"real {k} + hum | "+" | ".join(out), flush=True)
n = 120*R
def one(tag, lev, ride, seeds):
    rows = []
    for s in seeds:
        r = np.random.default_rng(s); lg = logs_for(s); syl = np.convolve(np.repeat(r.random(600) > .5, R//5).astype(float), np.hanning(400)/200, 'same')
        x = .01*r.standard_normal(n)+(.15*syl*r.standard_normal(n) if ride is compressor else 0)+hum(n, R, 50., lg[0], [1, 2, 3], lev)
        if ride: x = x*ride(r, x)
        o = "audio/i.o.wav"
        if os.path.exists(o): os.remove(o)
        save("audio/i.wav", [x], R); run("scrub", "audio/i.wav", o); y = load(o)[0][0]; own = C.own_logs(x, 1); q = []
        for L in (own, lg):
            a, b, c = np.zeros(len(L)), np.zeros(len(L)), np.zeros(len(L))
            for k in (1, 2, 3):
                v = coherent_scores(y, R, 50., k, L, seg=10.); a += v/v[1:].mean(); v = shell(y, k, L, 1, 16); b += v/v[1:].mean(); v = shell(y, k, L, 1, 4); c += v/v[1:].mean()
            q.append([judge(t) for t in (a, b, c)])
        rows.append((sum(t['rank'] == 0 for t in q[0]) > 0, max(t['z'] for t in q[0]), max(t['z'] for t in q[1])))
    print(f"{tag:18} refused by rank {sum(a for a, _, _ in rows)}/{len(rows)} | self z {np.round([b for _, b, _ in rows], 1)} | true z {np.round([c for _, _, c in rows], 1)}", flush=True)
one("steady .02", .02, None, range(1, 13)); one("gain ride .005", .005, agc, range(1, 5)); one("compressor .02", .02, compressor, range(1, 5)); one("compressor .005", .005, compressor, range(1, 5))
