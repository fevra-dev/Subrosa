"""Real recordings, mostly music: is hum on harmonics 1 to 60 hidden, and does `check` call the results clean?

    /usr/local/bin/python3 real.py FILES [WAY ...]

Copy real_sweep.py beside this too. The files are the operator's, read only, up to 60 s from the middle, brought to 8 kHz, every channel redrawn
with its own angles. Hum of 50 or 60 Hz, 35 dB below the recording, equal in all channels. The attacker tries each channel, sum and
difference; a wrong log in place of the true one shows what chance gives. Prints numbers only, never a name. `check`: 0 clean, 1 hum found, 4 could not tell, on the file with hum and without.
"""
from fractions import Fraction

from scipy.signal import resample_poly

from whole import *

FILES, CHOSEN = int(sys.argv[1]), sys.argv[2:]
sys.argv = ["real_sweep.py", AUD, sys.argv[1], "0"]
import real_sweep  # noqa: E402


def always(x, g):
    return scrub(x, R, "--always", tag="real")[2]


def each(way):
    return lambda x, g: np.array([way(c, g) for c in x])


def check(x):
    save(AUD + "/q.wav", x, R, "f32")
    return run("check", AUD + "/q.wav")[0]


WAYS = {"untouched": lambda x, g: x, "--always": always, "four": each(four), "five": each(five), "four, all steps": chain(four), "five, all steps": chain(five)}
WAYS = {name: WAYS[name] for name in ["untouched", *CHOSEN]} if CHOSEN else WAYS
if __name__ == "__main__":
    rows = {name: [] for name in WAYS}
    for n, _, x, rate in real_sweep.material():
        if x.shape[1] < 60 * rate or x.shape[0] > 2:
            continue
        share = Fraction(R, rate)
        x = np.array([resample_poly(c, share.numerator, share.denominator)[: R * S] for c in x])
        g = np.random.default_rng(n)
        logs_ = logs(n + 900, S)
        C, f0 = cyc(logs_, S), (50, 60)[n % 2]
        h = hum(S, R, f0, logs_[0], {k: 1.0 for k in range(1, 61)}, n)
        h *= 10 ** (-35 / 20) * np.sqrt((x ** 2).mean()) / h.std()
        for name, way in WAYS.items():
            y = way(x + h, g)
            lead, chance = (max(v[0] for k, v in attack(y, R, f0, c, ks=range(1, 61), segs=(30, None)).items() if k != "bestk") for c in (C, np.roll(C, 7, 0)))
            rows[name].append((lead, check(y), check(way(x, g)), chance))
        print(f"file {n:2}, {len(x)} channels: " + ", ".join(f"{k} {v[-1][0]:.2f} {v[-1][1]}{v[-1][2]}" for k, v in rows.items()), flush=True)
    for name, v in rows.items():
        could = [r for r, before in zip(v, rows["untouched"]) if before[0] > 1.3]
        print(f"{name:15} datable {sum(r[0] > 1.3 for r in could)} of {len(could)} | median {np.median([r[0] for r in v]):.2f}, most {max(r[0] for r in v):.2f} | a wrong log: {sum(r[3] > 1.3 for r in v)} above 1.3, most {max(r[3] for r in v):.2f} | check with hum {''.join(str(r[1]) for r in v)}, without {''.join(str(r[2]) for r in v)}")
