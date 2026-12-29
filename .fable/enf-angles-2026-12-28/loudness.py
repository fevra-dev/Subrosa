"""R2: neighbouring harmonics make the loudness of the cells beat at 50 and 100 Hz. Which cells keep least of that, and what does it cost?

    ENF_SECONDS=600 /usr/local/bin/python3 loudness.py FILES HUM_DB

Everything is redrawn above 190 Hz in cells of `ms`, each read up to `late` ms too early or too late, at random. Below, 64 ms as in five().
`scrub` is left out and the hum is louder than in long.py, to make the trace easy to compare. One wrong log shows what chance gives.
"""
import aware
from whole import *


def moved(x, rng, ms, late):
    n, j = R * ms // 1000, R * late // 1000
    w = np.sin(np.pi * (np.arange(n) + 0.5) / n)
    y, out = np.pad(x, n + j), np.zeros(R * S + 2 * n)
    for i in range(0, len(out) - n + 1, n // 2):
        a = i + j + (rng.integers(-j, j + 1) if j else 0)
        Z = np.abs(np.fft.rfft(y[a:a + n] * w)) * np.exp(2j * np.pi * rng.random(n // 2 + 1))
        out[i:i + n] += np.fft.irfft(Z, n) * w
    return 2 ** 0.5 * out[n:-n]


def redraw(x, rng, ms, late):
    low = 1 - ramp(F, 190, 40)
    return np.fft.irfft(np.fft.rfft(2 ** 0.5 * cells(x, rng, 64, 0)) * low + np.fft.rfft(moved(x, rng, ms, late)) * np.sqrt(1 - low ** 2), R * S)


if __name__ == "__main__":
    rows = {}
    for seed in range(1, int(sys.argv[1]) + 1):
        g = np.random.default_rng(seed + 9000)
        logs_ = logs(seed + 700, S)
        C = cyc(logs_, S)
        clean = np.concatenate([speech(60, R, seed * 100 + i) for i in range(S // 60)]) + 0.001 * g.standard_normal(R * S)
        h = hum(S, R, 50, logs_[0], {k: 1.0 for k in range(1, 61)}, seed)
        x = clean + h * 10 ** (float(sys.argv[2]) / 20) * clean.std() / h.std()
        x = untone(x, g)[0]
        for ms, late in ((16, 0), (16, 5), (16, 10), (32, 0), (32, 10)):
            y = redraw(x, g, ms, late)
            v = aware.attack_cells(y, C, 50), aware.attack_cells(y, np.roll(C, 7, 0), 50), estoi(clean[: 60 * R], y[: 60 * R])
            rows.setdefault((ms, late), []).append(v)
            print(seed, ms, late, *(f"{u:.3f}" for u in v), flush=True)
    for (ms, late), v in rows.items():
        v = np.array(v)
        print(f"cells of {ms} ms, moved by up to {late:2} ms: true log median {np.median(v[:, 0]):.2f}, most {v[:, 0].max():.2f} | wrong log most {v[:, 1].max():.2f} | ESTOI {np.median(v[:, 2]):.3f}")
