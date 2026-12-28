"""Where does "four" let real recordings through? The files of real.py that scored highest, each redrawn REPEATS times.

    /usr/local/bin/python3 where.py REPEATS NUMBER...

For each: the lead on the harmonics below 700 Hz and above it, the best single harmonic of each run, and the same for a wrong log.
"""
import sys

repeats, wanted = int(sys.argv[1]), [int(n) for n in sys.argv[2:]]
sys.argv = ["real.py", "0"]
from real import *  # noqa: E402

real_sweep.FILES = max(wanted)
for n, _, x, rate in real_sweep.material():
    if n not in wanted:
        continue
    share = Fraction(R, rate)
    x = np.array([resample_poly(c, share.numerator, share.denominator)[: R * S] for c in x])
    logs_, f0 = logs(n + 900, S), (50, 60)[n % 2]
    C = cyc(logs_, S)
    h = hum(S, R, f0, logs_[0], {k: 1.0 for k in range(1, 61)}, n)
    h *= 10 ** (-35 / 20) * np.sqrt((x ** 2).mean()) / h.std()
    for name in ("four", "five"):
        for truth, logs__ in (("true log", C), ("wrong log", np.roll(C, 7, 0))):
            g = np.random.default_rng(n)
            low, high, best = [], [], []
            for _ in range(repeats):
                y = WAYS[name](x + h, g)
                a = attack(y, R, f0, logs__, ks=range(1, 700 // f0 + 1), segs=(30, None))
                b = attack(y, R, f0, logs__, ks=range(700 // f0 + 1, 61), segs=(30, None))
                top = lambda o: max((v[0], k) for k, v in o.items() if k not in ("bestk", "best"))
                low.append(top(a)[0]), high.append(top(b)[0]), best.append(max(top(a), top(b))[1])
            print(f"file {n:2} {f0} Hz {name}, {truth:9}: below 700 Hz {np.mean(low):.2f} (most {max(low):.2f}), above {np.mean(high):.2f} (most {max(high):.2f}) | {' '.join(best)}", flush=True)
