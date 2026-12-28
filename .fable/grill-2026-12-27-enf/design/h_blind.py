"""check as the attacker: no log, no original. Path score of the best drifting line, all harmonics together, at 50 and 60 Hz, against
the same search at 12 frequencies that are no supply. 'comb' = the harmonics; 'side' = the squared sidebands (0.75k to 16 Hz away)."""
import numpy as np, sys, os, random, subprocess
from enflib import *; from attack import logs_for; from b_side import agc, compressor
R = 8000; DEC = [43.19, 44.43, 45.31, 46.37, 47.21, 48.27, 51.79, 52.83, 53.61, 54.47, 56.29, 57.13]
def path(E, g):
    D = np.abs(np.subtract.outer(g, g))/.03; V = E[0]
    for e in E[1:]: V = (V[None]-D).max(1)+e
    return V.max()/len(E)
def comb(x, bases, ks, win=8, span=.3):
    S = len(x)//R; X = np.fft.rfft(x[:S*R]); m = 1300*S; dec = np.fft.irfft(X[:m+1], 2*m); r = 2600
    L = win*r; w = np.hanning(L); N = 1 << 17; g = np.arange(-span, span+.001, .005); T = [[] for _ in bases]
    for c in range(0, S-win+1, 2):
        P = np.abs(np.fft.rfft(dec[c*r:c*r+L]*w, N))**2
        for j, b in enumerate(bases):
            e = np.zeros(len(g))
            for k in ks:
                q = np.round((b+g)*k*N/r).astype(int); f = max(int(3*np.sqrt(k)*N/r), 1)
                e += np.log1p(P[q]/np.median(P[max(q[0]-f, 0):q[-1]+f]))/np.sqrt(len(ks))
            T[j].append(e)
    return np.array([path(np.array(t), g) for t in T])
def side(x, bases, ks, win=8, span=.3):
    S = len(x)//R; x = x[:S*R]; g = np.arange(-span, span+.001, .005); out = []
    for b in bases:
        E = 0
        for k in ks:
            z, br = baseband(x, R, k*b, 16, out_rate=128); Z = np.fft.fft(z); fr = np.fft.fftfreq(len(z), 1/br); Z[np.abs(fr) < .75*k] = 0
            y = np.fft.ifft(Z)**2; L = win*br; N = 1 << 14; w = np.hanning(L); e = []
            q = np.round(2*k*g*N/br).astype(int) % N
            for c in range(0, S-win+1, 2):
                P = np.abs(np.fft.fft(y[c*br:c*br+L]*w, N))**2; e.append(np.log1p(P[q]/np.median(np.concatenate([P[:N//16], P[-N//16:]]))))
            E = E+np.array(e)/np.sqrt(len(ks))
        out.append(path(E, g))
    return np.array(out)
def z(f, x, ks):
    s = f(x, [50., 60.]+DEC, ks); d = s[2:]; return np.round((s[:2]-d.mean())/d.std(), 1)
H = list(range(1, 21))
if __name__ == "__main__":
    n = 120*R
    for name, ride in (("gain ride", agc), ("compressor", compressor)):
        for lev in (.02, .005, .001):
            res = []
            for seed in (1, 2, 3, 4):
                r = np.random.default_rng(seed); lg = logs_for(seed)[0]; syl = np.convolve(np.repeat(r.random(600) > .5, R//5).astype(float), np.hanning(400)/200, 'same')
                x = .01*r.standard_normal(n)+(.15*syl*r.standard_normal(n) if ride is compressor else 0)+hum(n, R, 50., lg, [1, 2, 3], lev); x = x*ride(r, x)
                if os.path.exists("audio/h.o.wav"): os.remove("audio/h.o.wav")
                save("audio/h.wav", [x], R); run("scrub", "audio/h.wav", "audio/h.o.wav"); res.append(z(side, load("audio/h.o.wav")[0][0], [1, 2, 3])[0])
            print(f"X1 {name} {lev}, after scrub: side z at 50 Hz {res}", flush=True)
    for lev, ks in ((.0005, H), (.00025, H), (.000125, H), (.00006, H), (.0005, [1, 2, 3]), (.00025, [1, 2, 3])):
        res = []
        for seed in (1, 2, 3, 4):
            r = np.random.default_rng(seed); x = .01*r.standard_normal(n)+hum(n, R, 50., logs_for(seed)[0], ks, lev); save("audio/h.wav", [x], R)
            res.append(f"{z(comb, x, H)[0]}/{'found' if run('check', 'audio/h.wav')[0] == 1 else 'missed'}")
        print(f"G10 {lev} on {len(ks)} harmonics: comb z at 50 Hz / today's check {res}", flush=True)
    c = np.array([np.concatenate([z(comb, x, H), z(side, x, [1, 2, 3])]) for s in range(20) for x in [.01*np.random.default_rng(300+s).standard_normal(n)]])
    print("no hum, 20 files x 2 grids: comb max", c[:, :2].max(), "side max", c[:, 2:].max(), flush=True)
    fs = subprocess.run(["find", *[os.path.expanduser(f"~/{d}") for d in ("Music", "Desktop", "Documents")], "-iname", "*.wav", "-size", "+3M", "-size", "-80M"], capture_output=True, text=True).stdout.splitlines()
    random.Random(7).shuffle(fs); k = 0
    for f in fs:
        if k == 24: break
        try: x, r = load(f)
        except Exception: continue
        if len(x) != 2 or x.shape[1] < 60*r: continue
        x = x[0, :60*r]; X = np.fft.rfft(x)[:30*R+1]; X[-1] = 0; y = np.fft.irfft(X, 60*R)*60*R/len(x)
        if np.abs(y).max() < 1e-4: continue
        k += 1; save("audio/h.wav", [y], R); print(f"real {k}: today's check rc={run('check', 'audio/h.wav')[0]} comb z {z(comb, y, H)} side z {z(side, y, [1, 2, 3])}", flush=True)
