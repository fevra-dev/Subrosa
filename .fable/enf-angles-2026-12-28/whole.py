"""The random-phase idea on the whole range, also as the filler inside the bands that --always replaces.

    /usr/local/bin/python3 whole.py FILES LEVEL_DB SUPPLY_HZ TOP [IDEA ...]

As above20.py, but hum on harmonics 1 to TOP, and a supply that may be off nominal: 50.6 is mains hum on a tape
that runs 1.2% fast, which the attacker is taken to know. The attack that knows about the cells is in aware.py.
"""
import above20 as a
from above20 import *


def cells(x, rng, ms, low):
    a.CUT, kept = low, a.CUT
    try:
        return scatter(x, rng, ms)
    finally:
        a.CUT = kept


def comb(first, last):
    """1 inside the bands --always replaces, 0 a little beside them."""
    gain = np.ones(len(F))
    for grid in (50, 60):
        for k in range(first, last + 1):
            for d in (-0.1, 0, 0.1):
                gain *= (r := (F - k * (grid + d)) ** 2) / (r + (0.25 * k) ** 2)
    return 1 - gain


def fill(x, rng, ms, last, low):
    """Random phase inside the bands of harmonics 1 to `last`, and everywhere above `low`."""
    m = np.maximum(comb(1, last), ramp(F, low, 60))
    X, Y = np.fft.rfft(x), np.fft.rfft(cells(x, rng, ms, 0))
    return np.fft.irfft(X * (1 - m) + Y * m, R * S)


IDEAS = {
    "nothing done": lambda x, g: x,
    "--always": lambda x, g: tool(x),
    "bands 1-20, cells 16 ms": lambda x, g: fill(x, g, 16, 20, 9e9),
    "bands 1-20, cells 32 ms": lambda x, g: fill(x, g, 32, 20, 9e9),
    "bands 1-20 + all above 1230, 16 ms": lambda x, g: fill(x, g, 16, 20, 1230),
    "bands 1-20 + all above 1230, 32 ms": lambda x, g: fill(x, g, 32, 20, 1230),
    "bands 1-12 + all above 700, 16 ms": lambda x, g: fill(x, g, 16, 12, 700),
    "bands 1-12 + all above 700, 32 ms": lambda x, g: fill(x, g, 32, 12, 700),
    "bands 1-6 + all above 330, 32 ms": lambda x, g: fill(x, g, 32, 6, 330),
    "everything, 16 ms": lambda x, g: cells(x, g, 16, 0),
    "everything, 32 ms": lambda x, g: cells(x, g, 32, 0),
    "everything, 64 ms": lambda x, g: cells(x, g, 64, 0),
}


if __name__ == "__main__":
    files, level, f0, top_k = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    IDEAS = {name: IDEAS[name] for name in sys.argv[5:] or IDEAS}
    rows = {name: [] for name in IDEAS}
    for seed in range(1, files + 1):
        g = np.random.default_rng(seed)
        logs_ = logs(seed + 300, S)
        C = cyc(logs_, S)
        clean = speech(S, R, seed + 60) + 0.001 * g.standard_normal(R * S)
        h = hum(S, R, f0, logs_[0], {k: 1.0 for k in range(1, top_k + 1)}, seed)
        x = clean + h * 10 ** (level / 20) * clean.std() / h.std()
        for name, idea in IDEAS.items():
            y, code = idea(x, g), ""
            if isinstance(y, tuple):
                y, code = y
            lead = attack(y[None], R, f0, C, ks=range(1, 61))
            rows[name].append(
                (
                    max(v[0] for k, v in lead.items() if k != "bestk"),
                    lead["all"][0],
                    estoi(clean, y),
                    code,
                )
            )
    print(f"hum on harmonics 1 to {top_k} of {f0} Hz, {level:.0f} dB, {files} files")
    print(f"{'':36} leaks | lead median, most | all harmonics | ESTOI | exit")
    for name, r in rows.items():
        top = [v[0] for v in r]
        exits = "".join(str(v[3]) for v in r)
        print(f"{name:36} {sum(t > 1.3 for t in top):2} of {files} | {np.median(top):5.2f} {max(top):6.2f} | {max(v[1] for v in r):5.2f} | {np.median([v[2] for v in r]):.3f} | {exits}", flush=True)
