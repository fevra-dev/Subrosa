"""Does the method add a pitch of its own? Noise has none, so any regular beat or ripple in the output comes from the method.

    /usr/local/bin/python3 harmony.py

For steady noise put through each version: how far the spectrum ripples at a spacing of 50 and 60 Hz, how far the loudness beats at the cell
rate, and, for a voice-like buzz at 100, 110 and 125 Hz, how much slow beating (2 to 60 Hz) is added. All in dB; the first row is the control.
"""
import whole as w
from whole import *


def loose(x, rng, ms, low=0):
    """cells(), but cut at irregular places: every hop differs by up to a third."""
    n = R * ms // 1000 // 2 * 2
    out, at = np.zeros(R * S + 4 * n), 0
    y = np.pad(x, 2 * n)
    high = lambda size: np.arange(size // 2 + 1) * R / size >= low
    a, b = 0, int(n // 2 * rng.uniform(0.67, 1.33))
    while b < len(y) - n:
        c = b + int(n // 2 * rng.uniform(0.67, 1.33))
        win = np.concatenate([np.sin(0.5 * np.pi * (np.arange(b - a) + 0.5) / (b - a)), np.cos(0.5 * np.pi * (np.arange(c - b) + 0.5) / (c - b))])
        Z = np.fft.rfft(y[a:c] * win)
        k = high(c - a)
        Z[k] = np.abs(Z[k]) * np.exp(2j * np.pi * rng.random(k.sum()))
        out[a:c] += np.fft.irfft(Z, c - a) * win
        a, b = b, c
    return out[2 * n:-2 * n]


VERSIONS = {
    "untouched": lambda x, g: x,
    "sample 4": lambda x, g: w.quiet_fill(x, g, 16, 12, 700),
    "4, as loud as before": lambda x, g: fill(x, g, 16, 12, 700),
    "four": four,
    "five": five,
    "sample 5": w.IDEAS["everything, 16 ms"],
    "5, loose cells": lambda x, g: loose(x, g, 16),
}


def ripple(y, spacing):
    P = np.abs(np.fft.rfft(y)) ** 2
    P = P[: len(P) // S * S].reshape(-1, S).mean(1)[80:640]
    f = np.arange(80, 640)
    log = 10 * np.log10(P)
    log = log - np.convolve(log, np.ones(61) / 61, "same")
    return 2 * np.abs((log[60:-60] * np.exp(2j * np.pi * f[60:-60] / spacing)).mean())


def beat(y, lo, hi, top=3000):
    e = np.fft.irfft(np.fft.rfft(y) * ((F > 80) & (F < top)), R * S) ** 2
    E = np.abs(np.fft.rfft(e / e.mean()))[: 400 * S] / len(e) * 2
    return 10 * np.log10(1 + np.sqrt((E[int(lo * S):int(hi * S)] ** 2).sum()))


if __name__ == "__main__":
    g = np.random.default_rng(1)
    noise = 0.05 * g.standard_normal(R * S)
    t = np.arange(R * S) / R
    print(f"{'':28} ripple 50 Hz | 60 Hz | beat at 125 Hz, noise | slow beat of a buzz at 100, 110, 125 Hz")
    for name, way in VERSIONS.items():
        y = way(noise, g)
        buzz = []
        for pitch in (100, 110, 125):
            v = sum(np.cos(2 * np.pi * k * pitch * t) / k for k in range(1, 28)) * 0.05
            buzz.append(beat(way(v + 0.02 * noise, g), 2, 60))
        print(f"{name:28} {ripple(y, 50):8.2f}     | {ripple(y, 60):5.2f} | {beat(y, 124.5, 125.5):10.2f}            | " + "  ".join(f"{b:5.2f}" for b in buzz), flush=True)
