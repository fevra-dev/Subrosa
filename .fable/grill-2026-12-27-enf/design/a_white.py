"""X2: whitened detector (v^H N^-1 v per bin, N from the bins beside the harmonic) against today's derived() list."""
import numpy as np, sys
from enflib import *; from attack import logs_for
R, S = 8000, 120; n = R*S; K = 20; NF = 131072; W = 8*R; BH = R/NF
hann = np.hanning(W)
def stft(ch):
    top = int(1400/BH)
    return np.array([[np.fft.rfft(c[s:s+W]*hann, NF)[:top] for s in range(0, n-W+1, R)] for c in ch])  # ch,win,bin
def scores(V, white, roll=4):
    """best-stretch median dB, per (candidate, k)"""
    nc, nw, _ = V.shape; out = []
    for nom in (50., 60.):
        for d in np.arange(-8, 9)/10:
            f0 = nom+d; row = []
            for k in range(1, K+1):
                near, far = max(np.sqrt(k), k*.21), 3*np.sqrt(k); a = lambda f: int(round(f/BH))
                sw = slice(a(k*(f0-.2)), a(k*(f0+.2))+1); lo = slice(a(k*f0-far), a(k*f0-near)+1); hi = slice(a(k*f0+near), a(k*f0+far)+1)
                if white:
                    B = np.concatenate([V[:, :, lo], V[:, :, hi]], 2)
                    C = np.einsum('iwb,jwb->wij', B, B.conj())/B.shape[2]
                    c = np.cumsum(np.concatenate([np.zeros((1, nc, nc), complex), C]), 0)
                    i = np.arange(nw); u, v = np.minimum(i+roll+1, nw), np.maximum(i-roll, 0)
                    N = (c[u]-c[v])/(u-v)[:, None, None]
                    N += np.eye(nc)*(1e-9*np.trace(N, axis1=1, axis2=2).real[:, None, None]/nc+1e-30)
                    I = np.linalg.inv(N)
                    q = lambda s: np.einsum('iwb,wij,jwb->wb', V[:, :, s].conj(), I, V[:, :, s]).real.max(1)
                    r = [10*np.log10(q(sw)/np.maximum(q(lo), q(hi)))]
                else:
                    sig = list(V)+([V.mean(0)]+[V[0]-V[j] for j in range(1, nc)] if nc > 1 else [])
                    p = [np.abs(s)**2+1e-30 for s in sig]
                    r = [10*np.log10(x[:, sw].max(1)/np.maximum(x[:, lo].max(1), x[:, hi].max(1))) for x in p]
                row.append(max(max(np.median(x[a:a+24]) for a in range(0, nw-23, 8)) for x in r))
            out.append(row)
    return np.array(out)
def show(tag, ch, ks=(1, 2, 3)):
    V = stft(ch); r = []
    for w in (False, True):
        s = scores(V, w); c = 8  # 50.0 Hz
        r.append(f"{'white' if w else 'today'}: h1-3 {np.round(s[c, :3], 1)} anywhere>6dB {int((s > 6).sum())} max {s.max():.1f}")
    print(tag, "|", " | ".join(r), flush=True)
if __name__ == "__main__":
    for seed in (1, 2, 3):
        rng = np.random.default_rng(seed); lg = logs_for(seed)
        h = hum(n, R, 50., lg[0], [1, 2, 3], .0003); C = .05*rng.standard_normal(n); A = .05*rng.standard_normal(n)
        e = lambda: .001*rng.standard_normal(n)
        show(f"X2 3ch {seed}", [A+e(), C+h+e(), C-h+e()])
        for g in (.5, .7): show(f"X2 pan {g} {seed}", [C+h+e(), g*C+h+e()])
    for seed in range(8):
        rng = np.random.default_rng(900+seed); C = .05*rng.standard_normal(n); e = lambda a=.001: a*rng.standard_normal(n)
        show(f"no hum, panned {seed}", [C+e(), .6*C+e()])
        show(f"no hum, separate {seed}", [e(.05), e(.05)])
        if seed < 4:
            show(f"no hum, 6ch {seed}", [C*g+e(.01) for g in (1, .8, .6, .4, .2, 0)])
            q = np.round(C*32767)/32768; show(f"no hum, dual mono 16-bit {seed}", [q, q.copy()])
            show(f"mono hum .002, stereo noise {seed}", [e(.01)+hum(n, R, 50., logs_for(seed)[0], [1, 2, 3], .002) for _ in range(2)])
