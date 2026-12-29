"""How much of real recordings does untone() take out? Numbers only. /usr/local/bin/python3 taken.py FILES (as real.py)"""
from real import *

lost = []
for n, _, x, rate in real_sweep.material():
    if x.shape[1] < 60 * rate or x.shape[0] > 2:
        continue
    share = Fraction(R, rate)
    x = np.array([resample_poly(c, share.numerator, share.denominator)[: R * S] for c in x])
    y = np.array([untone(c, np.random.default_rng(n))[0] for c in x])
    lost.append(100 * ((x - y) ** 2).sum() / (x ** 2).sum())
print(f"{len(lost)} files, share of the energy replaced, percent, sorted: " + " ".join(f"{v:.1f}" for v in sorted(lost)))
