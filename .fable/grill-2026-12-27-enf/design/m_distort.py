"""Y5: where hum that was distorted before the scrub still carries the grid's drift, in files `scrub` passes.
m_distort.py WORK HUM SEEDS OPTIONS [KIND ...]   SEEDS as 1-10, OPTIONS for `scrub` or "". WORK holds the release binary as `enf`
and a folder `audio`. Log: m.log. At every multiple of 60 Hz up to the 200th, also where it folds back at half the sample rate, the
true log is matched over the whole file against 100 wrong ones. A place leaks when the true one leads the best wrong one by 1.3.
Listed by group: 1-20 (what `scrub` examines), above 20 in place, and folded. `HUM` 0 and "unchanged" are the controls."""
import sys, os
import numpy as np
import enflib
from enflib import save, load, Log
W = os.path.abspath(sys.argv[1]); enflib.BIN = W + "/enf"
R, S, F0, NW, MAX = 8000, 120, 60, 100, 200
n = R * S; t = np.arange(n) / R

def quantise(x, bits): q = 2.0 ** (bits - 1); return np.clip(np.round(x * q), -q, q - 1) / q
def clip(x): c = 1.5 * np.sqrt(np.mean(x * x)); return np.clip(x, -c, c)
LOW = {k: 1.0 for k in (1, 2, 3)}
def buzz(level, last=60): return {**LOW, **{k: level for k in range(34, last + 1)}}
KINDS = {  # harmonics, gain on the file before the change, change, keep every n-th sample
    "unchanged":        (LOW, 1, lambda x: x, 1),
    "clipped":          (LOW, 1, clip, 1),
    "8 bits":           (LOW, 1, lambda x: quantise(x, 8), 1),
    "4 bits":           (LOW, 1, lambda x: quantise(x, 4), 1),
    "4 bits, louder":   (LOW, 6, lambda x: quantise(x, 4), 1),
    "halved":           (LOW, 1, lambda x: x, 2),
    "buzz":             (buzz(.25), 1, lambda x: x, 1),
    "buzz halved":      (buzz(.25), 1, lambda x: x, 2),
    "faint buzz halved": (buzz(.025), 1, lambda x: x, 2),
    "folded over 1200": (buzz(.25, 46), 1, lambda x: x, 2),
}

def places(rate):
    for m in range(1, MAX + 1):
        f = F0 * m % rate; sign = 1
        if f > rate / 2: f, sign = rate - f, -1
        if 20 < f < rate / 2 - 20: yield m, f, sign, "folded" if F0 * m > rate / 2 else "1-20" if m <= 20 else ">20"

def attack(x, rate, logs):
    """The places that leak, by group, with the true log's lead."""
    X = np.fft.rfft(x); secs = len(x) / rate; br = 32; nb = int(secs * br); tb = np.arange(nb) / br
    cyc = np.array([l.cycles(tb) for l in logs]); leaks = {"1-20": {}, ">20": {}, "folded": {}}
    for m, f, sign, group in places(rate):
        half = min(1 + .1 * m, 9.); c = int(round(f * secs)); w = int(half * secs)
        Z = np.zeros(nb, complex); d = np.arange(-w, w + 1); Z[d % nb] = X[c + d]
        s = np.abs((np.fft.ifft(Z)[None] * np.exp(-2j * np.pi * sign * m * cyc)).sum(1))
        if s[0] > 1.3 * s[1:].max(): leaks[group][m] = round(float(s[0] / s[1:].max()), 1)
    return leaks

if __name__ == "__main__":
    level = float(sys.argv[2]); first, last = map(int, sys.argv[3].split("-")); options = sys.argv[4].split()
    for name in sys.argv[5:] or KINDS:
        ks, gain, change, keep = KINDS[name]
        for seed in range(first, last + 1):
            logs = [Log(seed, .02, S + 5)] + [Log(10_000 + 1000 * seed + i, .02, S + 5) for i in range(NW)]
            cyc = F0 * t + logs[0].cycles(t); rng = np.random.default_rng(seed)
            h = sum(a * np.sin(2 * np.pi * k * cyc + rng.uniform(0, 6)) for k, a in ks.items())
            x = change(gain * (level * h + .01 * rng.standard_normal(n)))[::keep]; rate = R // keep
            p, q = W + "/audio/m.wav", W + "/audio/m.out.wav"
            if os.path.exists(q): os.remove(q)
            save(p, x, rate, "f32"); code, text = enflib.run("scrub", p, q, *options)
            leaks = attack(load(q)[0][0], rate, logs)
            print(f"{name:17} {' '.join(options):9} hum {level} seed {seed:2} exit {code} | " + "  ".join(f"{g}: {v or '-'}" for g, v in leaks.items()), flush=True)
