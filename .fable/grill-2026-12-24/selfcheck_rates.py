"""How often tools/selfcheck.py reads guessing as knowledge, and recognises knowledge, by how many details are listed and
how many spellings of the name are asked about (ADR-0014, V4). No network. Replaces grill-2026-12-23/selfcheck_rates.py,
which covered one detail and one spelling.
Run: python3 .fable/grill-2026-12-24/selfcheck_rates.py [runs per figure, default 1000]"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import selfcheck as sc  # noqa: E402

R, N, SAMPLES = random.Random(5), int(sys.argv[1]) if len(sys.argv) > 1 else 1000, 3
SHAPES = [(controls, details, names) for controls in (3, 10) for details, names in ((1, 1), (4, 1), (8, 1), (1, 3), (4, 3))]


def trial(kind, p, controls, details, names):
    """One run. Each detail is guessed on its own; in "knows you" only the first is known, and nothing is guessed."""
    answers = []
    for who, count in (("subject", names), ("control", controls)):
        for i in range(count):
            settled = [R.random() < p for _ in range(details)]  # what the model has settled on for this name

            def said(d):
                if kind == "each answer guessed":
                    return R.random() < p
                if kind == "same guess for a name":
                    return settled[d] and R.random() < 0.5
                return who == "subject" and d == 0 and R.random() < p
            answers += [{"kind": who, "name": f"{who}{i}", "probe": q, "ok": True, "claim": True,
                         "hit": [str(d) for d in range(details) if said(d)]} for q in sc.PROBES for _ in range(SAMPLES)]
    return sc.reading(answers, details)["verdict"].startswith("associates")


print(f"% of {N} runs read as 'associates'; c = fictional names, d = details listed, n = spellings of the name")
print(f"{'':32}" + "".join(f"{f'c{c} d{d} n{n}':>11}" for c, d, n in SHAPES))
for kind, ps in (("each answer guessed", (.02, .1, .3, .6)), ("same guess for a name", (.05, .1, .25, .3)), ("knows you", (.2, .33, .5, .9))):
    for p in ps:
        print(f"{kind:24}p={p:<6}" + "".join(f"{100 * sum(trial(kind, p, *s) for _ in range(N)) / N:11.1f}" for s in SHAPES), flush=True)
