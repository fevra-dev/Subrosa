"""Task 5: `check` and `scrub` on real recordings, before (`main`) and after the detect-and-refuse work, with added hum as the control.
real_sweep.py WORK FILES FROM_FILE [check]   WORK holds a binary OLD/enf and NEW/enf and gets the working copies; `check` leaves out scrub.
Material: FILES random WAV files of 30 s and over from the operator's folders, read only: up to 60 s from the middle, at their own rate
and channels. Each is tried as it is, and with hum on harmonics 1 to 10 of 50 or 60 Hz, 30 and 40 dB below it, in every channel.
One line per file, level and version: exit codes, and the evidence `check` gave (H a harmonic, D all together, S sidebands).
File names go to WORK/names.txt only. Log: r.log."""
import os, random, re, subprocess, sys
import numpy as np
from enflib import save, load, Log
WORK, FILES, START = os.path.abspath(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); SCRUB = len(sys.argv) < 5

def material():
    found = subprocess.run(["find", *[os.path.expanduser(f"~/{d}") for d in ("Music", "Desktop", "Documents")], "-iname", "*.wav", "-size", "+1M", "-size", "-200M"], capture_output=True, text=True).stdout.splitlines()
    found.sort(); random.Random(2027).shuffle(found); n = 0
    for f in found:
        if n == FILES: return
        try: x, rate = load(f)
        except Exception: continue
        if x.shape[1] < 30 * rate or not np.isfinite(x).all() or np.abs(x).max() < 1e-3: continue
        n += 1; keep = min(x.shape[1], 60 * rate); a = (x.shape[1] - keep) // 2
        if n > START: yield n, f, x[:, a:a + keep], rate

def run(version, *args):
    r = subprocess.run([f"{WORK}/{version}/enf", *args], capture_output=True, text=True); return r.returncode, r.stdout

def evidence(text):
    return "D" if "from all harmonics together" in text else "S" if "from sidebands" in text else "H" if "from harmonic" in text else "H" if "trace FOUND" in text else "-"

if __name__ == "__main__":
    for n, name, x, rate in material():
        open(WORK + "/names.txt", "a").write(f"{n} {name}\n")
        t = np.arange(x.shape[1]) / rate; f0 = (50, 60)[n % 2]; cycles = f0 * t + Log(n, .02, 65).cycles(t)
        hum = sum(np.sin(2 * np.pi * k * cycles + k * k) for k in range(1, 11)); hum *= np.sqrt(np.mean(x * x)) / hum.std()
        p, q = f"{WORK}/r{START}.wav", f"{WORK}/r{START}.out.wav"
        for level in (None, -30, -40):
            save(p, x if level is None else x + 10 ** (level / 20) * hum, rate, "f32"); row = []
            for version in ("OLD", "NEW"):
                code, text = run(version, "check", p); out = f"check {code}{evidence(text)}"
                if SCRUB:
                    if os.path.exists(q): os.remove(q)
                    c, text = run(version, "scrub", p, q); after = text[text.rfind("after"):]
                    out += f" scrub {c}{evidence(after) if c == 3 else ''}{'s' if 'can still be read' in text else ''}"
                row.append(out)
            print(f"file {n:2} {len(x)}ch {rate} Hz {'as it is' if level is None else f'hum {f0} Hz {level} dB':16} | old {row[0]:18} | new {row[1]}", flush=True)
    for f in (p, q):
        if os.path.exists(f): os.remove(f)
