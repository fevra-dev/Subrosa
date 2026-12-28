"""Quiet hum above the 20th harmonic: which idea hides it, and what is left of the speech?

    /usr/local/bin/python3 above20.py FILES LEVEL_DB [IDEA ...]

Copy beside lib.py, speech_cost.py and enflib.py (from .fable/grill-2026-12-27-enf), a release binary `enf` and a folder `audio`.
One minute of computer speech at 8 kHz with a noise floor 34 dB below it, and hum on harmonics 21 to 60 of 60 Hz, LEVEL_DB against the
speech. The attacker holds the grid's log among 200 wrong ones and tries every harmonic, all together, the sidebands, and the 60 and
120 Hz flutter of the loudness. A lead above 1.3 is a leak. Pass marks, set before the first run: no leak in 10 files, ESTOI 0.85.
"""
from lib import *
from speech_cost import estoi

R, S, CUT = 8000, int(os.environ.get("ENF_SECONDS", 60)), 1230.0
KS = range(21, 61)
F = np.fft.rfftfreq(R * S, 1 / R)


def ramp(f, at, width):
    return np.clip((f - at) / width + 0.5, 0, 1)


def bands(edges):
    return [np.sqrt(ramp(F, a, 60) * (1 - ramp(F, b, 60))) for a, b in zip(edges, edges[1:])]


def below(x):
    return np.fft.irfft(np.fft.rfft(x) * (1 - ramp(F, CUT, 60)), R * S)


def slow(p, hz):
    return np.maximum(np.fft.irfft(np.fft.rfft(p) * np.exp(-0.5 * (F / (hz / 1.18)) ** 2) * (F < 45), R * S), 0)


def vocode(x, rng, count, hz):
    """Above CUT keep only how loud each band is, slower than `hz`, and put noise there."""
    out, X, N = below(x), np.fft.rfft(x), np.fft.rfft(rng.standard_normal(R * S))
    for m in bands(np.geomspace(CUT, 3900, count + 1)):
        noise = np.fft.irfft(N * m, R * S)
        noise /= np.sqrt(slow(noise ** 2, hz)) + 1e-9
        loud = np.sqrt(slow(np.fft.irfft(X * m, R * S) ** 2, hz))
        out += np.fft.irfft(np.fft.rfft(noise * loud) * m, R * S)
    return out


def scatter(x, rng, ms):
    """Above CUT keep the loudness of every short cell and draw its phase at random."""
    n = int(R * ms / 1000) // 2 * 2
    w = np.sin(np.pi * (np.arange(n) + 0.5) / n)
    y, hop, out = np.pad(x, n), n // 2, np.zeros(R * S + 2 * n)
    high = np.arange(n // 2 + 1) * R / n >= CUT
    for i in range(0, len(y) - n + 1, hop):
        Z = np.fft.rfft(y[i:i + n] * w)
        Z[high] = np.abs(Z[high]) * np.exp(2j * np.pi * rng.random(high.sum()))
        out[i:i + n] += np.fft.irfft(Z, n) * w
    return out[n:-n]


def floor(x, rng, db):
    """Above CUT add steady noise, `db` above the quietest tenth of each band."""
    out, X, N = x.copy(), np.fft.rfft(x), np.fft.rfft(rng.standard_normal(R * S))
    for m in bands(np.geomspace(CUT, 3900, 7)):
        quiet = np.quantile(slow(np.fft.irfft(X * m, R * S) ** 2, 16), 0.1)
        noise = np.fft.irfft(N * m, R * S)
        out += noise * np.sqrt(quiet / np.mean(noise ** 2)) * 10 ** (db / 20)
    return out


def tool(x, *options):
    code, _, y = scrub(x[None], R, "--always", *options, tag="a20")
    return y[0], code


IDEAS = {
    "nothing done": lambda x, g: x,
    "--always": lambda x, g: tool(x),
    "--always --harmonics 60": lambda x, g: tool(x, "--harmonics", "60"),
    "noise vocoder, 6 bands, 16 Hz": lambda x, g: vocode(x, g, 6, 16),
    "noise vocoder, 16 bands, 16 Hz": lambda x, g: vocode(x, g, 16, 16),
    "random phase, 16 ms": lambda x, g: scatter(x, g, 16),
    "random phase, 32 ms": lambda x, g: scatter(x, g, 32),
    "random phase, 64 ms": lambda x, g: scatter(x, g, 64),
    "noise floor +6 dB": lambda x, g: floor(x, g, 6),
    "noise floor +12 dB": lambda x, g: floor(x, g, 12),
    "noise floor +20 dB": lambda x, g: floor(x, g, 20),
    "nothing above 1230 Hz": lambda x, g: below(x),
}


def flutter(x, C):
    """The lead from the loudness above CUT, which every pair of neighbouring harmonics shakes at 60 and 120 Hz."""
    X = np.fft.rfft(x)
    best = 0
    for lo, hi in [(CUT, 3900), (CUT, 2100), (2100, 3900)]:
        y = np.fft.irfft(X * bands([lo, hi])[0], R * S)
        for y in (y ** 2, np.abs(y)):
            Y, total = np.fft.rfft(y), 0
            for m in (1, 2, 3, 4):
                z = band(Y, S, 60 * m, 0.5 + 0.1 * m)
                s = np.abs((np.exp(-2j * np.pi * m * C[:, : len(z)]) * z).sum(1)) ** 2
                total = total + s / s[1:].mean()
                best = max(best, stat(s)[0], stat(total)[0])
    return best


if __name__ == "__main__":
    files, level = int(sys.argv[1]), float(sys.argv[2])
    chosen = sys.argv[3:] or list(IDEAS)
    rows = {name: [] for name in chosen}
    for seed in range(1, files + 1):
        g = np.random.default_rng(seed)
        logs_ = logs(seed + 300, S)
        C = cyc(logs_, S)
        clean = speech(S, R, seed + 60) + 0.001 * g.standard_normal(R * S)
        h = hum(S, R, 60, logs_[0], {k: 1.0 for k in KS}, seed)
        x = clean + h * 10 ** (level / 20) * clean.std() / h.std()
        for name in chosen:
            y, code = IDEAS[name](x, g), ""
            if isinstance(y, tuple):
                y, code = y
            lead = attack(y[None], R, 60, C, ks=KS)
            found = max(v[0] for k, v in lead.items() if k != "bestk")
            rows[name].append((found, max(lead["hi"][0], lead["all"][0]), flutter(y, C), estoi(clean, y), code))
    print(f"hum on harmonics 21 to 60, {level:.0f} dB, {files} files")
    print(f"{'':32} leaks | lead median, most | all harmonics | flutter | ESTOI | exit")
    for name, r in rows.items():
        top = [max(v[0], v[2]) for v in r]
        exits = "".join(str(v[4]) for v in r)
        print(f"{name:32} {sum(t > 1.3 for t in top):2} of {files} | {np.median(top):5.2f} {max(top):6.2f} | {max(v[1] for v in r):5.2f} | {max(v[2] for v in r):5.2f} | {np.median([v[3] for v in r]):.3f} | {exits}", flush=True)
