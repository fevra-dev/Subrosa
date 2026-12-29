"""Is what is left in long recordings chance? The true log against wrong logs in its place, on the same results.

    ENF_SECONDS=600 /usr/local/bin/python3 longer.py four|five FIRST LAST

As long.py without the tone. For each file, all steps, then both attacks with the true log and with three wrong ones.
"""
import aware
from hostile import *

way = {"four": chain(four), "five": chain(five)}[sys.argv[1]]
true, wrong = [[], []], [[], []]
for seed in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
    g = np.random.default_rng(seed + 5000)
    logs_ = logs(seed + 700, S)
    C = cyc(logs_, S)
    clean = np.concatenate([speech(60, R, seed * 100 + i) for i in range(S // 60)]) + 0.001 * g.standard_normal(R * S)
    h = hum(S, R, 50, logs_[0], {k: 1.0 for k in range(1, 61)}, seed)
    y = way(clean + h * 10 ** (-40 / 20) * clean.std() / h.std(), g)
    for shift in (0, 7, 60, 130):
        c = np.roll(C, shift, 0)
        found = max(v[0] for k, v in attack(y[None], R, 50, c, ks=range(1, 61), segs=(30, None)).items() if k != "bestk"), aware.attack_cells(y, c, 50)
        for i in (0, 1):
            (wrong if shift else true)[i].append(found[i])
    print(seed, "true", *(f"{v[-1]:.2f}" for v in true), "| wrong", *(f"{v:.2f}" for k in wrong for v in k[-3:]), flush=True)
for i, name in enumerate(("hum", "loudness of the cells")):
    print(f"{S} s, {sys.argv[1]}, {name:22} true log: median {np.median(true[i]):.2f}, most {max(true[i]):.2f} | wrong logs: median {np.median(wrong[i]):.2f}, most {max(wrong[i]):.2f}, {sum(v > 1.3 for v in wrong[i])} of {len(wrong[i])} above 1.3")
