# Hum that `--always` does not reach: angles tried, 2026-12-28

A Python prototype. Nothing here is decided or in the crate. If it is built, it needs its own ADR.

**Result: draw the phase of every 16 ms cell of the sound at random and keep only its loudness.** The date is in the phase of the hum, so
the hum need not be found, and neither its frequency nor its harmonic matters.

## Who can date what is left

- Hum above the 20th harmonic, from buzzing equipment: anyone with the grid's log.
- A supply more than 0.2 Hz off nominal: a generator has no public log, so it cannot be dated, but two recordings of it might be linked
  `[assumed]`. Mains hum on a tape that runs 1.2% fast sits at 50.6 Hz and can be dated by someone who knows or tries the speed.
- Fixed bands end somewhere: at 0.2 Hz of uncertainty the bands of both grids widen with each harmonic until they cover everything.

## Measured

Computer speech, 60 s, 8 kHz. Files that can be dated of 10, true log against 200 wrong ones; ESTOI 1 is untouched.
Logs: `ten_files.log`, `off_nominal_and_chance.log`.

| Hum | Untouched | `--always` | Bands to 12 + random phase above 700 Hz | Random phase on everything |
|---|---|---|---|---|
| harmonics 1 to 60 of 60 Hz, -40 dB | 10 | 10 | 0 | 1 (1.33) |
| harmonics 1 to 60 of 50.6 Hz, -40 dB | 10 | 10 | 0 | 0 |
| harmonics 1 to 10 of 50.6 Hz, -28 dB | 10 | 8 | 9 | 0 |
| none (20 files): most by chance | 1.25 | | 1.29 | 1.29 |
| ESTOI | 0.99 | 0.63 | 0.77 | 0.74 |

- Hum on harmonics 21 to 60 only, random phase above 1,230 Hz only: 10 of 10 before, 0 of 10 after, ESTOI 0.96.
- Bands to 20 with random phase above 1,230 Hz leaked in 3 of 10 at 50.6 Hz: hum between the bands.
- An attacker who knows the method and reads the beat of the harmonics in the loudness of the cells (`aware.py`, pulses at -20 dB): 5 of 6
  untouched files, 0 of 6 after random phase.
- Tried and dropped: a steady noise floor above 1,230 Hz (leaks at +20 dB, ESTOI 0.69), and a noise vocoder with 16 bands (1 of 6 leaked to the
  attack above). Searching higher (`--always --harmonics 60`) replaced nothing useful when the hum was not found: 2 of 2 leaked.

The pass marks set beforehand were 0 leaks in 10 and ESTOI 0.85. Random phase above 1,230 Hz passes both, but leaves the voice range open.
On everything it misses the second (0.74), though it does better than `--always` (0.63).

## Listening, 2026-12-28

The operator, on 20 s of one computer voice at 8 kHz, before seeing the ten-file results:

| Sample | Heard |
|---|---|
| `--always` as built | like industrial noise behind the voice, pretty distracting |
| bands to 20 + random phase above 1,230 Hz | fairly natural, with something like a slightly lower harmony |
| bands to 12 + random phase above 700 Hz | about the same, maybe a bit cleaner, the harmony layer still there |
| random phase on everything | unnatural, like a smoker or a formant effect; less clear, but still easy to follow |

Every word could be followed in all of them. So the scores (0.63, 0.76, 0.77, 0.74) rank the first one right and miss how unnatural the last one is.
The harmony may come from the replaced bands, which sit at fixed pitches `[assumed]`.

**Second listening, the same day,** after two faults were fixed (replaced sound 3 dB too quiet, and 11 dB of rumble at 45 to 65 Hz; the new versions
were also 1.6 and 3 dB louder overall). Bands to 12 + random phase above 700 Hz: "harmony layer is quieter yup, not bad". Random phase on
everything: "definitely better, still a little raspy/smoker like but not nearly as much as the last". So the harmony is reduced, not gone.

**Third, 2026-12-28 and 29:** of cells of 16 and 32 ms everywhere, in both versions, "4, slices of 16 ms is best to me". Of 16 ms in speech with 32 ms
in pauses, against 16 ms everywhere: "fine".

## What came of it

`adr/0018-enf-random-phase.md`, Proposed. "Four" there is the new `--always`, "five" is `--any-supply`. The table under *Measured* above is the first
version of the prototype; the design changed four times after it, each time because of a test:

| Design | What was wrong with it | Shown by |
|---|---|---|
| first, bands to the 12th harmonic | 3 dB too quiet; rumble at 45 to 65 Hz | the operator's ear, then `harmony.log` |
| both corrected | 650 Hz was open | `final.log`, `hole.log` |
| bands to the 14th harmonic | a steady tone gives the hum away; step 1 was missing | `real.log`, `hostile.log`, `long.log`, `where.log`, `tones*.log` |
| `scrub` and tones first | the loudness of cells of 16 ms dates long recordings | `chain_*.log`, `longer_*.log`, `loudness.log` |
| cells of 24 ms, 32 ms, or 16 ms at random moments | 24 ms leaks to an attacker with 24 ms; the others sound worse or score lower | `between.log`, `between_24.log` |
| **16 ms in speech, 32 ms in pauses** | **the final one** | `pauses_*.log`, `halfhour.log` |

`ENF_CELL_MS=16` or `32` brings the earlier cells back. `run13.sh` and `run15.sh` made the `chain_` and `pauses_` logs.

## Not tried

A real voice by ear; recordings over half an hour; sample rates other than 8 kHz; two tones close together, or one that comes and goes over minutes;
hum that comes and goes; an attack made by someone else.
