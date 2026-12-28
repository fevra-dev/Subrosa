"""What `scrub` and `scrub --always` leave of a voice, as an intelligibility score (ESTOI; 1 is untouched), beside steady noise.

    /usr/local/bin/python3 speech_cost.py FILES ENF [OLDER_ENF]

Copy beside lib.py, with a folder `audio`. One minute of computer speech at 8 kHz, no hum, noise floor 34 dB below the voice.
"""
import lib
from lib import *
from scipy.signal import resample_poly

R, S = 8000, 60


def estoi(clean, y):
    """Jensen and Taal 2016: how alike the loudness patterns of 15 third-octave bands are, 384 ms at a time."""
    a, b = (resample_poly(v, 5, 4) for v in (clean, y))
    n, hop = 256, 128
    w = np.hanning(n + 2)[1:-1]
    cut = lambda v: np.array([v[i:i + n] * w for i in range(0, len(v) - n, hop)])
    A, B = cut(a), cut(b)
    loud = 20 * np.log10(np.linalg.norm(A, axis=1) + 1e-12)
    keep = loud > loud.max() - 40
    A, B = (np.abs(np.fft.rfft(v[keep], 512)) ** 2 for v in (A, B))
    f = np.arange(257) * 10000 / 512
    third = [(f >= c * 2 ** (-1 / 6)) & (f < c * 2 ** (1 / 6)) for c in 150 * 2 ** (np.arange(15) / 3)]
    A, B = (np.sqrt(np.array([v[:, t].sum(1) for t in third])) for v in (A, B))
    score = []
    for i in range(0, A.shape[1] - 30):
        p, q = A[:, i:i + 30], B[:, i:i + 30]
        for axis in (1, 0):
            p, q = (v - v.mean(axis, keepdims=True) for v in (p, q))
            p, q = (v / (np.linalg.norm(v, axis=axis, keepdims=True) + 1e-12) for v in (p, q))
        score.append((p * q).sum() / 30)
    return float(np.mean(score))


def tool(path, *options):
    def one(x, g):
        lib.BIN = path
        return scrub(x[None], R, *options, tag="cost")[2][0]
    return one


if __name__ == "__main__":
    ways = {"untouched": lambda x, g: x, "scrub": tool(sys.argv[2]), "scrub --always": tool(sys.argv[2], "--always")}
    if len(sys.argv) > 3:
        ways["scrub --always, older"] = tool(sys.argv[3], "--always")
    for db in (20, 15, 10, 5):
        ways[f"steady noise {db} dB below"] = lambda x, g, db=db: x + g.standard_normal(R * S) * x.std() * 10 ** (-db / 20)
    scores = {name: [] for name in ways}
    for seed in range(1, int(sys.argv[1]) + 1):
        g = np.random.default_rng(seed)
        x = speech(S, R, seed + 60) + 0.001 * g.standard_normal(R * S)
        for name, way in ways.items():
            scores[name].append(estoi(x, way(x, g)))
    for name, v in scores.items():
        print(f"{name:26} ESTOI median {np.median(v):.3f}, {min(v):.3f} to {max(v):.3f}, {len(v)} files")
