# ADR-0018 — subrosa-enf: random phase, to hide hum without finding it

**Status:** Proposed, parked by the operator on 2026-12-29 · **Date:** 2026-12-28 · **Self-grilled:** 2026-12-28 (R1 to R10 below, by the author) · **Independently grilled:** 2026-12-29, verdict **broken** (I1 to I5 below). **Not to be accepted or built as it stands**. What it taught goes into the speech rebuild ("Later" in ADR-0013): do not keep the loudness of the original cell by cell
**Supersedes:** ADR-0013 Decision 9, once Accepted · **Superseded-by:** —

Nothing in the crate changes until the operator approves this. All numbers come from a Python prototype in `.fable/enf-angles-2026-12-28/`.

## Independent grill, 2026-12-29: broken

A reviewer with no part in the design dated files from both options. Ten minutes of computer speech unless stated; "wrong" is the most a wrong log reached in the true log's place. Scripts and logs: `independent-grill/` in the prototype's folder. The author read the attack and reran I2 on file 1: 1.90 against 0.98.

| | How it breaks | True log | Wrong |
|---|---|---|---|
| **I1** | **Buzz whose harmonics peak together,** as from a dimmer, at -30 dB. The loudness of the cells is added up across all bands, and pauses count more. Cells of 32 ms weaken the beat but keep it | `--any-supply`, half an hour: 2.06 and 2.62, 2 of 2. Ten minutes: 3 of 5, and `--always` 0 of 2 | 1.02; 1.40 |
| **I2** | **Digital silence switches the 32 ms cells off.** With over a tenth of the file silent, all other sound counts as loud | 1.72 to 1.98, 5 of 5 | 1.01 |
| **I3** | **At 44.1 kHz, Decision 4 gives cells of 23 ms in pauses,** the length R2 rejects. Simulated at 8 kHz | 1.61 to 1.76, 5 of 5 | 1.22 |
| **I4** | **A quiet steady tone under speech** passes the tone remover, which measures "beside" with the speech in it. Read in the pauses, hum at -34 dB | One tone: 3 of 5 (2.82). Three tones: 3 of 5, and `--always` 2 of 3 (2.13) | 1.13 |
| **I5** | **Several scrubs of one recording:** the loudness of the cells is averaged, not the sound as in R5. Eight scrubs, buzz as in I1 | `--any-supply` 5 of 5 (2.35), `--always` 2 of 2 (1.95) | 1.40 |

I2 and I3 are faults in a rule and could be mended. **I1, I4 and I5 share one cause that cannot be mended with the length of the cells: the method keeps the loudness of every cell, and the loudness carries the hum.**

One scrub of hum whose harmonics do not peak together, at -40 dB, stood: 0 of 5. Not tried, and not to be read as safe: stereo, hum or tones that come and go, a voice loud in one band while hum lies open in another, real voices, real files at 44.1 kHz.

What the grill found wrong in this record, besides the lines corrected below: "beside" in Decision 6 is not defined; no test guards the 32 ms cells, and `tests/grid_log.rs` uses files of two minutes, too short for this leak; the tone test does not ask for speech; and replacing all of ADR-0013 Decision 9 would also drop its rule for the other harmonics of a supply that was found (Y5).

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
4. **How long a cell is** decides both the sound and the leak. In time, rounded to a power of two samples at the file's own rate:
   - **About 16 ms while the sound is loud.** The operator preferred this length by ear, and found it with the longer pauses below "fine" (2026-12-29).
   - **About 32 ms in pauses,** where the sound is less than 15 dB above its quietest tenth, with a soft change between the two. That is where hum lies open, and cells of 16 ms or 24 ms there let a long recording leak (R2).
   - **About 64 ms below 190 Hz** (in `--always`: for harmonics 1 to 3). A cell of 16 ms cannot tell 50 Hz from a voice at 100 Hz: it filled 45 to 65 Hz with 11 dB of rumble, which `check` took for hum in 6 of 8 files. With 64 ms it added 1 dB, and `check` was right in 8 of 8.
5. **Every channel gets its own angles.** The stereo image is lost where the phase is redrawn. One angle for all channels would keep it, but leaks (R3).
6. **Three steps, in this order:**
   1. Plain `scrub`, unchanged: loud hum is found and replaced as before.
   2. **Tones that stay are replaced with noise** as loud as the sound beside them. A tone is what stands 9 dB above its surroundings, averaged over about 8 s, in frames of about 4 s. Without this step a tone gives the hum away (R1). It needs no knowledge of hum.
   3. Random phase.
   The result is judged as before, with the same exit codes. Exit 0 still does not mean that nobody can date the file.
7. **The guide and `--help` say what it is for:** speech. Music loses its attacks, its tone and its long held notes.

## Considered Options

- **Random phase in cells: chosen.** The only idea tried that weakens hum at any frequency and leaves speech easy to follow.
- **Wider or more fixed bands:** rejected. Wide enough for a wander of 0.2 Hz, those of both grids together cover everything from about 1,500 Hz (calculated), and up to the 20th harmonic they already cost speech more than random phase.
- **Search higher (`--always --harmonics 60`):** rejected. Hum too quiet to find stays: 2 of 2 files leaked.
- **A steady noise floor above 1,230 Hz:** rejected. Still leaked 20 dB above the quietest sound, at ESTOI 0.69.
- **A noise vocoder (keep only the slow loudness of 16 bands):** kept in reserve. It hides hum too (0 of 10), but 1 of 6 leaked to an attack on its loudness, and it sounds less like the speaker `[assumed]`.
- **Cells of one length:** rejected. 16 ms leaks in long recordings, and so does 24 ms once the attacker uses 24 ms too. 32 ms does not, but the operator liked it less.
- **Cells of 16 ms read up to 10 ms too early or too late, at random:** kept in reserve. It hides the hum as well as 32 ms does, at the lowest ESTOI of the five.
- **Random playback speed:** rejected in ADR-0013.
- **One option instead of two:** rejected. Random phase on everything sounds unnatural to the operator, and bands alone miss a supply off nominal (9 of 10 leaked).

## Measured

Prototype at 8 kHz, all steps, computer speech of 60 s unless it says otherwise. "Datable": the true log leads the best of 200 wrong ones by more than 1.3; the most any file reached is in brackets.

| Hum | Untouched | `--always` today | New `--always` | `--any-supply` |
|---|---|---|---|---|
| Harmonics 1 to 10 of 60 Hz | 10 of 10 | 0 of 10 | 0 of 10 (1.07) | 0 of 10 (1.14) |
| Harmonics 1 to 10 of 50.1 Hz | 10 of 10 | 0 of 10 | 0 of 10 (1.15) | 0 of 10 (1.16) |
| Harmonics 1 to 60 of 60 Hz | 10 of 10 | 10 of 10 | 0 of 10 (1.09) | 0 of 10 (1.24) |
| Harmonics 1 to 60 of 50.6 Hz (fast tape) | 10 of 10 | 10 of 10 | 0 of 10 (1.19) | 0 of 10 (1.25) |
| **Harmonics 1 to 10 of 50.6 Hz** | 10 of 10 | 10 of 10 | **3 of 10 (1.44)** | 0 of 10 (1.29) |
| **19 real recordings**, mostly music, harmonics 1 to 60 | 19 of 19 | 19 of 19 | 1 of 19 (1.32) | 0 of 19 (1.19) |
| The same with a wrong log for the true one: what chance gives | 1 of 19 (1.41) | 0 of 19 (1.25) | 1 of 19 (1.33) | 1 of 19 (1.38) |
| Ten minutes, harmonics 1 to 60 of 50 Hz | 3 of 3 (7.8) | not run | 0 of 6 (1.18) | 0 of 6 (1.18) |
| Ten minutes, the attack on loudness (R2); wrong logs reached 1.08 | 3 of 3 (2.4) | not run | 0 of 6 (1.04) | 0 of 6 (1.07) |
| ESTOI, 1 is untouched | | 0.63 | 0.74 | 0.72 |

- Logs: `pauses_*.log`; the two columns before them and ESTOI of today's `--always` from `chain_*.log` and `long.log`. Other logs are of earlier designs, and say so or are named in the README.
- **Random phase alone was not enough.** Without the first two steps, and with cells of 16 ms, 4 and 1 of the 19 real recordings crossed the line, by a little.
- **By ear** (the operator, one computer voice): the new `--always` "not bad", with a faint "harmony layer" left, and with the final cells "fine"; `--any-supply`, heard with cells of 16 ms only, "still a little raspy/smoker like". The words could be followed in both. Today's `--always` is "pretty distracting".
- `check` on 20 results of computer speech from each: no false alarm. It also found nothing in the untouched files with hum, so this says nothing about what it can find. On the 19 real files without added hum it said *found* 5 times on the untouched files, 4 after today's `--always`, 4 after the new one and 0 after `--any-supply`.

## Consequences

- Makes quiet hum at any harmonic much harder to date, which nothing in the crate does today, but does not hide it (I1 to I5). Speech is easier to follow than after today's `--always`.
- One pass over the file replaces some 200 filter runs per channel, so it should be much faster than 6.4 minutes for ten minutes of stereo `[assumed]`.
- Stereo is lost where the phase is redrawn, and music is spoiled. Today's `--always` spoils both less. Whoever cleans music has plain `scrub` only, which is not for hiding a date.
- Removing tones cost a voice nothing measurable (ESTOI 1.000 against the untouched voice, five files). **In music it is brutal:** on the 19 real recordings, mostly music, the difference it made held 4 to 83% of the energy, 42% in the middle one (`taken.log`).
- Three steps are more code than one, and the second is new: a tone it misses is a leak that nothing reports (R6).

## Security Considerations & Mitigations

The author's own grill. The attacks are in `hostile.py`, `aware.py` and `long.py`.

| | How it breaks | Answer |
|---|---|---|
| **R1** | **A steady tone within some 60 Hz of a harmonic** (the whine of a camera or computer, a test tone, a held synth note) beats with the hum, slowly, and the loudness of the cells keeps that beat. Random phase alone, ten minutes in quiet sound: datable in 5 of 7 settings of hum, tone and pitch, up to 5.19. The quieter tone was worse than the loud one | **Decision 6, step 2.** 0 of 7 settings, two files each, up to 0.88; without hum up to 0.81. Also closed for beeps, a tone that slides and one that wavers (1.11), under speech (1.01, but the attack mostly failed on the untouched sound too, so this showed nothing; see I4), and for `--any-supply` in the four settings tried (1.06). That was with cells of 16 ms; with the final cells, three settings for each option, up to 0.84. Plain `scrub` alone is not enough: up to 3.91, when it cannot find the hum. `tones*.log` |
| **R2** | **Neighbouring harmonics make the loudness of the cells beat** at 50 or 100 Hz, and an attacker who knows the method can look for that. It grows with length. Ten minutes, cells of 16 ms: the true log beat every wrong one in 9 of 9 files, by a little (1.05 to 1.22, `longer_four.log`), and with hum 10 dB louder it passed 1.3 in 4 of 4 (1.67) | **Decision 4: 32 ms in pauses.** With the louder hum, four files, attacker with cells of 16, 24 and 32 ms: true log 1.03, wrong logs 1.07 at most (`between_24.log`), and 1.14 against 1.00 in an earlier run of one of them (`between.log`). All of these with the layout of `--any-supply`. Not enough: I1, I2, I3. **Half an hour,** hum as in the table: cells of 16 ms leak in 3 of 3 files (1.65), the final cells in 0 of 3 (1.10; wrong logs 1.05; `halfhour.log`, without step 1). Longer was not run |
| R3 | One random angle for all channels keeps the angle between them: hum in one and a tone in the other dated 10 of 10 | Decision 5: own angles, 0 of 10 |
| R4 | A supply off nominal with hum only on low harmonics falls between the bands: 3 of 10 after the new `--always` (1.44). **Not closed there** | `--any-supply`. The user has to know that a tape may run fast, so the guide must ask that question |
| R5 | Averaging many scrubs of one recording brings back what is the same in all of them. Ten scrubs: 0 of 10 (1.25) and 0 of 10 (1.27) | The angles are new every time. Random phase alone gave 1 of 10 (1.36). Only the sound was averaged here, not its loudness: I5 |
| R6 | **`check` cannot see what is left.** After random phase alone it called files clean that a tone still dated. Its silence is no evidence | The output must say that it cannot judge this, as `check` says of quiet hum today |
| R7 | A raspy voice sounds disguised. It is not: pitch, rhythm and choice of words stay | The guide says so beside the option |
| R8 | The result shows that it was treated, and how | Accepted, as in ADR-0013, Decision 7 |
| R9 | Tones were tried on two files for each setting, always with one tone; two tones close together, or one that comes and goes over minutes, were not tried | For the independent grill |
| R10 | Only 8 kHz was tried. At 44.1 kHz a cell of a power of two samples is 12 or 23 ms, and there are more harmonics | To be measured in the crate |

## Enforcement

Tests in the crate, each seen failing without its part, before the old noise fill is removed:

| Test | Demands |
|---|---|
| `deny_dating_quiet_hum_up_to_the_60th_harmonic` | the attack of `tests/grid_log.rs` finds nothing on harmonics 1 to 60 |
| `deny_dating_a_fast_tape_after_any_supply` | the same at 50.6 Hz |
| `deny_a_harmonic_between_the_bands_and_the_rest` | hum on any one harmonic from 1 to 60 of either grid is gone |
| `deny_a_tone_giving_the_hum_away` | R1, on ten minutes, with hum too quiet for plain `scrub`: steady, and wavering |
| `deny_one_angle_for_two_channels` | R3 |
| `deny_rumble_or_a_change_in_loudness` | at most 2 dB at 45 to 65 Hz for `--always`, and 1 dB overall |

Then again: the 60 real files, the independent reviewer's attack, and the operator's ears on a real voice.
