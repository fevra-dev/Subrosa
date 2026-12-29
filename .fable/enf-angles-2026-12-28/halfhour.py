"""The loudness attack of aware.py on recordings too long for it to hold in memory. Cells of 16 ms everywhere are the control that should leak.

    ENF_SECONDS=1800 /usr/local/bin/python3 halfhour.py FIRST LAST       tones out first, then "five"; `scrub` is left out
    ENF_SECONDS=120 /usr/local/bin/python3 halfhour.py same              must print the same numbers as aware.py
"""
import aware
from whole import *


def beats(v, t, C, f0):
    side = int(round(0.2 / (t[1] - t[0]))) * 2 + 1
    mean, box = v.mean(0), np.ones(side) / side
    for i in range(v.shape[1]):
        around = np.convolve(v[:, i], box, "same")
        v[:, i] = (v[:, i] - around) / (around + 1e-3 * mean[i] + 1e-30)
    sums = np.zeros((4, len(C), v.shape[1]), complex)
    grid = np.arange(C.shape[1]) / 64
    for a in range(0, len(t), 20000):
        part = t[a:a + 20000]
        turn = np.exp(-2j * np.pi * (f0 * part + np.array([np.interp(part, grid, c) for c in C])))
        power = np.ones_like(turn)
        for m in range(4):
            power = power * turn
            sums[m] += power @ v[a:a + 20000]
    best, total = 0, 0
    for s in np.abs(sums) ** 2:
        s = s / (s[1:].mean(0) + 1e-30)
        for part in (s.sum(1), s[:, s.shape[1] // 3:].sum(1)):
            best = max(best, stat(part)[0])
        total = total + s.sum(1)
    return max(best, stat(total)[0])


def attack_long(y, C, f0, finest=8):
    best = 0
    for ms in (16, 24, 32):
        n = R * ms // 1000
        for hop in (n // 2, n // finest):
            Z = np.lib.stride_tricks.sliding_window_view(np.pad(y, n), n)[::hop]
            w = np.sin(np.pi * (np.arange(n) + 0.5) / n)
            P = np.concatenate([(np.abs(np.fft.rfft(Z[i:i + 50000] * w, axis=1)) ** 2)[:, 1:] for i in range(0, len(Z), 50000)])
            best = max(best, beats(P, (np.arange(len(P)) * hop - n / 2) / R, C, f0))
    Y = np.fft.rfft(y)
    fine = np.array([(np.fft.irfft(Y * m, R * S) ** 2)[: R * S // 8 * 8].reshape(-1, 8).mean(1) for m in bands(np.linspace(100, 3900, 11))]).T
    return max(best, beats(fine, (np.arange(len(fine)) * 8 + 3.5) / R, C, f0))


def material(seed):
    g = np.random.default_rng(seed + 5000)
    logs_ = logs(seed + 700, S)
    clean = np.concatenate([speech(60, R, seed * 100 + i) for i in range(S // 60)]) + 0.001 * g.standard_normal(R * S)
    h = hum(S, R, 50, logs_[0], {k: 1.0 for k in range(1, 61)}, seed)
    return untone(clean + h * 10 ** (-40 / 20) * clean.std() / h.std(), g)[0], cyc(logs_, S), g


if __name__ == "__main__" and sys.argv[1] == "same":
    x, C, g = material(1)
    print("in pieces", attack_long(x, C, 50), "aware.py", aware.attack_cells(x, C, 50))
elif __name__ == "__main__":
    low = 1 - ramp(F, 190, 40)
    for seed in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        x, C, g = material(seed)
        for name, ms in (("cells of 16 ms", 16), ("32 ms in pauses", "pauses")):
            y = replaced(x, g, (low, np.ones(len(F))), (64, ms))
            true, *wrong = (attack_long(y, np.roll(C, k, 0), 50, 4) for k in (0, 7, 60))
            print(f"{S} s, file {seed}, {name:16} true log {true:.2f} | wrong logs {wrong[0]:.2f} {wrong[1]:.2f}", flush=True)
