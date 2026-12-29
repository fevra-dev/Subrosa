"""Cells that sound like 16 ms and date like 32: the operator prefers the sound of 16 ms, which leaks in long recordings (loudness.log).

    ENF_SECONDS=600 /usr/local/bin/python3 between.py FIRST LAST HUM_DB [KIND ...]      as loudness.py, everything above 190 Hz redrawn
    /usr/local/bin/python3 between.py listen FOLDER                          samples of "four" with each

`pauses 32`: 16 ms while the sound is loud, 32 ms where it is less than 15 dB above its quietest tenth.
"""
from loudness import *


def pauses(x, rng, _):
    p = np.convolve(x ** 2, np.hanning(R // 20) / np.hanning(R // 20).sum(), "same")
    db = 10 * np.log10(p + 1e-12)
    loud = np.clip((db - np.quantile(db, 0.1) - 12) / 6, 0, 1)
    return moved(x, rng, 16, 0) * np.sqrt(loud) + moved(x, rng, 32, 0) * np.sqrt(1 - loud)


KINDS = {
    "16": lambda x, g, _: moved(x, g, 16, 0),
    "16 moved 10": lambda x, g, _: moved(x, g, 16, 10),
    "24": lambda x, g, _: moved(x, g, 24, 0),
    "pauses 32": pauses,
    "32": lambda x, g, _: moved(x, g, 32, 0),
}


def everything(x, g, kind):
    low = 1 - ramp(F, 190, 40)
    return np.fft.irfft(np.fft.rfft(2 ** 0.5 * cells(x, g, 64, 0)) * low + np.fft.rfft(KINDS[kind](x, g, 0)) * np.sqrt(1 - low ** 2), R * S)


def four_with(x, g, kind):
    a_, b_ = comb(1, 3), np.maximum(comb(4, 14), ramp(F, 700, 60))
    left = 1 - a_
    m = left * b_
    X = np.fft.rfft(x)
    return np.fft.irfft(np.fft.rfft(2 ** 0.5 * cells(x, g, 64, 0)) * np.sqrt(1 - left ** 2) + np.fft.rfft(KINDS[kind](x, g, 0)) * np.sqrt(left ** 2 - (left - m) ** 2) + X * (left - m), R * S)


if __name__ == "__main__" and sys.argv[1] == "listen":
    g = np.random.default_rng(3)
    x = 3 * (speech(S, R, 63) + 0.001 * g.standard_normal(R * S))
    y0 = untone(plain(x)[0], g)[0]
    for kind in KINDS:
        y = four_with(y0, g, kind)
        print(f"4, {kind}: ESTOI {estoi(x, y):.3f}, level {20 * np.log10(y.std() / x.std()):+.1f} dB")
        save(f"{sys.argv[2]}/4, {kind}.wav", y[None, : 20 * R] * 0.8, R, "i16")
elif __name__ == "__main__":
    for seed in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        g = np.random.default_rng(seed + 9000)
        logs_ = logs(seed + 700, S)
        C = cyc(logs_, S)
        clean = np.concatenate([speech(60, R, seed * 100 + i) for i in range(S // 60)]) + 0.001 * g.standard_normal(R * S)
        h = hum(S, R, 50, logs_[0], {k: 1.0 for k in range(1, 61)}, seed)
        x = untone(clean + h * 10 ** (float(sys.argv[3]) / 20) * clean.std() / h.std(), g)[0]
        for kind in sys.argv[4:] or KINDS:
            y = everything(x, g, kind)
            print(f"{seed} {kind:12} true log {aware.attack_cells(y, C, 50):.2f} | wrong log {aware.attack_cells(y, np.roll(C, 7, 0), 50):.2f} | ESTOI {estoi(clean[: 60 * R], y[: 60 * R]):.3f}", flush=True)
