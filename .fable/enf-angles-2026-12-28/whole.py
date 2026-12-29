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


def quiet_fill(x, rng, ms, last, low):
    """fill() as first tried, 3 dB too quiet: ten_files.log, off_nominal_and_chance.log and the first listening samples."""
    m = np.maximum(comb(1, last), ramp(F, low, 60))
    X, Y = np.fft.rfft(x), np.fft.rfft(cells(x, rng, ms, 0))
    return np.fft.irfft(X * (1 - m) + Y * m, R * S)


def fill(x, rng, ms, last, low):
    """Random phase inside the bands of harmonics 1 to `last`, and everywhere above `low`, as loud as the sound was.

    Each cell is windowed twice, which costs 3 dB. At the edge of a band the old and the new sound add up in power."""
    m = np.maximum(comb(1, last), ramp(F, low, 60))
    X, Y = np.fft.rfft(x), np.fft.rfft(2 ** 0.5 * cells(x, rng, ms, 0))
    return np.fft.irfft(X * (1 - m) + Y * np.sqrt(1 - (1 - m) ** 2), R * S)


CELLS = (64, os.environ.get("ENF_CELL_MS", "pauses"))


def pauses(x, rng):
    """Cells of 16 ms while the sound is loud, which sounds best, and of 32 ms where it is less than 15 dB above its quietest tenth."""
    w = np.hanning(R // 20)
    db = 10 * np.log10(np.convolve(x ** 2, w / w.sum(), "same") + 1e-12)
    loud = np.clip((db - np.quantile(db, 0.1) - 12) / 6, 0, 1)
    return cells(x, rng, 16, 0) * np.sqrt(loud) + cells(x, rng, 32, 0) * np.sqrt(1 - loud)


def replaced(x, rng, shares, ms=CELLS):
    """`x` with parts of its spectrum, `shares[i]` of 0 to 1, redrawn in cells of `ms[i]`, all as loud as before.

    Cells of 16 ms everywhere, used until loudness.log, let neighbouring harmonics shake their loudness, which dates a long recording."""
    out, left = np.zeros(len(F), complex), np.ones(len(F))
    for share, size in zip(shares, ms):
        m = left * share
        drawn = pauses(x, rng) if size == "pauses" else cells(x, rng, int(size), 0)
        out += np.fft.rfft(2 ** 0.5 * drawn) * np.sqrt(left ** 2 - (left - m) ** 2)
        left = left - m
    return np.fft.irfft(out + np.fft.rfft(x) * left, R * S)


def four(x, rng):
    """Bands of harmonics 1 to 14, so that none of either grid is left out, and everything above 700 Hz. (Until hole.py it was 12, which
    left 650 Hz open: final.log and the second listening samples.) A cell of 16 ms cannot tell 50 Hz from a voice at 100 Hz, and would
    fill it with rumble that `check` takes for hum: hence 64 ms for harmonics 1 to 3."""
    return replaced(x, rng, (comb(1, 3), np.maximum(comb(4, 14), ramp(F, 700, 60))))


def five(x, rng):
    """Everything, in cells of 64 ms below 190 Hz."""
    return replaced(x, rng, (1 - ramp(F, 190, 40), np.ones(len(F))))


FRAME = 32768


def untone(x, rng, over=8.0, frames=8):
    """Replace with noise, as loud as the sound beside it, what stands `over` times (in power) above that sound for some `frames` seconds."""
    n, hop = FRAME, FRAME // 4
    w = np.sin(np.pi * (np.arange(n) + 0.5) / n)
    y = np.pad(x, (n, 2 * n))
    starts = range(0, len(y) - n + 1, hop)
    Z = np.array([np.fft.rfft(y[i:i + n] * w) for i in starts], np.complex64)
    P = np.abs(Z) ** 2
    blocks = P[:, : n // 2].reshape(len(P), -1, 64)
    centres = np.arange(blocks.shape[1]) * 64 + 31.5
    level = np.log(np.median(blocks, 2) + 1e-20)
    beside = np.exp([np.interp(np.arange(n // 2 + 1), centres, row) for row in level])
    ratio = P / beside
    total = np.cumsum(np.vstack([np.zeros(ratio.shape[1]), ratio]), 0)
    at = np.arange(len(P))
    a, b = np.clip(at - frames // 2, 0, None), np.clip(at + frames // 2, None, len(P))
    stays = (total[b] - total[a]) / (b - a)[:, None] > over
    lasting = np.zeros_like(stays)
    for d in range(-frames // 2, frames // 2 + 1):
        lasting |= np.roll(stays, d, 0)
    for d in (-1, 1):
        lasting |= np.roll(lasting, d, 1)
    noise = (rng.standard_normal(Z.shape) + 1j * rng.standard_normal(Z.shape)) * np.sqrt(beside / np.log(2) / 2)
    Z = np.where(lasting, noise, Z)
    out = np.zeros(len(y))
    for i, z in zip(starts, Z):
        out[i:i + n] += np.fft.irfft(z, n) * w / 2
    return out[n:n + len(x)], lasting.mean()


def plain(x):
    """What `scrub` makes of it without options: loud hum found and replaced. One channel or several."""
    code, _, y = scrub(np.atleast_2d(x), R, tag="plain")
    return (x if y is None else y.reshape(x.shape)), code


def chain(way):
    """The steps in order: `scrub`, then tones that stay, then random phase."""
    def steps(x, g):
        y = plain(x)[0]
        return np.array([way(untone(c, g)[0], g) for c in np.atleast_2d(y)]).reshape(x.shape)
    return steps


IDEAS = {
    "four": four,
    "five": five,
    "four, all steps": chain(four),
    "five, all steps": chain(five),
    "nothing done": lambda x, g: x,
    "--always": lambda x, g: tool(x),
    "bands 1-20, cells 16 ms": lambda x, g: fill(x, g, 16, 20, 9e9),
    "bands 1-20, cells 32 ms": lambda x, g: fill(x, g, 32, 20, 9e9),
    "bands 1-20 + all above 1230, 16 ms": lambda x, g: fill(x, g, 16, 20, 1230),
    "bands 1-20 + all above 1230, 32 ms": lambda x, g: fill(x, g, 32, 20, 1230),
    "bands 1-12 + all above 700, 16 ms": lambda x, g: fill(x, g, 16, 12, 700),
    "bands 1-12 + all above 700, 32 ms": lambda x, g: fill(x, g, 32, 12, 700),
    "bands 1-6 + all above 330, 32 ms": lambda x, g: fill(x, g, 32, 6, 330),
    "everything, 16 ms": lambda x, g: 2 ** 0.5 * cells(x, g, 16, 0),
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
