"""How often does the hum trace survive a scrub that exits 0? (ADR-0013 grill), written for the tool at 71c516d. Needs numpy.
Run: python3 .fable/grill-2026-12-23/enf_seeds.py code/target/release/subrosa-enf EMPTY_DIR [SEEDS]
About 35 s per seed on four cores; the ADR's figures used 12."""
import concurrent.futures as cf, re, subprocess, sys
from pathlib import Path
import numpy as np
src = Path(__file__).with_name("enf_attacks.py").read_text()
exec(src.split("D=40")[0])                                                    # generators
exec("def trace" + src.split("def trace")[1].split("J=[]")[0])                # independent tracker
N = int(sys.argv[3]) if len(sys.argv) > 3 else 2
CASES = {"control": ([1, 2, 3], 60, 1), "antiphase": ([1, 2, 3], 60, 2), "phoneband": ([6, 8, 10], 60, 1), "offgrid": ([1, 2, 3], 50.6, 1)}
jobs = []
for name, (ks, f0, c) in CASES.items():
    for seed in range(N):
        rng = np.random.default_rng(1000 + seed)
        h, f = mk(40, f0, ks)
        save(f"{name}{seed}", [h + nz(40)] + ([-h + nz(40)] if c == 2 else []))
        for grid in ([], ["--grid", "60"]):
            jobs.append((name, seed, grid, f, ks[0], f0, c))
def go(j):
    name, seed, grid, f, k, f0, c = j
    out = f"{W}/{name}{seed}{''.join(grid)}.out.wav"
    s = subprocess.run([B, "scrub", f"{W}/{name}{seed}.wav", out, *grid], capture_output=True, text=True)
    picked = re.search(r"before: grid (\d+)", s.stdout).group(1)
    return name, bool(grid), s.returncode, picked, corr(rd(Path(out).name, c)[:, 0], f, k, f0)
with cf.ThreadPoolExecutor(4) as ex:
    res = list(ex.map(go, jobs))
print(f"{'case':10} {'--grid 60':9} {'exit 0':>7} {'exit 0 AND trace intact (r>0.9)':>32} {'picked 50 Hz':>13}")
for name in CASES:
    for g in (False, True):
        r = [x for x in res if x[0] == name and x[1] == g]
        print(f"{name:10} {str(g):9} {sum(x[2] == 0 for x in r):>4}/{len(r)} {sum(x[2] == 0 and x[4] > .9 for x in r):>29}/{len(r)} {sum(x[3] == '50' for x in r):>10}/{len(r)}")
