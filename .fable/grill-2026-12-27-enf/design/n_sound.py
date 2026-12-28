"""What it costs the sound when `scrub` replaces all 20 harmonics once it finds hum, not only those that stand out.
n_sound.py WORK FILES WIDTH ...   WORK holds a binary `enf` that reads the width for the other harmonics from REST (none: as built), and `audio`.
Material: FILES random WAV files of the operator's (first 60 s, mono, 8 kHz) and speech from macOS `say`. Hum 20 dB below the file on
harmonics 1 to 3 of 60 Hz is added; the clean file is the reference. Log: n.log. Pass mark, set before running: against "as built", at
most 0.5 dB more change in overall loudness, and at most 1 dB more in any third-octave band to 1.4 kHz (mean absolute change over
0.4 s frames within 40 dB of the loudest)."""
import sys, os, random, subprocess
import numpy as np
import enflib
from enflib import save, load, Log
W = os.path.abspath(sys.argv[1]); enflib.BIN = W + "/enf"; R = 8000
BANDS = [(c * 2 ** (-1 / 6), c * 2 ** (1 / 6)) for c in (63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250)]

def mono8k(x, r):
    x = x[:, :60 * r].mean(0); secs = len(x) // r; X = np.fft.rfft(x[:secs * r])[:secs * R // 2 + 1]; X[-1] = 0
    return np.fft.irfft(X, secs * R) * secs * R / (secs * r)

def material(count):
    found = subprocess.run(["find", *[os.path.expanduser(f"~/{d}") for d in ("Music", "Desktop", "Documents")], "-iname", "*.wav", "-size", "+3M", "-size", "-80M"], capture_output=True, text=True).stdout.splitlines()
    random.Random(11).shuffle(found); n = 0
    for f in found:
        if n == count: break
        try: x, r = load(f)
        except Exception: continue
        if x.shape[1] < 60 * r or r < R: continue
        x = mono8k(x, r)
        if np.abs(x).max() > 1e-2: n += 1; yield f"file {n}", x
    text = "The recording was made in a small room near the station. " "We spoke for about an hour, and nobody else was present. " "I asked whether the documents were genuine, and the answer was yes. "
    for voice in ("Samantha", "Daniel", "Karen", "Rishi"):
        p = W + "/audio/say.wav"
        subprocess.run(["say", "-v", voice, "-o", p, "--data-format=LEI16@22050", text * 6], check=True)
        x = mono8k(*load(p)); yield f"speech {voice}", x + 1e-3 * np.random.default_rng(1).standard_normal(len(x))

def bands(x):
    L = int(.4 * R); w = np.hanning(L); P = np.abs(np.fft.rfft(x[:len(x) // L * L].reshape(-1, L) * w, axis=1)) ** 2; q = np.fft.rfftfreq(L, 1 / R)
    return np.array([P[:, (q >= lo) & (q < hi)].sum(1) for lo, hi in BANDS]) + 1e-12

def change(clean, out):
    a, b = bands(clean), bands(out); level = lambda v: 10 * np.log10(np.mean(v * v)); each = []
    for x, y in zip(a, b): loud = x > x.max() * 1e-4; each.append(np.abs(10 * np.log10(y[loud] / x[loud])).mean())
    return level(out) - level(clean), np.array(each)

if __name__ == "__main__":
    worst = {}
    for name, x in material(int(sys.argv[2])):
        x = x / np.abs(x).max() * .5; t = np.arange(len(x)) / R; cyc = 60 * t + Log(len(name), .02, 65).cycles(t)
        hum = .1 * x.std() * sum(np.sin(2 * np.pi * k * cyc) for k in (1, 2, 3)) * np.sqrt(2 / 3); rows = {}
        for mode in ("", *sys.argv[3:]):
            os.environ.pop("REST", None)
            if mode: os.environ["REST"] = mode
            p, q = W + "/audio/n.wav", W + "/audio/n.out.wav"
            if os.path.exists(q): os.remove(q)
            save(p, x + hum, R, "f32"); code, text = enflib.run("scrub", p, q); rows[mode] = (code, "replaced harmonics" in text, *change(x, load(q)[0][0]))
        base = rows[""]
        for mode in ("", *sys.argv[3:]):
            code, hit, loud, each = rows[mode]; more = each - base[3]
            if mode and base[1]: worst.setdefault(mode, []).append((abs(loud) - abs(base[2]), more.max()))
            print(f"{name:15} rest {mode or 'as built':8} exit {code} scrubbed {'yes' if hit else 'no '} | loudness {loud:+.2f} dB | bands: mean {each.mean():.2f} most {each.max():.2f} | worst more than as built {more.max():.2f}", flush=True)
    for mode, v in worst.items():
        v = np.array(v); print(f"rest {mode}: {len(v)} files; more loudness change: most {v[:, 0].max():.2f} dB; worst band: median file {np.median(v[:, 1]):.2f}, worst file {v[:, 1].max():.2f} dB; files over the mark {int(((v[:, 0] > .5) | (v[:, 1] > 1)).sum())}")
