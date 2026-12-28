import numpy as np, struct, subprocess, os
W = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(W, "enf")
AUD = os.path.join(W, "audio")

def save(path, chans, rate, enc="i16"):
    x = np.asarray(chans, dtype=float)
    if x.ndim == 1: x = x[None]
    nch, n = x.shape
    inter = x.T.reshape(-1)
    if enc == "f32":
        raw = inter.astype('<f4').tobytes(); tag, bits = 3, 32
    elif enc == "i16":
        raw = np.clip(np.round(inter * 32767), -32768, 32767).astype('<i2').tobytes(); tag, bits = 1, 16
    elif enc == "i24":
        v = np.clip(np.round(inter * 8388607), -8388608, 8388607).astype('<i4')
        b = v.view(np.uint8).reshape(-1, 4)[:, :3]; raw = b.tobytes(); tag, bits = 1, 24
    elif enc == "i32":
        v = np.clip(np.round(inter * 2147483647), -2147483648, 2147483647).astype('<i4'); raw = v.tobytes(); tag, bits = 1, 32
    elif enc == "u8":
        v = np.clip(np.round(inter * 127 + 128), 0, 255).astype('u1'); raw = v.tobytes(); tag, bits = 1, 8
    w = bits // 8
    pad = b"\0" if len(raw) & 1 else b""
    hdr = b"RIFF" + struct.pack("<I", 36 + len(raw) + len(pad)) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, tag, nch, rate, rate * w * nch, w * nch, bits) + b"data" + struct.pack("<I", len(raw))
    open(path, "wb").write(hdr + raw + pad)

def load(path):
    b = open(path, "rb").read()
    i = 12; fmt = data = None
    while i + 8 <= len(b):
        cid = b[i:i+4]; sz = struct.unpack("<I", b[i+4:i+8])[0]
        if cid == b"fmt ": fmt = b[i+8:i+8+sz]
        if cid == b"data": data = b[i+8:i+8+sz]
        i += 8 + sz + (sz & 1)
    tag, nch, rate = struct.unpack("<HHI", fmt[:8]); bits = struct.unpack("<H", fmt[14:16])[0]
    if tag == 0xFFFE: tag = struct.unpack("<H", fmt[24:26])[0]
    if tag == 3: v = np.frombuffer(data, '<f4').astype(float)
    elif bits == 16: v = np.frombuffer(data[:len(data)//2*2], '<i2') / 32768.0
    elif bits == 24:
        a = np.frombuffer(data[:len(data)//3*3], np.uint8).reshape(-1, 3).astype(np.int32)
        v = ((a[:, 0] | (a[:, 1] << 8) | (a[:, 2] << 16)) << 8 >> 8) / 8388608.0
    elif bits == 32: v = np.frombuffer(data, '<i4') / 2147483648.0
    n = len(v) // nch
    return v[:n*nch].reshape(n, nch).T, rate

def run(*args):
    p = subprocess.run([BIN, *map(str, args)], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr

class Log:
    """Grid-like wander: slow swings, rms `rms` Hz; returns phase in cycles added to nominal."""
    def __init__(self, seed, rms=0.03, secs=180):
        r = np.random.default_rng(seed)
        # AR(1) frequency deviation at 1 Hz with correlation time ~20 s, then smooth
        a = np.exp(-1 / 20.0); e = r.standard_normal(secs + 60)
        f = np.zeros(secs + 60)
        for i in range(1, len(f)): f[i] = a * f[i-1] + np.sqrt(1 - a*a) * e[i]
        f = f[60:]; f = (f - f.mean()) / f.std() * rms
        self.f = f; self.secs = secs
    def dev(self, t):  # Hz deviation at time t (s)
        return np.interp(t, np.arange(self.secs), self.f)
    def cycles(self, t):
        tt = np.arange(self.secs + 1, dtype=float)
        c = np.concatenate([[0], np.cumsum((self.f[:-1] + self.f[1:]) / 2)])
        c = np.concatenate([c, [c[-1] + self.f[-1]]])
        return np.interp(t, tt, c[:len(tt)])

def hum(n, rate, f0, log, ks, level, phase0=None, am=None):
    t = np.arange(n) / rate
    cyc = f0 * t + log.cycles(t)
    out = np.zeros(n)
    rng = np.random.default_rng(12345)
    for k in ks:
        lv = level[k] if isinstance(level, dict) else level
        p = rng.uniform(0, 2*np.pi) if phase0 is None else phase0
        out += lv * np.sin(2*np.pi*k*cyc + p)
    if am is not None: out *= am(t)
    return out

def baseband(x, rate, fc, half_bw, out_rate=32):
    """complex baseband of band fc +- half_bw (Hz), sampled at out_rate."""
    n = len(x); X = np.fft.rfft(x); q = np.fft.rfftfreq(n, 1 / rate)
    m = np.abs(q - fc) < half_bw
    nb = int(round(n * out_rate / rate))
    Z = np.zeros(nb, complex)
    idx = np.round((q[m] - fc) * n / rate).astype(int)  # bin offsets
    Z[idx % nb] = X[m]
    return np.fft.ifft(Z) * nb / n * 2, out_rate

def coherent_scores(x, rate, f0, k, logs, seg=10.0, half_bw=None, inv=None):
    """Attacker holding a log: demodulate harmonic k with the log's phase, coherent within seg
    seconds, power summed over segments. Returns one score per log. inv: optional function of
    baseband frequency offset (Hz) giving a gain applied before demod (undo the notch)."""
    hb = half_bw if half_bw is not None else max(2.0, 1.5 * k)
    z, br = baseband(x, rate, k * f0, hb, out_rate=int(2 ** np.ceil(np.log2(4 * hb + 1))))
    if inv is not None:
        Zf = np.fft.fft(z); fr = np.fft.fftfreq(len(z), 1 / br); z = np.fft.ifft(Zf * inv(fr))
    t = np.arange(len(z)) / br
    L = int(seg * br); nseg = len(z) // L
    out = []
    for lg in logs:
        d = z * np.exp(-2j * np.pi * k * lg.cycles(t))
        s = d[:nseg*L].reshape(nseg, L).sum(1)
        out.append(np.sum(np.abs(s) ** 2))
    return np.array(out)

def track(x, rate, f0, k, win=8.0, hop=1.0, span=None, pad=8):
    """STFT peak frequency of harmonic k near k*f0 (+-span*k), scaled to the fundamental."""
    sp = span if span is not None else 0.25
    z, br = baseband(x, rate, k * f0, k * sp + 2, out_rate=int(2 ** np.ceil(np.log2(4 * (k*sp+2)))))
    L = int(win * br); H = int(hop * br); w = np.hanning(L); N = L * pad
    fr = np.fft.fftfreq(N, 1 / br); m = np.abs(fr) <= k * sp
    tr = []
    for s in range(0, len(z) - L + 1, H):
        P = np.abs(np.fft.fft(z[s:s+L] * w, N)) ** 2
        tr.append(fr[m][np.argmax(P[m])] / k)
    return np.array(tr)

def log_track(lg, nwin, win=8.0, hop=1.0):
    return np.array([(lg.cycles(s*hop + win) - lg.cycles(s*hop)) / win for s in range(nwin)])

def judge(scores):
    """lead = true/max(wrong); z of true against wrong; rank of true (0 = best)."""
    t, w = scores[0], scores[1:]
    return dict(lead=float(t / w.max()), z=float((t - w.mean()) / w.std()), rank=int((w >= t).sum()))

def coherent_shift(x, rate, f0, k, logs, shift, seg=10.0, hb=1.0):
    """Like coherent_scores but for a component at k*f0 + shift whose phase follows k * log."""
    z, br = baseband(x, rate, k * f0 + shift, hb, out_rate=8)
    t = np.arange(len(z)) / br; L = int(seg * br); nseg = len(z) // L
    out = []
    for lg in logs:
        d = z * np.exp(-2j * np.pi * k * lg.cycles(t))
        s = d[:nseg*L].reshape(nseg, L).sum(1); out.append(np.sum(np.abs(s) ** 2))
    return np.array(out)
