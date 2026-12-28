"""`scrub --always` with and without its narrow bands above the tenth harmonic: how often it refuses, and what it costs the sound.
o_always.py WORK gaps SEEDS NAME ...   60 s of noise and hum whose level drops by 40 or 60 dB for 18 s and for 4 s
o_always.py WORK real FILES NAME ...   the material of n_sound.py, with its hum added; costs are against the first NAME
WORK holds a binary NAME/enf for each version compared, and a folder `audio`. Log: o.log."""
import os, subprocess, sys
import numpy as np
WORK, KIND, COUNT, NAMES = os.path.abspath(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4:]
import n_sound as n

def always(name, x):
    p, q = WORK + "/audio/o.wav", WORK + "/audio/o.out.wav"
    if os.path.exists(q): os.remove(q)
    n.save(p, x, n.R, "f32")
    return subprocess.run([f"{WORK}/{name}/enf", "scrub", "--always", p, q], capture_output=True).returncode, n.load(q)[0][0]

def hum(seconds, seed):
    t = np.arange(seconds * n.R) / n.R; cycles = 60 * t + n.Log(seed, .02, seconds + 5).cycles(t)
    return sum(np.sin(2 * np.pi * k * cycles) for k in (1, 2, 3))

if __name__ == "__main__" and KIND == "gaps":
    for drop in (-40, -60):
        for name in NAMES:
            refused = 0
            for seed in range(100, 100 + COUNT):
                x = .01 * np.random.default_rng(seed).standard_normal(60 * n.R) + .02 * hum(60, seed + 1)
                for a, b in ((0, 18), (33, 37)): x[a * n.R:b * n.R] *= 10 ** (drop / 20)
                refused += always(name, x)[0] != 0
            print(f"gaps {drop} dB {name:8} refused {refused}/{COUNT}", flush=True)
if __name__ == "__main__" and KIND == "real":
    rows = {name: [] for name in NAMES}
    for label, x in n.material(COUNT):
        x = x / np.abs(x).max() * .5; y = x + .1 * x.std() * np.sqrt(2 / 3) * hum(len(x) // n.R, len(label)); first = None
        for name in NAMES:
            code, out = always(name, y); each = n.change(x, out)[1]; first = each if first is None else first
            rows[name].append((code == 0, (each - first).max(), each.max()))
    for name, v in rows.items():
        v = np.array(v, float); print(f"real {name:8} exit 0 on {int(v[:, 0].sum())}/{len(v)} | worst band against {NAMES[0]}: median {np.median(v[:, 1]):.2f}, most {v[:, 1].max():.2f} dB | most in any band, median {np.median(v[:, 2]):.2f} dB")
