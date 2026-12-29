"""An attacker who knows the method: the phase of every cell is random, but its loudness is kept. Does that still beat with the hum?

    /usr/local/bin/python3 aware.py FILES pulses|spread LEVEL_DB...

Each cell of 16 ms holds one or two harmonics, and those of neighbouring cells overlap, so loudness beats at 1, 2, 3 or 4 times the supply,
or where that folds at the cell rate. The true log is tried against 200 wrong ones on every pitch by itself, then added up, on the
cells as they were cut (the attacker is given their positions), and on the loudness of ten broad bands sampled finely.
`pulses`: all harmonics peak together, as from a dimmer, the worst case. The first row has to leak, or the attack proves nothing.
"""
import whole as w
from whole import *

IDEAS = {
    "nothing done": lambda x, g: x,
    "four, all steps": chain(four),
    "five, all steps": chain(five),
    "bands 1-20 + all above 1230, 16 ms": w.IDEAS["bands 1-20 + all above 1230, 16 ms"],
    "bands 1-12 + all above 700, 16 ms": w.IDEAS["bands 1-12 + all above 700, 16 ms"],
    "everything, 16 ms": w.IDEAS["everything, 16 ms"],
    "everything, 32 ms": w.IDEAS["everything, 32 ms"],
    "all above 1230, vocoder 16 bands": lambda x, g: vocode(x, g, 16, 16),
}


def beats(v, t, C, f0):
    """The lead from columns of loudness `v`, one row for each time in `t`."""
    phase = np.array([np.interp(t, np.arange(C.shape[1]) / 64, c) for c in C])
    side = int(round(0.2 / (t[1] - t[0]))) * 2 + 1
    around = np.array([np.convolve(c, np.ones(side) / side, "same") for c in v.T]).T
    v = (v - around) / (around + 1e-3 * v.mean(0) + 1e-30)
    best, total = 0, 0
    for m in (1, 2, 3, 4):
        s = (np.abs(np.exp(-2j * np.pi * m * (f0 * t + phase)) @ v) ** 2)
        s = s / (s[1:].mean(0) + 1e-30)
        for part in (s.sum(1), s[:, s.shape[1] // 3:].sum(1)):
            best = max(best, stat(part)[0])
        total = total + s.sum(1)
    return max(best, stat(total)[0])


def attack_cells(y, C, f0):
    best = 0
    for ms in (16, 24, 32):
        n = R * ms // 1000
        for hop in (n // 2, n // 8):
            Z = np.lib.stride_tricks.sliding_window_view(np.pad(y, n), n)[::hop] * np.sin(np.pi * (np.arange(n) + 0.5) / n)
            P = np.abs(np.fft.rfft(Z, axis=1)) ** 2
            best = max(best, beats(P[:, 1:], (np.arange(len(P)) * hop - n / 2) / R, C, f0))
    Y = np.fft.rfft(y)
    wide = [np.fft.irfft(Y * m, R * S) ** 2 for m in bands(np.linspace(100, 3900, 11))]
    fine = np.array([v[: len(v) // 8 * 8].reshape(-1, 8).mean(1) for v in wide]).T
    return max(best, beats(fine, (np.arange(len(fine)) * 8 + 3.5) / R, C, f0))


if __name__ == "__main__":
    files = int(sys.argv[1])
    for level in map(float, sys.argv[3:]):
        rows = {name: [] for name in IDEAS}
        for seed in range(1, files + 1):
            g = np.random.default_rng(seed)
            logs_ = logs(seed + 300, S)
            C = cyc(logs_, S)
            clean = speech(S, R, seed + 60) + 0.001 * g.standard_normal(R * S)
            c = 60 * np.arange(R * S) / R + logs_[0].cycles(np.arange(R * S) / R)
            turn = np.zeros(61) if sys.argv[2] == "pulses" else g.uniform(0, 7, 61)
            h = sum(np.cos(2 * np.pi * k * c + turn[k]) for k in range(1, 61))
            x = clean + h * 10 ** (level / 20) * clean.std() / h.std()
            for name, idea in IDEAS.items():
                rows[name].append(attack_cells(idea(x, g), C, 60))
        print(f"{sys.argv[2]}, {level:.0f} dB, {files} files")
        for name, r in rows.items():
            print(f"  {name:36} leaks {sum(v > 1.3 for v in r)} of {files} | lead median {np.median(r):.2f}, most {max(r):.2f}", flush=True)
