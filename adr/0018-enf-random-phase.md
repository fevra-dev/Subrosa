# ADR-0018 — subrosa-enf: random phase, to hide hum without finding it

**Status:** Proposed · **Date:** 2026-12-28 · **Self-grilled:** 2026-12-28 (R1 to R9 below, by the author). Owed before Accepted: an answer to R1, an independent grill (ADR-0000 rule 5) and the operator's sign-off
**Supersedes:** ADR-0013 Decision 9, once Accepted · **Superseded-by:** —

Nothing in the crate changes until the operator approves this. All numbers come from a Python prototype in `.fable/enf-angles-2026-12-28/`.

## Context

`scrub --always` (ADR-0013, Decision 9) replaces fixed bands at harmonics 1 to 20 of 50 and 60 Hz with noise. Three things are wrong with it:

- **It stops.** Quiet hum above the 20th harmonic, or from a supply more than 0.2 Hz off nominal, stays. The second is mains hum on a recording that plays at the wrong speed: a tape 1.2% fast puts 50 Hz at 50.6. Fixed bands cannot be extended to cover this, because they widen with each harmonic until they cover everything.
- **It hurts speech.** The noise follows the sound only every 2 s, so it fills the gaps between syllables: ESTOI 0.63, where 1 is untouched and steady noise 8 dB below the voice gives about the same.
- **It is unpleasant.** The operator, listening on 2026-12-28: "sounds like industrial noise behind it and is pretty distracting".

The date is in the *phase* of the hum: how far it has run ahead of or behind a perfect 50 Hz. Its loudness carries far less of that, though not nothing (R1, R2). So the phase can be destroyed everywhere, without knowing where the hum is.

## Decision

1. **Random phase.** Cut the sound into short overlapping cells, take the spectrum of each, keep the size of every value and draw its angle at random, then put the cells back together, as loud as before. Angles come from the operating system's secure generator (ADR-0013, Decision 8). If it is unavailable, nothing is written.
2. **`scrub --always` uses it instead of noise,** in the bands of harmonics 1 to 14 of both grids and on everything above 700 Hz. Between those bands the voice stays as it was. The bands must reach the 700 Hz: with 12 of them, 650 Hz was open, and hum there alone dated 7 of 10 files (`hole.log`; with 14, 0 of 10).
3. **A new option, `--any-supply`, uses it on everything.** It is for a recording that may run at the wrong speed, or whose supply is unknown. It makes a voice sound unnatural, and the help says so.
4. **Cells are about 16 ms, and about 64 ms below 190 Hz** (in `--always`: for harmonics 1 to 3), rounded to a power of two samples at the file's own rate. A cell of 16 ms cannot tell 50 Hz from a voice at 100 Hz: it filled 45 to 65 Hz with 11 dB of rumble, which `check` took for hum in 6 of 8 files. With 64 ms it added 1 dB, and `check` was right in 8 of 8.
5. **Every channel gets its own angles.** The stereo image is lost where the phase is redrawn. One angle for all channels would keep it, but leaks (R3).
6. **Plain `scrub` is unchanged, and still runs first:** loud hum is found and replaced as before. Afterwards the result is judged as before, with the same exit codes. Exit 0 still does not mean that nobody can date the file.
7. **The guide and `--help` say what it is for:** speech. Music loses its attacks and its tone.

## Considered Options

- **Random phase in cells: chosen.** The only idea tried that hides hum at any frequency and leaves speech easy to follow.
- **Wider or more fixed bands:** rejected. Wide enough for a wander of 0.2 Hz, those of both grids together cover everything from about 1,500 Hz (calculated), and up to the 20th harmonic they already cost speech more than random phase.
- **Search higher (`--always --harmonics 60`):** rejected. Hum too quiet to find stays: 2 of 2 files leaked.
- **A steady noise floor above 1,230 Hz:** rejected. Still leaked 20 dB above the quietest sound, at ESTOI 0.69.
- **A noise vocoder (keep only the slow loudness of 16 bands):** kept in reserve. It hides hum too (0 of 10), but 1 of 6 leaked to an attack on its loudness, and it sounds less like the speaker `[assumed]`.
- **Random playback speed:** rejected in ADR-0013.
- **One option instead of two:** rejected. Random phase on everything sounds unnatural to the operator, and bands alone miss a supply off nominal (9 of 10 leaked).

## Measured

Prototype at 8 kHz, computer speech of 60 s unless it says otherwise. "Datable": the true log leads the best of 200 wrong ones by more than 1.3. Without hum, 40 redrawn files reached 1.29 at most.

| Hum | Untouched | `--always` today | New `--always` | `--any-supply` |
|---|---|---|---|---|
| Harmonics 1 to 10 of 60 Hz, two levels | 18 of 20 | 0 of 20 | 0 of 20 | 0 of 20 |
| Harmonics 1 to 10 of 50.1 Hz | 10 of 10 | 0 of 10 | 0 of 10 | 0 of 10 |
| Harmonics 1 to 60 of 60 Hz | 10 of 10 | 10 of 10 | 0 of 10 | 0 of 10 |
| Harmonics 1 to 60 of 50.6 Hz (fast tape) | 10 of 10 | 10 of 10 | 0 of 10 | 1 of 10 (1.38) |
| Harmonics 1 to 10 of 50.6 Hz | 10 of 10 | 10 of 10 | 3 of 10 | 1 of 10 (1.36) |
| **19 real recordings**, mostly music, harmonics 1 to 60 | 19 of 19 | 19 of 19 | 4 of 19 (most 1.35) | 1 of 19 (1.33) |
| Ten minutes, harmonics 1 to 60 of 50 Hz | 3 of 3 (7.8) | not run | 0 of 3 (1.25) | 0 of 3 (1.02) |
| ESTOI, 1 is untouched | | 0.63 | 0.74 | 0.72 |

- The computer-speech rows for the new `--always` were run with bands to the 12th harmonic; the real recordings and the ten-minute files with bands to the 14th. The first have to be run again.
- **The real recordings may keep a faint trace.** A wrong log in place of the true one passed 1.3 on none of the 19. Four files that had crossed the line were redrawn four times each: the crossing moved to another harmonic every time, and both versions did alike, so the difference between 4 and 1 of 19 means little. But below and above 700 Hz the true log scored higher than the wrong one on average in 13 of 14 comparisons, by up to 0.14, and the same in one (`where.log`). These files were picked because they had scored high, which explains part of that.
- **By ear** (the operator, one computer voice): the new `--always` "not bad", with a faint "harmony layer" left; `--any-supply` "still a little raspy/smoker like". The words could be followed in both. Today's `--always` is "pretty distracting".
- `check` on 20 results of computer speech from each: right every time. On the 19 real files without added hum it said *found* 5 times on the untouched files, 4 after today's `--always`, 7 after the new one and 0 after `--any-supply`.

## Consequences

- Hides quiet hum at any harmonic, which nothing in the crate does today, and speech is easier to follow than after today's `--always`.
- One pass over the file replaces some 200 filter runs per channel, so it should be much faster than 6.4 minutes for ten minutes of stereo `[assumed]`.
- Stereo is lost where the phase is redrawn, and music is spoiled. Today's `--always` spoils both less. Whoever cleans music has plain `scrub` only, which is not for hiding a date.
- Where today's `--always` works, at harmonics 1 to 20, it has no trouble with a steady tone; the new one does (R1). For that case the change is a step back.

## Security Considerations & Mitigations

The author's own grill. The attacks are in `hostile.py`, `aware.py` and `long.py`.

| | How it breaks | Answer |
|---|---|---|
| **R1** | **A steady tone within some 60 Hz of a harmonic** (the whine of a camera or computer, a test tone, a held synth note) beats with the hum, slowly, and the loudness of the cells keeps that beat. In quiet sound: under 1.25 in one minute, but **3 of 3 datable in ten minutes, up to 2.8,** with either option. Without hum 0.5. In speech: 0 of 20 in one minute, not run longer | **Open. It should be solved before this is accepted.** Idea, not tried: find tones that stay for many seconds and replace those with noise, as `scrub` does with hum |
| R2 | Neighbouring harmonics beat at 50 or 100 Hz, and an attacker who knows the cells can look for that in their loudness. Ten minutes: untouched 3 of 3 (2.4), new `--always` 1 of 3 (1.36), `--any-supply` 0 of 3 (1.19) | Reduced. It may grow with length: an hour was not run |
| R3 | One random angle for all channels keeps the angle between them: hum in one and a tone in the other dated 10 of 10 | Decision 5: own angles, 0 of 10 |
| R4 | A supply off nominal with hum only on low harmonics falls between the bands: 3 of 10 after the new `--always` | `--any-supply`. The user has to know that a tape may run fast, so the guide must ask that question |
| R5 | Averaging many scrubs of one recording brings back what is the same in all of them. Ten scrubs: 1 of 10 (1.36) and 0 of 10 | The angles are new every time, so nothing should add up. The one file is not explained |
| R6 | **`check` is blind to R1 and R2.** After `--any-supply` it called all 58 files clean, 29 of them with hum added. That is no evidence that they are | The output must say that it cannot judge this, as `check` says of quiet hum today |
| R7 | A raspy voice sounds disguised. It is not: pitch, rhythm and choice of words stay | The guide says so beside the option |
| R8 | The result shows that it was treated, and how | Accepted, as in ADR-0013, Decision 7 |
| R9 | Only 8 kHz was tried. At 44.1 kHz a cell of a power of two samples is 12 or 23 ms, and there are more harmonics | To be measured in the crate |

## Enforcement

Tests in the crate, each seen failing without its part, before the old noise fill is removed:

| Test | Demands |
|---|---|
| `deny_dating_quiet_hum_up_to_the_60th_harmonic` | the attack of `tests/grid_log.rs` finds nothing on harmonics 1 to 60 |
| `deny_dating_a_fast_tape_after_any_supply` | the same at 50.6 Hz |
| `deny_a_harmonic_between_the_bands_and_the_rest` | hum on any one harmonic from 1 to 60 of either grid is gone |
| `deny_a_tone_giving_the_hum_away` | R1, on ten minutes |
| `deny_one_angle_for_two_channels` | R3 |
| `deny_rumble_or_a_change_in_loudness` | at most 2 dB at 45 to 65 Hz for `--always`, and 1 dB overall |

Then again: the 60 real files, the independent reviewer's attack, and the operator's ears on a real voice.
