"""Four ways round random phase, on one minute of computer speech with hum on harmonics 1 to 60 of 50 Hz.

    /usr/local/bin/python3 hostile.py FILES

1. Average ten scrubs of one recording, published or leaked: the sound that stays the same in all of them comes back.
2. A steady tone near a harmonic: tone and hum beat slowly, and random phase keeps loudness.
3. Stereo turned by the same random angle in both channels keeps the angle between them: a tone in one and hum in the other.
4. `check` on the results: does it call them clean, or cry wolf? How much rumble (45 to 65 Hz) is added?
Each has a control that must succeed or stay quiet. A lead above 1.3 is a leak.
"""
import whole as w
from whole import *

FOUR, FIVE = chain(four), chain(five)
TONE_K = 20


def near(x, hz, width):
    """What lies within `width` of `hz`, moved to 0 Hz."""
    X = np.fft.fft(x)
    f = np.fft.fftfreq(len(x), 1 / R)
    return np.fft.ifft(X * (np.abs(f - hz) < width) * 1.0) * np.exp(-2j * np.pi * hz * np.arange(len(x)) / R)


def slow_beat(v, C, k):
    """The lead from a slow signal `v` that beats with harmonic `k` of the hum."""
    v = v[: R * S].reshape(-1, R // 64).mean(1)
    v = v - v.mean()
    turn = np.exp(-2j * np.pi * k * C[:, : len(v)])
    return max(stat(np.abs((turn * u).sum(1)) ** 2)[0] for u in (v, np.conj(v)))


def together(xs, rng, ms=16):
    """Every cell of all channels turned by one random angle."""
    n = R * ms // 1000
    win, hop = np.sin(np.pi * (np.arange(n) + 0.5) / n), n // 2
    ys, outs = [np.pad(x, n) for x in xs], [np.zeros(R * S + 2 * n) for _ in xs]
    for i in range(0, len(ys[0]) - n + 1, hop):
        turn = np.exp(2j * np.pi * rng.random(n // 2 + 1))
        for y, out in zip(ys, outs):
            out[i:i + n] += np.fft.irfft(np.fft.rfft(y[i:i + n] * win) * turn, n) * win
    return [2 ** 0.5 * out[n:-n] for out in outs]


def across(a, b, C, k):
    """The angle between two channels, cell by cell, at harmonic `k`."""
    n, hop = 128, 64
    win = np.sin(np.pi * (np.arange(n) + 0.5) / n)
    A, B = (np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(v, n), n)[::hop] * win, axis=1) for v in (a, b))
    bin_ = round(50 * k * n / R)
    v = (A * np.conj(B))[:, bin_ - 1: bin_ + 2].sum(1)
    t = np.arange(R * S // 125) / 64
    return slow_beat(np.repeat(np.interp(t, (np.arange(len(v)) * hop - n / 2) / R, v.real) + 1j * np.interp(t, (np.arange(len(v)) * hop - n / 2) / R, v.imag), 125), C, k)


if __name__ == "__main__":
    rows = {}
    note = lambda name, v: rows.setdefault(name, []).append(v)
    lead = lambda y, C: max(v[0] for k, v in attack(y[None], R, 50, C, ks=range(1, 61)).items() if k != "bestk")
    for seed in range(1, int(sys.argv[1]) + 1):
        g = np.random.default_rng(seed + 50)
        logs_ = logs(seed + 700, S)
        C = cyc(logs_, S)
        clean = speech(S, R, seed + 90) + 0.001 * g.standard_normal(R * S)
        h = hum(S, R, 50, logs_[0], {k: 1.0 for k in range(1, 61)}, seed)
        h *= 10 ** (-40 / 20) * clean.std() / h.std()
        tone = 10 ** (-20 / 20) * clean.std() * 2 ** 0.5 * np.sin(2 * np.pi * 50 * TONE_K * np.arange(R * S) / R)
        for name, way in (("four", FOUR), ("five", FIVE)):
            note(f"1 average of 10, {name}", lead(sum(way(clean + h, g) for _ in range(10)) / 10, C))
            for what, x in (("quiet floor", 0.001 * g.standard_normal(R * S)), ("speech", clean)):
                beat_of = lambda y: slow_beat(np.abs(near(y, 50 * TONE_K, 60)) ** 2, C, TONE_K)
                note(f"2 tone and hum in {what}, {name}", beat_of(way(x + h + tone, g)))
                note(f"2 the same without hum (control), {name}", beat_of(way(x + tone, g)))
        note("2 tone and hum in quiet floor, untouched", slow_beat(np.abs(near(0.001 * g.standard_normal(R * S) + h + tone, 50 * TONE_K, 60)) ** 2, C, TONE_K))
        note("2 tone and hum in quiet floor, --always", slow_beat(np.abs(near(tool(0.001 * g.standard_normal(R * S) + h + tone)[0], 50 * TONE_K, 60)) ** 2, C, TONE_K))
        a, b = 0.001 * g.standard_normal(R * S) + h, 0.001 * g.standard_normal(R * S) + tone
        note("3 hum left, tone right, same angle", across(*together([a, b], g), C, TONE_K))
        note("3 hum left, tone right, own angles", across(FIVE(a, g), FIVE(b, g), C, TONE_K))
        for name, x in (("speech with hum", clean + h), ("speech without hum", clean)):
            for label, way in (("untouched", lambda x, g: x), ("four", FOUR), ("five", FIVE)):
                y = way(x, g)
                low = [np.sum(np.abs(np.fft.rfft(v)[(F > 45) & (F < 65)]) ** 2) for v in (y, x)]
                note(f"5 rumble in dB, {name}, {label}", 10 * np.log10(low[0] / low[1]))
                save(AUD + "/c.wav", y[None], R, "f32")
                note(f"4 check, {name}, {label}", run("check", AUD + "/c.wav")[0])
    for name, v in rows.items():
        if name[0] == "4":
            print(f"{name:52} exit codes {''.join(map(str, v))}")
        elif name[0] == "5":
            print(f"{name:52} median {np.median(v):+.1f}, most {max(v):+.1f}")
        else:
            print(f"{name:52} leaks {sum(x > 1.3 for x in v)} of {len(v)} | median {np.median(v):.2f}, most {max(v):.2f}")
