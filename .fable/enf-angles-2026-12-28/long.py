"""Does length bring the hum back? The attacks of whole.py and aware.py, and a steady tone beside harmonic 20, on longer recordings.

    ENF_SECONDS=600 /usr/local/bin/python3 long.py FILES

Computer speech with hum on harmonics 1 to 60 of 50 Hz, 40 dB below it. The tone is 20 dB below it, over a quiet floor.
"""
import aware
from hostile import *

rows = {}
for seed in range(1, int(sys.argv[1]) + 1):
    g = np.random.default_rng(seed + 50)
    logs_ = logs(seed + 700, S)
    C = cyc(logs_, S)
    parts = [speech(60, R, seed * 100 + i) for i in range(S // 60)]
    clean = np.concatenate(parts) + 0.001 * g.standard_normal(R * S)
    h = hum(S, R, 50, logs_[0], {k: 1.0 for k in range(1, 61)}, seed)
    h *= 10 ** (-40 / 20) * clean.std() / h.std()
    tone = 0.1 * clean.std() * 2 ** 0.5 * np.sin(2 * np.pi * 1000 * np.arange(R * S) / R)
    quiet = 0.001 * g.standard_normal(R * S)
    for name, way in (("untouched", lambda x, g: x), ("four", chain(four)), ("five", chain(five))):
        y = way(clean + h, g)
        lead = max(v[0] for k, v in attack(y[None], R, 50, C, ks=range(1, 61), segs=(30, None)).items() if k != "bestk")
        rows.setdefault(f"hum, {name}", []).append(lead)
        rows.setdefault(f"loudness of the cells, {name}", []).append(aware.attack_cells(y, C, 50))
        for what, x in (("with", quiet + h + tone), ("without", quiet + tone)):
            rows.setdefault(f"tone {what} hum, {name}", []).append(slow_beat(np.abs(near(way(x, g), 1000, 60)) ** 2, C, TONE_K))
        print(seed, name, *(f"{k}: {v[-1]:.2f}" for k, v in rows.items() if k.endswith(name)), flush=True)
print(f"{S} s, {sys.argv[1]} files")
for name, v in rows.items():
    print(f"{name:36} leaks {sum(x > 1.3 for x in v)} of {len(v)} | median {np.median(v):.2f}, most {max(v):.2f}")
