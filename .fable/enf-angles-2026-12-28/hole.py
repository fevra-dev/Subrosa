"""Hum on the 13th harmonic of 50 Hz alone, 650 Hz: past the bands of harmonics 1 to 12, short of the 700 Hz where everything is redrawn.

    /usr/local/bin/python3 hole.py FILES
"""
from whole import *


def upto(last):
    return lambda x, g: replaced(x, g, (comb(1, 3), np.maximum(comb(4, last), ramp(F, 700, 60))))


rows = {name: [] for name in ("untouched", "bands to 12", "bands to 14", "five")}
for seed in range(1, int(sys.argv[1]) + 1):
    g = np.random.default_rng(seed + 20)
    logs_ = logs(seed + 500, S)
    C = cyc(logs_, S)
    clean = speech(S, R, seed + 40) + 0.001 * g.standard_normal(R * S)
    h = hum(S, R, 50, logs_[0], {13: 1.0}, seed)
    x = clean + h * 10 ** (-40 / 20) * clean.std() / h.std()
    for name, way in zip(rows, (lambda x, g: x, upto(12), upto(14), five)):
        lead = attack(way(x, g)[None], R, 50, C, ks=[13])
        rows[name].append(max(v[0] for k, v in lead.items() if k != "bestk"))
for name, v in rows.items():
    print(f"{name:12} leaks {sum(x > 1.3 for x in v)} of {len(v)} | median {np.median(v):.2f}, most {max(v):.2f}")
