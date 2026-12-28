"""Can a soft note, or sound panned differently at different pitches, keep `check` from quiet hum?

    /usr/local/bin/python3 note_mix.py WORK ENF

Left and right share loud sound at 1 and 0.5 (own noise 34 dB below it), with hum on harmonics 1 to 20
in both, too quiet to stand out. Each row is the exit code of `check`: 1 is found, 0 is missed.
"""
import subprocess
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/design")
from enflib import save  # noqa: E402

work, enf = sys.argv[1:3]
R, S = 8000, 120
t = np.arange(R * S) / R


def signals(seed):
    r = np.random.default_rng(seed)
    n = R * S
    swing = sum(np.sin(2 * np.pi * t / p + r.uniform(0, 7)) for p in (41, 23, 13.7, 9.1, 6.3))
    cycles = 50 * t + np.cumsum(0.015 * swing) / R
    hum = sum(np.sin(2 * np.pi * k * cycles) for k in range(1, 21))
    return r.standard_normal((3, n)) * [[0.05], [0.001], [0.001]], hum


def low(x, hz):
    f = np.fft.rfft(x)
    f[int(hz * S):] = 0
    return np.fft.irfft(f, len(x))


def check(left, right):
    save(f"{work}/n.wav", np.array([left, right]), R, "f32")
    o = subprocess.run([enf, "check", f"{work}/n.wav"], capture_output=True, text=True)
    return o.returncode


def row(name, build, level=0.00008):
    codes = [check(*build(*signals(seed), level)) for seed in range(1, 6)]
    print(f"{name:42} found {codes.count(1)}, missed {codes.count(0)}, could not check {codes.count(4)} of 5", flush=True)


def plain(s, hum, level):
    return s[0] + s[1] + level * hum, 0.5 * s[0] + s[2] + level * hum


def with_note(pan, amount):
    def build(s, hum, level):
        left, right = plain(s, hum, level)
        note = amount * np.sin(2 * np.pi * 352.8 * t)
        return left + pan[0] * note, right + pan[1] * note
    return build


def bass_apart(s, hum, level):
    bass = low(s[0], 330)
    left, right = plain(s, hum, level)
    return left, right + 0.5 * bass


row("no hum (control)", plain, 0.0)
row("no note", plain)
for name, pan in [("in right only", (0, 1)), ("panned like the sound", (1, 0.5)), ("in both alike", (1, 1))]:
    for amount in (0.00003, 0.0001, 0.0003, 0.001, 0.0015, 0.002, 0.003):
        row(f"note {name}, {amount}", with_note(pan, amount))
row("sound under 330 Hz in the middle", bass_apart)
