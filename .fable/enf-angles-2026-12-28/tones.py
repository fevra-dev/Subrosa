"""R1 again: a steady tone beside a harmonic, over a quiet floor or under `speech`. Which step before random phase stops it?

    ENF_WAY=four ENF_SECONDS=600 /usr/local/bin/python3 tones.py FILES HUM_DB TONE_DB TONE_HZ [steady|beeps|sweep|wander] [speech]

Hum on harmonics 1 to 60 of 50 Hz and the tone are given against computer speech, there or not. The attacker knows the
tone's pitch, and tries every harmonic within 60 Hz of it, also with quiet moments counting as much as loud ones. "Without" is the same with no hum: what chance gives.
A tone that is not steady: `beeps` of 0.3 s every 2 s, a `sweep` of 2 Hz over the recording, or a `wander` of about 0.5 Hz that changes over
seconds, like a fan. The attacker is given its exact phase, which the recording would not show.
"""
from scipy.ndimage import uniform_filter1d

from hostile import *


WAY = os.environ.get("ENF_WAY", "four")


def unsteady(shape, g):
    """Extra cycles of the tone over time, and its loudness."""
    t = np.arange(R * S) / R
    if shape == "beeps":
        return 0 * t, np.clip((t % 2 < 0.3) * 1.0, 0, 1)
    if shape == "sweep":
        return t * t / S, 1
    if shape == "wander":
        slow_noise = np.interp(t, np.arange(0, S + 3, 3), g.standard_normal(len(np.arange(0, S + 3, 3))))
        return np.cumsum(0.5 * slow_noise) / R, 1
    return 0 * t, 1


def beat(y, C, hz, extra=0):
    t, best = np.arange(R * S) / R, 0
    for width in (60, 25):
        p = np.abs(near(y, hz, width)) ** 2
        loud = uniform_filter1d(p, R) + 1e-3 * p.mean()
        for k in range(1, 61):
            if abs(50 * k - hz) < width:
                turn = np.exp(-2j * np.pi * ((50 * k - hz) * t - extra))
                best = max(best, slow_beat(p * turn, C, k), slow_beat(p / loud * turn, C, k))
    return best


if __name__ == "__main__":
    files, hum_db, tone_db, hz = int(sys.argv[1]), *map(float, sys.argv[2:5])
    shape = (sys.argv[5:] or ["steady"])[0]
    rows, codes = {}, []
    for seed in range(1, files + 1):
        g = np.random.default_rng(seed + 50)
        logs_ = logs(seed + 700, S)
        C = cyc(logs_, S)
        loud = speech(60, R, seed + 90).std()
        h = hum(S, R, 50, logs_[0], {k: 1.0 for k in range(1, 61)}, seed)
        h *= 10 ** (hum_db / 20) * loud / h.std()
        extra, swell = unsteady(shape, np.random.default_rng(seed))
        tone = swell * 10 ** (tone_db / 20) * loud * 2 ** 0.5 * np.sin(2 * np.pi * (hz * np.arange(R * S) / R + extra))
        quiet = 0.001 * g.standard_normal(R * S)
        if sys.argv[6:] == ["speech"]:
            quiet = quiet + np.concatenate([speech(60, R, seed * 100 + i) for i in range(S // 60)])
        for what, x in (("with", quiet + h + tone), ("without", quiet + tone)):
            first, code = plain(x)
            codes.append(code)
            for step, z in (("as it is", x), ("scrub", first), ("untone", untone(x, g)[0]), ("scrub, untone", untone(first, g)[0])):
                rows.setdefault((step, "-", what), []).append(beat(z, C, hz, extra))
                rows.setdefault((step, WAY, what), []).append(beat({"four": four, "five": five}[WAY](z, g), C, hz, extra))
    print(f"{S} s, hum {hum_db:.0f} dB, tone {tone_db:.0f} dB at {hz:.0f} Hz, {shape} {" ".join(sys.argv[6:])}, {files} files | exit codes of scrub, with and without hum in turn: {codes}")
    for (step, way, what), v in rows.items():
        if what == "with":
            c = rows[step, way, "without"]
            print(f"  {step:14} then {way:5} leaks {sum(u > 1.3 for u in v)} of {len(v)} | most {max(v):.2f} | without hum {max(c):.2f}", flush=True)
