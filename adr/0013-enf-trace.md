# ADR-0013 — subrosa-enf: the mains-hum trace

**Status:** Proposed · **Date:** 2026-12-13 · **Self-grilled:** 2026-12-13 (5 findings below; independently grilled 2026-12-23, verdict: not ready; G1 to G7 and G9 fixed the same day, G8 reduced, G10 reduced (section below); independently reviewed 2026-12-27, verdict: changes required; the two blocking findings (X1 and X2) and the others are answered by the changes the operator approved that day, built 2026-12-27 and 28; the build independently reviewed 2026-12-28, verdict: merge after fixes, which are made (Z1 to Z6 below); seven faults from the code review of the same day fixed (C1 to C8); the operator decided Y11 (no) and Y12 (yes) the same day; operator sign-off is still owed before Accepted, per ADR-0000 rules 2 and 5)
**Supersedes:** — · **Superseded-by:** —
**Builds on:** ADR-0001 (dependency diet), ADR-0002 (code layer: one primitive, `# Preconditions`, `deny_*` tests)

## Context

Audio recorded near mains power carries the grid's hum, and the hum carries the grid's frequency wander. Forensic practice matches that wander against logged grid frequency to date a recording, detect edits and indicate the grid. The trace is in the signal, not the metadata, so `metadata-hygiene` has had nothing to offer against it.

A search on 2026-12-13 found open-source tools that *extract* ENF for authentication (for example Open ENF), but none on the privacy side that check a file for the trace before release or remove it. Subrosa's audience includes people protecting sources, and the operator has an audio-engineering background, so this is a gap the suite is unusually placed to fill.

## Decision

1. **A new crate, `code/crates/subrosa-enf`, with one dependency:** `getrandom`, already in ALLOWED-DEPS for two other crates, for the noise in Decision 8. The signal processing is hand-written: WAV parsing, a windowed-sinc decimator, a radix-2 FFT with a peak tracker and parabolic interpolation, and RBJ notch biquads run forward and backward. None of it is cryptography, so ADR-0001's preference for audited crates does not apply, and the code is small enough to read in one sitting.
   - It `serves` A3 / P1: incidental collection of a time-and-grid signal.
   - It `denies` a recoverable trace after scrubbing.
2. **`analyse` reports; `scrub` removes; the CLI verifies.**
   - The answer is `Found`, `NotFound` or `CouldNotCheck`. The last is never a pass: `check` and `scrub` both exit 4.
   - Every channel is examined alone, and so is the mix of them in which the hum stands out most: for each frequency the channels are weighed against the sound beside the harmonic (`v^H N^-1 v`, with `N` the channels' covariance there). That finds hum under sound that is not equally loud in every channel (X2). It assumes the hum and the sound keep their places: sound that moves between channels was not measured (Y6). All channels get the same notches, so no mix of them brings back hum that was found.
   - When no harmonic stands out, `analyse` searches as an attacker without a grid log would. It follows one drifting supply through all harmonics together, and through the squared sidebands 0.75k to 16 Hz from harmonics 1 to 3, and compares the result with the same search at frequencies that are no supply. A score of 6 or more is `Found`. This search can make the answer worse, never better. Under 16 s it is not made.
   - Both grids are always searched, 1 Hz either side of nominal. There is no `--grid` option, because it could only hide a trace.
   - A harmonic counts from 6 dB above its neighbourhood. Two or more of the first 20 (three, away from nominal) are hum if they agree on one supply within 0.05 Hz, unless all are multiples of 3 or more, which is the pattern of a note. One alone is hum only among the first four of a supply near nominal. Anything else that stands out is `CouldNotCheck`, and is not notched.
   - Scores are taken over the strongest stretch of about 30 s, so hum in part of a recording counts.
   - `check` exits 1 when a trace is found. `scrub` replaces the harmonics carrying it (above 3 dB) with noise (Decision 8), repeats until nothing more is found, then judges the bytes it is about to write, by the same search and by its own trace (Decision 8), and exits 3 if a trace remains.
   - Notch widths scale with the harmonic number, because the wander scales with it.
3. **Calibrated scores.** A harmonic's score compares the highest of the swept bins with the highest of an equal number of off-band bins. Max against median would read about 8 dB on pure noise, and the first design did exactly that and notched every harmonic, damaging the content around them.
4. **Fail closed.**
   - A file too short to measure gets the first three harmonics of both grids notched, and exits 4.
   - A sample that is not a finite number is refused, because filtering would spread it.
   - Over digital silence a residual stays trackable, and the CLI says so rather than calling the file clean.
   - An existing output is never overwritten, so the input can never be.
5. **Metadata goes too.** A rewrite keeps only the `fmt ` and `data` chunks and reports what it dropped, which includes `bext` origination timestamps and `LIST/INFO` names.
6. **No decoy.** There is no function to add a hum from another time or place. Planting a false ENF trace would fabricate evidence of when and where a recording was made, and could make a doctored recording pass an authenticity check. The crate removes the trace; it does not forge one.
7. **Authenticity is the reader's trade-off.** The crate docs and `skills/metadata-hygiene/references/enf-trace.md` say plainly that removing the trace also removes a way to prove the recording genuine, and advise keeping the original under the source's own protection.
8. **Each notch is filled with noise (2026-12-23, approved by the operator the same day).** A notch lowers the hum and the noise around it alike, so the hum stays readable inside it and undoing the filter brings it back (G9).
   - `scrub` notches at the 5th, 50th and 95th percentile of the tracked frequency, so the whole wander falls in the deep part. It then adds noise as loud as the sound beside the harmonic, measured by medians over frequency every 2 s, so it follows the recording as it gets louder and quieter.
   - The noise keeps how the channels relate: it is mixed along the principal axes of the sound beside the harmonic (for near-mono sound, the sum and the difference). Separate noise per channel stood out in the difference.
   - The noise comes from the operating system's secure generator, because predictable noise could be subtracted. If the generator is unavailable, `scrub` stops and writes nothing.
   - **`scrub` then attacks its own output with each trace it took out (2026-12-28).** It matches the output against that trace and against copies of it that are shifted, reversed or inverted, on every examined harmonic and in the sidebands, in every channel and in the mix. If the real trace fits best, it exits 3. So loud hum whose level was changed is refused, not cleaned (X1). Under 30 s there are too few copies to compare with: `CouldNotCheck`, exit 4.
   - Now and then the real trace fits best by chance. Steady hum was refused in 6 of 40 files of 30 s, 3 of 80 of 60 s and 0 of 40 of 120 s (`l_self.py`, `l.log`). Each run fills in new noise, so a second run usually passes. That is a reason to run it again once, not until it passes.
   - Two runs on one file give different output. This is noise, not a decoy (Decision 6): it carries no time or place.
9. **`scrub --always` replaces harmonics 1 to 20 of both 50 and 60 Hz, hum or not (1 to 10 approved by the operator on 2026-12-23, 11 to 20 on 2026-12-28).** Hum too quiet to detect can still date a file (G10), so a scrub that waits for detection cannot cover it.
   - It is an option, not the default, because it alters recordings that carry no hum.
   - It notches at 0.1 Hz below, at and above nominal, at half the usual width, because quiet hum needs less depth. It covers supplies within 0.2 Hz of nominal; see *Real files* below.
   - It stops at the 20th harmonic, 1,000 or 1,200 Hz. The replaced bands widen with each harmonic: 11 to 20 already cost 4 dB in the worst third of an octave of the median file (Y12).
   - **Where `scrub` found hum, it also replaces the other examined harmonics of that supply that the bands above do not cover (2026-12-28, approved by the operator the same day; Y5).** Clipping spreads loud hum onto them, too quiet to notice. These bands are a twentieth of the usual width, because the wander has been measured. Their loudness is measured over 2 s instead of 8, so that loud fill does not run on into a quiet part, where it would look like hum.

## Considered Options

- **Notch every harmonic up to the 20th** — rejected after testing. Constant-Q notches shaved 0.8–1.9 dB off tones 20 Hz away, and the damage added up across harmonics.
- **Narrower fixed notches** — rejected. They traded content damage against an incomplete removal at high harmonics, where the wander is widest.
- **Python in `tools/`** — rejected. The stdlib-only rule makes the sweep too slow for real recordings; the Rust crate scrubs 45 s of 44.1 kHz audio in about 3 s.
- **Adaptive cancellation (track the hum and subtract a synthesized copy)** — deferred. It is gentler on content, but it needs the tracker to be right everywhere, and a wrong track leaves a trace while appearing to work. Notches fail more visibly.

## Consequences

Easier: one command answers "does this recording carry a datable hum?", and one more removes it, with a verdict.

Harder: DSP code now needs maintaining. The crate reads WAV only, and video flicker stays out of reach.

## Security Considerations & Mitigations

1. **A trace survives (F1).** Mitigated by the search in Decision 2, the re-check of the written bytes, and exits 3 and 4. Tested by `deny_trace_survives_scrub` and `tests/cli.rs`. **Hum too quiet to stand out needs Decision 9, and survives above the 20th harmonic (G10 below).**
2. **Content damage (F2).** Only harmonics carrying hum are notched. Tested by `deny_scrub_damaging_content_outside_the_notches` (tones at 440 and 1,000 Hz within 0.5 dB) and `deny_notching_harmonics_without_hum`.
3. **False assurance on silence (F3).** Documented, and the CLI exits 3 rather than declaring the file clean.
4. **Metadata left behind (F4).** Non-audio chunks are dropped on rewrite. Tested by `deny_metadata_chunks_surviving_a_rewrite`.
5. **Dual use (F5).** Removal can also hide where a doctored recording came from. No decoy injection (Decision 6), and the authenticity trade-off is stated wherever the tool is described.

## Independent Grill 2026-12-23

**Verdict: not ready to accept.** At `71c516d`, `scrub` exited 0 on files that still carried the full trace. G1 to G7 describe that version. G1 to G7 and G9 are fixed (table below), G8 and G10 are reduced. Reproduce with `enf_attacks.py` and `enf_seeds.py` in `.fable/grill-2026-12-23/`. "Intact" means the output still correlates above 0.9 with the known hum, by an independent tracker, on synthetic audio. The control (ordinary mono hum) was scrubbed properly in 12 of 12 runs.

1. **G1 — When the hum is not detected, the grid is guessed from noise.** `scrub` takes the grid from the first analysis even when that analysis found nothing. A wrong guess notches the wrong frequencies, and the re-check then looks only at the wrong grid. Every run exited 0. The trace was intact in exactly the runs that guessed wrong, and in none with `--grid 60` given. Two ordinary recordings trigger it:
   - out-of-phase stereo, because the mono mix cancels the hum: intact in 5 of 12;
   - phone-band audio with hum only at harmonics 6, 8 and 10, because `analyse` examines four: intact in 4 of 12.
2. **G2 — Hum outside ±0.2 Hz is invisible.** A 50.6 Hz supply (a generator or a weak grid) is reported "not found", nothing useful is notched, and the trace was intact in 12 of 12, with or without `--grid`. Sources in such places are part of the audience.
3. **G3 — `check` gives a false "not found" on both G1 recordings**, whichever grid is guessed, for the same two reasons.
4. **G4 — "Could not check" is reported as "not found".** A 6 s file is shorter than the 8 s window, so no measurement is possible, yet `check` and `scrub` both exit 0. This contradicts Decision 4, "Fail closed".
5. **G5 — Hum in part of a recording is missed.** Scores are medians over the whole file. Hum in 30 s of an 80 s file read "not found", and `scrub` notched two of its three harmonics.
6. **G6 — Only one grid is scrubbed.** A file with 50 and 60 Hz hum exited 0 after the 60 Hz scrub, while `check --grid 50` on the output still found a trace.
7. **G7 — One NaN sample destroys the file.** A float WAV with a single NaN came out as 320,000 NaN samples of 320,000, with exit 0.
8. **G8 — The notches are themselves a mark (by design, not run).** Gaps at multiples of 50 or 60 Hz show that the file was scrubbed and on which grid it was made. The ADR did not say so.
9. **G9 — The trace can be partly read inside the notch (found during the fix pass, fixed by Decision 8).** A notch lowers the hum and the noise around it alike, so close to the centre the hum still stands out. The re-check compares against sound 1 to 3 Hz away and cannot see this. Median of 4 two-minute synthetic files, all of which exited 0, best of three harmonics, from `enf_undo_notch.py` (chance level is roughly 0.25):

   | Hum against noise | Before | Scrubbed | Scrubbed, filter undone |
   |---|---|---|---|
   | Loud (0.02 against 0.01 rms), 16-bit | 0.98 | 0.60 | 0.71 |
   | Quiet (0.002 against 0.01 rms), 16-bit | 0.98 | 0.25 | 0.40 |

10. **G10 — Hum too quiet to notice can still date a file (reduced by Decision 9).** The tool sees hum that stands out in 8 s windows; matching a whole recording against a grid log reaches much lower. Below that point `scrub` changes nothing and exits 0. Two-minute synthetic files, noise at 0.01 rms, four per row; the score is the true log over the best of 100 wrong ones, and unrelated logs typically score 0.8 to 1.0:

    | Hum level | Changed by `scrub` | Score after |
    |---|---|---|
    | 0.0005 | 4 of 4 | 0.73 to 0.95 |
    | 0.00025 | 0 of 4 | 1.93 to 2.37 |
    | 0.000125 | 0 of 4 | 1.62 to 2.19 |
    | 0.00006 | 0 of 4 | 1.22 to 1.55 |

    Longer recordings would expose quieter hum still. The attack was then made stronger, combining ten harmonics, and run on files with hum on ten (five files per row, medians):

    | Hum | Not scrubbed, or plain `scrub` | `scrub --always` |
    |---|---|---|
    | 0.00025 on harmonics 1 to 10 | 3.96 | 0.96 |
    | 0.000125 on harmonics 1 to 10 | 2.92 | 1.11 |
    | 0.00025 on harmonics 1 to 20 (attacker uses all 20) | 4.93 | 4.25 |

    Pure noise scores a median of 0.98 and passes 1.10 one time in ten. **What remains:** quiet hum above the 20th harmonic (the 10th until 2026-12-28), which buzzing equipment produces, still dates the file. So the warning in the docs stays.

### Fix pass 2026-12-23

Each test in `code/crates/subrosa-enf/tests/cli.rs` runs the real command and failed against `71c516d` first. "Removed" means the known hum fell by at least 40 dB.

| Finding | Fix | Test |
|---|---|---|
| G1, G3 | Every channel, mix and difference examined; both grids; 20 harmonics in `check` too | `deny_out_of_phase_stereo_hiding_the_hum`, `deny_hum_hidden_under_content_common_to_both_channels`, `deny_hum_only_in_the_phone_band_passing` |
| G2 | Supplies searched within 1 Hz of nominal | `deny_hum_from_an_off_frequency_supply_passing` |
| G4 | `CouldNotCheck`, exit 4 | `deny_calling_an_unmeasurable_clip_clean` |
| G5 | Strongest stretch scored, not the whole file | `deny_hum_in_part_of_a_recording_passing` |
| G6 | Passes repeat until nothing is found | `deny_a_second_grid_left_behind` |
| G7 | Non-finite samples refused | `deny_a_non_finite_sample_destroying_the_audio` |
| G9 | Notches follow the wander and are filled with noise (Decision 8) | `deny_a_silent_gap_where_the_hum_was` (-14 dB inside the notch without the fill), `tests/grid_log.rs` |

`tests/grid_log.rs` undoes the notch, then matches the file against the true grid log and 100 wrong ones. Median score over five files after a scrub, `12dcf20` against now: loud hum 1.17 and 0.87, restless grid 2.25 and 0.95 (before any scrub: 2.35 and 3.47). The silent-gap test guards the fill, since with the wider notches alone this attacker still failed.

Building the fill briefly made `scrub` wipe a recording and exit 0: in digital silence the tracker reported 0 Hz, which broke the filter. A real file showed it, not a fixture, and it was never merged. `deny_digital_silence_wiping_the_recording` and `deny_writing_samples_that_are_not_numbers` pin it. Afterwards 60 more of the operator's files (8 to 45 s) were scrubbed: 9 were changed, by at most 0.6 dB overall, and the other 51 kept their level. Ten minutes of 44.1 kHz stereo takes about a minute.

### `--always` pass 2026-12-23

Real stereo files showed two faults in the fill that the mono fixtures did not. Both are also in plain `scrub` at `908b552`, and are fixed here.

| Fault | Measured before the fix | Test |
|---|---|---|
| Separate noise per channel stood out in left minus right, and the tool then reported it as hum (exit 3) | 10 to 34 dB above the sound beside it in 11 of 12 real files; +30 dB in the test | `deny_noise_that_stands_out_between_channels`, `noise_keeps_how_the_channels_relate` |
| One noise level for the whole file stood out in quiet parts | +14.6 dB in the test | `deny_noise_that_stands_out_in_quiet_parts` |

The attack in `tests/grid_log.rs` now also combines all harmonics, so its scores are not comparable with the ones above, and its limit is 1.3 instead of 1.15 because more ways of attacking score higher by chance. Against a single notch without fill (the `12dcf20` design) it scores a median of 2.27 on loud hum and 3.10 on a restless grid, and fails; now it scores 0.78 and 1.01. With the fill in place, no test of that day showed that the three-point notch is needed over a single point. Since 2026-12-28 several do: with one point, five tests failed in each of two runs (`q_undo.py`, `q.log`).

`scrub --always` exited 0 on 80 of 80 hum-free noise files, half of them stereo. On music it often exits 3 or 4, as plain `scrub` does. Over 24 of the operator's files, `--always` exited 3 on 2 (19 before the channel fix), 4 on 14 and 0 on 8, and changed overall loudness by at most 2 dB. Ten minutes of 44.1 kHz stereo took 3.7 minutes and 1.6 GB of memory.

The wider search first mistook music for hum, which only real files showed. On a random 60 of the operator's own WAV files (10 to 240 s, mostly music by the notes found), `check` answered *found* on 24, most of them on notes such as B3 and G3. With the agreement rule in Decision 2 it answers *found* on 6, all near 50 or 60 Hz or twice that, *could not check* on 29 and *not found* on 25. Whether those 6 truly carry hum was not established. `deny_mistaking_music_for_hum` pins the rule. On synthetic noise, 112 of 112 files were *not found* before that rule, which only makes *found* harder to reach.


## Independent Review 2026-12-27

**Verdict: changes required.** Two findings blocked acceptance, X1 and X2. They describe `99604fb`; what became of every finding is in the table at the end of this section. Both were reproduced twice on synthetic audio, by matching the file against the true grid log and 200 wrong ones. The score is how many standard deviations the true log stands above the wrong ones; 30 hum-free files scored at most 1.49.

1. **X1: hum whose level is modulated keeps its trace.** Automatic gain control or a compressor copies the trace into sidebands beside each harmonic, outside the band Decision 8 replaces and outside the band the detector examines. With the level varying 1.5 to 8 times a second, `scrub` and `scrub --always` exited 0 on 4 of 4 files and the score was unchanged, 6.9 to 8.6 before and 6.8 to 8.6 after.
2. **X2: hum can hide in a mix that Decision 2 does not examine.** Decision 2 covers each channel, the equal mix and each channel's difference from the first. With louder sound panned unequally, the hum stands out only in a weighted difference; with three channels it can stand out only between the second and the third. `check` and plain `scrub` exited 0 on 9 of 9 files, which scored 5.6 to 7.7 afterwards. `--always` notches every channel alike, so it covers such hum on harmonics 1 to 10: the two three-channel files measured scored -1.2 and 1.0 after it. The stereo files were not scored after `--always`. "No mix of them brings the hum back" in Decision 2 therefore holds only for hum that was found.

What became of the findings, all on synthetic audio unless it says otherwise. Each test was seen to fail with its part undone, on a copy, next to an unchanged copy that passed.

| Finding | Now | Test |
|---|---|---|
| X1, modulated hum | Refused. Loud hum (0.02 and 0.005) under a gain ride: exit 3 on 20 of 20 files at 30 s and at 60 s, at 0.002 on 20 of 20. **At 0.001 it is refused in 2 of 20, and the true log still came first in 4** (`l.log`) | `deny_modulated_hum_passing_a_scrub`, `deny_a_modulated_channel_hiding_behind_a_steady_one`, `deny_one_modulated_supply_hiding_behind_a_clean_one` |
| X2, unequal mixes | Found and removed, in stereo and between the second and third channel. **Quiet hum there is found only when it is not too quiet:** at 0.00008 yes, at 0.00004 no | `deny_hum_under_unequally_panned_sound_passing`, `deny_hum_between_the_second_and_third_channel_passing`, `deny_quiet_hum_under_unequally_panned_sound_passing_check` |
| X3, exit 3 untested | Tested | the X1 tests |
| X4, wide wander | Refused by the self-check when it leaks: 5 of 20 files at 0.15 Hz rms, where the true log also came first in 5. At 0.1 Hz none of 20 was refused and none leaked | `own_trace` unit tests |
| X5, reach of `--always` | Measured again: 0.2 Hz either side of nominal, 30 dB off a steady tone there; see *Real files* | `deny_always_missing_a_supply_or_taking_too_much` |
| X6, `--harmonics` narrowed the search | Values under 20 are refused | `deny_harmonics_narrowing_the_search` |
| X7, half a file after a failed write | Written beside the output, then renamed. If the run is killed, an empty output and a `.partial` file stay, and the next run names it | `deny_a_failed_write_leaving_half_a_recording`, `deny_half_a_recording_under_the_output_name_when_killed` |
| X8, an attack test that could not fail | It now sees a leak it is given | `deny_an_attack_that_misses_modulated_hum` |
| X9, parts no test guarded | Tests added, except for a failing noise generator: it cannot be made to fail from outside, and nothing is written before the noise is made. `q_undo.py` undoes 12 parts one by one; 5 of them went unnoticed until 2026-12-28 | `deny_overwriting_an_existing_file`, `deny_noise_that_comes_out_the_same_twice`, `deny_judging_something_else_than_the_file_written`, `deny_always_missing_a_supply_or_taking_too_much` |
| X10 to X13 | `-h` counts only as the first word; the output keeps the input's permissions; a rewrite keeps 16- and 24-bit samples exactly; missing sound and samples too loud for the format are reported | `deny_a_file_named_like_an_option_passing`, `deny_opening_a_private_recording_to_others`, `deny_a_rewrite_changing_samples`, `deny_cutting_a_file_short_in_silence`, `deny_cutting_off_loud_samples_in_silence` |
| X14, loudness | The claim of "at most 2 dB" under *`--always` pass* holds for the 24 files of that day only. The review found more than 2 dB on 3 of 19 others, all with exit 4 | none |
| X15 | Wording fixed | none |

## Changes to the Decision, 2026-12-27 (approved by the operator the same day, built 2026-12-27 and 28)

This is the design as it was approved; Decisions 2, 8 and 9 above say what was built. Scripts and logs are in `.fable/grill-2026-12-27-enf/design/`. The first table is the Python prototype on synthetic audio unless it says otherwise, the second is the crate. "z" is as in the review above.

- **Decision 2, X2: weigh the channels against the sound beside each harmonic.** For each frequency, score `v^H N^-1 v`, where `v` holds the channels' values and `N` is their covariance beside the harmonic. This finds hum in any fixed mix of the channels, so it replaces the equal mix and the differences. Each channel is still examined alone.
- **Decision 2, X1 and G10: `check` also searches as an attacker would, with no grid log.** It follows one drifting line through all harmonics together, and through the squared sidebands 0.75k to 16 Hz from harmonic k, and compares the result with the same search at frequencies that are no supply. It is added to the per-harmonic check and can only make the answer worse, never better.
- **Decision 8: `scrub` attacks its own output with the trace it took out.** It matches the output against that trace and against shifted, reversed and inverted copies of it. If the real one comes first, on the harmonics or on their sidebands, `scrub` exits 3. With fewer than 12 copies, which means under about 30 s, the answer is `CouldNotCheck`, exit 4. This is done for every supply that was removed.
- **Decision 9 stays.** Hum too quiet to detect left nothing measurable in its sidebands, so `--always` needs no wider bands.
- **The replaced bands stay as they are.** Loud modulated hum is refused, not cleaned. Widening to 16 Hz either side would replace up to 64% of the sound below 1 kHz on a 50 Hz buzz. It can be added if real files are often refused.

| Measured | Result |
|---|---|
| X2 files, channels weighed (`a_white.py`) | 10 to 25 dB on 8 of 8, where the present check reads at most 1.7; threshold 6 |
| The same on 20 hum-free files, and on 24 real stereo files, at 6 supply frequencies (`d_ctrl.py`) | none above 6 dB on the first; nothing on the second that the present check did not also show |
| X1 sidebands, by distance (`b_side.py`) | up to 8 to 16 Hz for loud hum; level with the hum-free control at 0.00025 |
| Blind search on X1 files after `scrub` (`h_blind.py`) | score 17 to 54 on 12 of 12 with loud hum, or with hum at 0.005 under a gain ride; no clear answer on the other 12 |
| Blind search on quiet hum (`h_blind.py`) | 13.6 or more on 12 of 12 files the present check misses, at 0.00025 and 0.000125; 3.7 to 3.8 at 0.00006 |
| Blind search without hum (`h_blind.py`) | at most 3.1 on 20 noise files, at most 4.2 on 24 real files |
| Hum added to 12 real files, 40 dB below them (`i_ctrl.py`) | blind search above 5 on 4, the present check finds 9. Under music it is the weaker of the two |
| `scrub` judging its own output, by rank (`i_ctrl.py`, `j_short.py`) | refused 44 of 44 files made to leak and 1 of 48 with steady hum, from 30 s to 120 s, with grid wander of 3 and 30 mHz. It passed 4 of 4 with weak hum (0.005) under a compressor, where the true log scored at most 2.6 |

What the crate does differently, and measures:

| | Prototype | Crate |
|---|---|---|
| Blind search on 4 files without hum after `--always` | up to 9.0, one refused | a line must also stand out from the search itself: at most 3.8, none refused (`k.log`) |
| A steady G3 (196 Hz) | 20.8, as 60 Hz sidebands | must stand out from both sides of the sidebands: no steady tone from 34 to 211 Hz scores 4 |
| Blind search without hum, 60 files each of 16, 20, 30 and 60 s | at most 3.6 (16 s) | at most 3.9 |
| Quiet hum on 20 harmonics: 0.00025, 0.000125, 0.00006 | 13.6 or more, 13.6 or more, 3.7 to 3.8 | 65 to 86, 26 to 56, **3.1 to 4.1 (missed)** |
| Self-check: copies of the trace | every 4 s | every 1 s: steady hum refused by chance 3 of 80 instead of 9 of 80 at 60 s |
| Self-check: what it reads | the mix | the mix and every channel: a modulated channel beside a steady one 20 of 20 instead of 2 of 20 |

### Alternative tried and rejected: a random wander in playback speed

Varying the speed by 0.1 to 0.3% shifts every harmonic, sideband and channel mix alike, so it would cover X1, X2 and G10 at once. Against an attacker who does not expect it, all scores fell to the level of the hum-free control (`f_warp.py`). An attacker who does expect it still wins: following the hum through all its harmonics reads the frequency to within 24 mHz at that wander, also after `--always`, and the known statistics of the wander then let it be averaged out. On 10-minute files at 0.3% the score was still up to 4.6 (`g_adapt.py`, stopped before its last two files), and an hour needs a wander about 16 times the grid's own (`e_bound.py`). It would also bend pitch and break sync with video.

### Later: rebuild the speech instead of cleaning the recording

The operator wants this done eventually (2026-12-27). `scrub` is a denylist: it removes the traces it knows. The opposite is to keep only what makes speech intelligible and rebuild the voice from that, so hum has nothing to travel in. It would work for speech only and sound synthetic, and a voice model could still pick up hum in pauses, so this has to be measured with the attacks used here. It needs its own ADR. Nothing about it has been tested.

Reducing the bit depth of the whole file is a blind version of the same idea, and is not a fix. At 8 bits the added noise is about a quarter of the noise in the test files above, in which the blind search still finds quiet hum (calculated, not run).

### Prior work

Notching the hum and filling the gap with noise matched to the sound beside it, as Decision 8 does, was published by Chuang, Garg and Wu, [*How Secure are Power Network Signature Based Time Stamps?*](https://www.mast.umd.edu/files/paper_ENF/conf_paper2_ACMCCS12.pdf) (ACM CCS 2012). They write from the forensic side, and also show that comparing harmonics exposes a scrub that treats only one of them. A text search of the paper found no mention of resampling or speed changes.

### Grill of these changes, 2026-12-27

Made by the author of the design, so an independent review is still owed after the build.

| | Attack | Answer |
|---|---|---|
| Y1 | A short file has too few copies to rank against, and passes by default. At 20 s the prototype had none and crashed. | `CouldNotCheck` below 12 copies. Test: a 20 s leaking file must exit 4. |
| Y2 | On a grid that hardly moves, the copies look like the original, so the real trace does not come first. | Not borne out: 18 of 18 refused at 3 mHz. Kept as a test. |
| Y3 | Nothing was found, so there is no trace to test the output with. | The blind search is the only cover. What it misses stays a stated limit (G10). |
| Y4 | A second supply leaks while the first is tested. | One self-check per supply removed. It does not help when the second was never found: see Z2. |
| Y5 | Squaring works because gain is a real number. A codec, clipping or a phase effect may not behave that way. | Measured 2026-12-28 on synthetic audio (`m_distort.py`, `m.log`); codecs and phase effects were not. **Two distortions leak with exit 0.** *Clipping* at 1.5 times the rms spreads loud hum onto more harmonics, some too quiet to notice: 5 of 8 files passed and 4 of those could be dated, on harmonics 10, 13 and 14. *Halving the sample rate without a filter* folds hum on harmonics 34 to 60 to places between the harmonics: 8 of 8 files that passed could be dated. Loud hum folded below 1,200 Hz as well was refused, 4 of 4, only because three of its lines (400, 700 and 1,000 Hz) are also multiples of 50 Hz. Rounding to 8 and to 4 bits left nothing on the harmonics in 16 of 16; one file had two weak hits (1.3 and 1.4) at folded places, and one of 8 undistorted files had one (1.3), which is about chance. Both leaks are known failures in `tests/grid_log.rs`, and stated in Limits. **Clipping is fixed in `--always` only.** Replacing all 20 harmonics once hum is found left nothing on them in 8 of 8 clipped files, but costs too much sound to be the default (`n_sound.py`, `n.log`; 15 files of music and speech that were scrubbed; limit set beforehand: 1 dB more change in any third-octave band). At half width all 15 were over it, by up to 10.8 dB in the worst band. At a twentieth, which also left nothing in 8 of 8, 7 were over it, by up to 7.0 dB. So plain `scrub` stays as it was, and `--always` got the bands of a twentieth (Decision 9; `o_always.py`, `o.log`). Against an attacker who undoes those notches, 2 of 39 clipped files scored above 1.3 and neither did so again when repeated; of 30 files that were not clipped, 2 did. Next to the old `--always` the worst band changed 0.6 dB more in the median file and 5.4 dB in the worst, and as many of 28 files passed (14), though not the same ones: one with drops of 60 dB and more is now refused every time. After a sudden drop of 40 dB it is refused as often as before (6 of 24), after 60 dB perhaps more often (12 of 24 against 7). Folded hum has no fix yet. |
| Y6 | Sound that moves between channels, or reverb, gives no fixed mix to weigh. | Measured by the reviewer of 2026-12-28 on speech over quiet hum. Moving sound: plain `scrub` exited 0 on 6 files, 5 of them datable; `--always` on 6, none. Fixed panning, the control: 0 of 4. Reverb: exit 4 every time, with or without hum. |
| Y7 | The attacker reads all 20 harmonics while the self-check reads three. | Done: it reads every harmonic examined. |
| Y8 | Five more ways to say "found" raise false alarms, and a check that cries wolf is ignored. | Measured, see *Real files*. `check` calls 15 of 60 real files *found* (14 before this work). **`--always` exits 3 on 11 of 60 files in which the true log could not find the hum afterwards: false alarms, as far as this attack can tell.** |
| Y9 | The refused person has no remedy. | Exit 3 names the harmonics that failed. For speech, a high-pass above them and a new `check` may do: not measured, so it is not advised. The message names the harmonics and the likely reason. |
| Y10 | It is too slow to use: `--always` already takes 3.7 minutes for ten minutes of stereo. | Now 4.9 minutes and 1.3 GB (was 3.7 and 1.6) for ten minutes of 44.1 kHz stereo. Plain `scrub` takes 2.0 minutes, `check` 9 seconds. |

### Real files, 2026-12-28

60 WAV files of the operator's, chosen at random, up to 60 s from the middle of each, mostly music. Each was tried as it is and with steady hum added to every channel, on harmonics 1 to 10 of 50 or 60 Hz, 30 or 40 dB below the recording. Scripts: `real_sweep.py`, `real_dates.py`, `p_offset.py`; logs: `r.log`, `p.log` (scores and counts only, no names).

**Can the hum still be dated afterwards?** The true log was ranked against 100 wrong ones, as an investigator with the grid's log would. Above 1.3 is a leak. Without added hum none of the 60 files passed 1.14; with hum at -30 dB, 59 of 60 passed 1.3 before the scrub.

| Those 59 files after | Exit 0, still datable | Exit 3, still datable | Exit 4, still datable |
|---|---|---|---|
| plain `scrub` | **10 of 19** | 6 of 9 | 23 of 31 |
| `scrub --always` | **0 of 24** | 0 of 11 | 0 of 24 |
| plain `scrub`, at `54cbc42` | **11 of 19** | 4 of 6 | 27 of 34 |
| `scrub --always`, at `54cbc42` | **0 of 33** | 0 of 10 | 0 of 16 |

The last two rows are the same files after the fixes of the code review and Y12 below. Every scrub fills in new noise, so plain `scrub` moves by a file or so from run to run.

- **Exit 0 from plain `scrub` says little about a recording with hum in it.** In 7 of the 10, `check` had found the hum and `scrub` had replaced the harmonics that stood out. The others were too quiet to stand out under the music and still dated the file. The self-check cannot see this: it tries the trace it extracted, which under loud music is a poor copy of the grid's. In the other 3 nothing was found at all.
- **`--always` left none datable,** whatever its exit code. **But the hum was on harmonics 1 to 10 only, the ones it always replaces, and the attack read only those.** It says nothing about hum that goes higher: see Z3 below. Also steady hum only, and one attack.
- **`check`.** Nothing that `main` found because of added hum became *not found*.

| `check` answers | found | not found | could not check |
|---|---|---|---|
| as they are | 15 (`main` 14) | 20 | 25 |
| hum at -30 dB | 47 (41) | 3 | 10 |
| hum at -40 dB | 28 (26) | 13 | 19 |

- Of the three files that became *found* as they are, one carries hum that `main` missed (two separate minutes of it both gave 60.00 Hz), one is music with bass notes near 49 Hz, and for one it is not established. The threshold of 6.0 for the blind search stays, so it was not swept.
- **Reach of `--always` (X5).** Hum too quiet to be found, at 0 to 0.3 Hz off nominal, scored at most 1.09 afterwards on 42 of 42 files at 0.0001 and 0.97 on 35 of 35 at 0.00025, from 2.29 or more before. In 6 of those files looked at more closely, at 0.1 to 0.3 Hz, the search had found and replaced it. At 0.5 Hz it was not found and stayed in 2 of 2 files (2.41 to 2.09, 2.68 to 2.08). The bands alone take 30 dB off a tone 0.2 Hz away, 16 dB at 0.3 and 6 dB at 0.5.
- **Chance.** On hum-free, nearly mono noise `--always` exited 3 in 1 of 30 runs: the blind search took its fill for hum.

**Y11: should plain `scrub` also replace narrow bands at the other harmonics of a supply it found, as `--always` did above the tenth then?** Tried on a copy, not in the crate. It brings "exit 0 and still datable" down from 10 files to 3, the 3 in which nothing was found. It costs sound: over the mark set for Y5 (1 dB more in any third of an octave) in 7 of 17 files, median 0.9 dB, worst 5.9 dB. **Decided by the operator on 2026-12-28: no.** Plain `scrub` stays as it is, and the documents say that only `--always` is meant for hiding a date.

### Independent review of the build, 2026-12-28

A fresh reviewer attacked the branch at `3d30215` with an attack of their own: the true log against 200 wrong ones, on harmonics 1 to 20 singly and together, over 10 s, 30 s and the whole file. All audio was synthetic noise or computer speech. **Verdict: merge after fixes.** Scripts and logs: `.fable/grill-2026-12-27-enf/review/`.

| Finding | Now |
|---|---|
| **Z1: `--always` took two supplies less than 0.2 Hz apart for one,** so neither got all its narrow bands. Exit 0 and datable on 9 of 11 files | **Fixed.** A supply is skipped only where another's bands really cover it. After the fix 0 of 11 (`dedupe_fixed.log`). Test: `deny_always_taking_two_supplies_for_one`, 0.7 dB taken off before, over 25 after |
| **Z2: a loud supply hides a quiet one.** Loud 60.15 Hz beside quiet 60.00 Hz on 20 harmonics: `--always` exits 0 and 10 of 10 are datable (the same quiet hum alone: 5 of 10). Loud 50 Hz beside quiet 60 Hz: 4 of 8. Two sentences in the documents said this could not happen | **Fixed on 2026-12-28 by Y12** up to the 20th harmonic, for supplies within 0.2 Hz of nominal: 0 of 10 and 0 of 7 |
| **Z3: the 0 of 24 above could not have seen the main leak left.** Speech with hum on 20 harmonics, `--always`: at -30 and -35 dB none of 19 passed files is datable; at -40 dB 10 of 10 exit 0 and 5 are datable, the 5 in which nothing was found | **Fixed on 2026-12-28 by Y12** up to the 20th harmonic: at -40 dB 0 of 10 |
| Z4: plain `scrub` leaks when sound moves between the channels | Stated, see Y6 |
| Z5: 300 Hz is a harmonic of both grids, and quiet hum there was once taken for 60 Hz instead of 50: exit 0 and datable in 1 of 67 files | Limit stated |
| Z6: a second `data` chunk replaced the first in silence; chunk names were printed raw and could steer the terminal | Fixed: refused, and escaped. Tests: `deny_leaving_out_a_second_stretch_of_sound`, `deny_a_chunk_name_steering_the_terminal` |

Also noted: the tests that attack distorted and loud files judge by the median of five, so they pass with two leaking; a refused output that is scrubbed again can pass (1 of 16), which is why the user document says to scrub the original.

Tried without finding a leak after `--always`: AAC at 24 kbit/s (0 of 15; plain `scrub` 1 of 14), 28 to 35 s files, ten-minute files with loud hum, modulated hum. Not tried: music, MP3 and phone codecs, other sample rates than 4, 8 and 16 kHz.

**Y12: should `--always` also cover harmonics 11 to 20 of both grids when nothing is found there?** It would close Z2 and Z3 as far as the 20th harmonic. The wander is not known then, so the bands must be wide. Tried on a copy at half the usual width, it goes over the mark for sound in 18 of 18 files: the worst third of an octave changes 4.0 dB more than with `--always` as built in the median file, 7.6 dB at most (`r.log`). **Decided by the operator on 2026-12-28: yes.** Built in `54cbc42`. The same attack on the result (`review/y12_attack.log`), files still datable of those that exit 0:

| `scrub --always` on speech with quiet hum on harmonics 1 to 20 | Before | Now |
|---|---|---|
| 40 dB below the speech | 5 of 10 | 0 of 10 |
| 35 dB below | 0 of 10 | 1 of 8 |
| 38 dB below, beside loud 60.15 Hz | 10 of 10 | 0 of 10 |
| 38 dB below, beside loud 50 Hz | 4 of 8 | 0 of 7 |

The one file at 35 dB scored 1.34, on one harmonic. Scrubbed ten more times it scored at most 1.15, against 1.08 with no hum in it (`again.py`), so it is probably chance: every scrub fills in new noise, and the attack takes the best of many tries. That is not proof.

The noise in these bands follows the sound in steps of 2 s, as in the narrow ones. With 8 s it stood 9 dB above the sound beside it after a sudden drop of 40 dB, now 1 to 2 dB (`deny_always_carrying_loud_noise_into_a_quiet_part`).

### Code review of the branch, 2026-12-28

`/code-review high` at `5cdabba` reported eight faults. Each got a test on the unchanged code before anything was fixed. Seven were real and are fixed in `36a54b7`, each with a test seen failing first; one did not happen as described.

| Finding | Before | Test |
|---|---|---|
| **C1: `--always` left harmonics 1 to 10 of a supply far from nominal,** such as a generator at 50.6 Hz, when they had not stood out. The fixed bands do not reach that far | 4.5 dB taken off harmonic 4, now over 25 | `deny_always_leaving_low_harmonics_of_a_supply_far_from_nominal` |
| **C3: gaps between the narrow bands** of a supply that moved far: three notches, however wide the range | 12 dB with a range of 0.05 Hz either side, now over 25 | `deny_always_leaving_gaps_in_the_range_a_supply_moved_in` |
| C2: `--harmonics 58` or more could crash the self-check, before the file was written | index out of bounds | `deny_failing_on_high_harmonics` |
| C4: the library's `scrub` crashed when fewer than 20 harmonics were asked for | index out of bounds | `deny_replacing_harmonics_above_the_highest_asked_for` |
| C5: at some phases of the hum the channel mix was mostly noise | 0.66 along the right mix at one phase of twelve, at least 0.996 at the others; now over 0.95 at all | `deny_the_mix_depending_on_the_phase_of_the_hum` |
| C6: with `--harmonics` above 20 the search through all harmonics together stopped at the 20th, but the report named the higher number | hum on 21 to 40 not found | `deny_missing_quiet_hum_on_the_higher_harmonics_asked_for` |
| C8: the written file took the input's mode and ignored the umask | 0777 under umask 077, now 0600 | `deny_opening_a_scrubbed_file_to_more_than_the_umask_allows` |

**C7, not seen as described:** a soft note was said to steer the search to the wrong channel mix. On stereo with quiet hum under unequally panned sound, with a note at seven levels and three pannings, `check` missed none of 105 files (`review/note_mix.py`, `note_mix.log`). Varied: level and panning of the note. Not varied: its pitch, more channels, real music. A related case did happen: with the sound below 330 Hz panned differently from the rest, it missed the hum in 1 of 5. One mix for all harmonics cannot uncover both. **Not fixed**, and stated as a limit.

The numbers under *Real files* and in Z1 to Z6 were measured before these fixes and before Y12, unless a line says otherwise.

### What `--always` costs a voice, 2026-12-28

Until now the cost was given in dB per third of an octave. That did not show the main part of it: the noise in the replaced bands changes its loudness only every 2 s, so it fills the gaps between words and syllables. Measured as an intelligibility score (ESTOI, 1 is untouched) on 10 minutes of computer speech without hum (`review/speech_cost.py`, `speech_cost.log`):

| | Median |
|---|---|
| plain `scrub` | 1.00 |
| `--always` with harmonics 1 to 10 (`f1dde47`) | 0.73 |
| `--always` with harmonics 1 to 20 (`54cbc42`) | 0.63 |
| steady noise 10 dB below the voice | 0.67 |
| steady noise 5 dB below the voice | 0.54 |

The operator decided Y12 before this was measured, and was told afterwards. Computer speech has nearly silent gaps, where such noise shows most. Recorded speech in a room was not measured.

## Enforcement

`code/crates/subrosa-enf/src/lib.rs`, module `tests`, run by `cargo test --workspace` in CI:

| Test | What it checks |
|---|---|
| `finds_and_extracts_the_trace` | Extracted trace correlates with the true wander above 0.9 |
| `deny_trace_survives_scrub` | Not detected after a scrub, and the track's correlation is below 0.5 |
| `deny_detection_without_mains` | No false positive on a recording without hum |
| `deny_scrub_damaging_content_outside_the_notches` | Tones at 440 and 1,000 Hz within 0.5 dB |
| `deny_notching_harmonics_without_hum` | Exactly harmonics 1 to 3 notched when only they carry hum; none on a clean file |
| `picks_the_right_grid` | A 50 Hz hum is identified as 50 Hz |
| `deny_metadata_chunks_surviving_a_rewrite` | `LIST` and `bext` are dropped |
| `float_and_24_bit_round_trip` | Encodings survive a rewrite |

These are 8 of the 28 unit tests. The command itself is tested in `tests/cli.rs` (42 tests) and `tests/grid_log.rs` (9 tests that attack the output with a grid log, two of which record known leaks; and see Y5).

Also: `tools/validate.py` checks the crate's citations, its `deny_*` test and its declarations, and `cargo clippy -D warnings` must pass.

## Dogfood (2026-12-13, the version before the fix pass)

A synthetic 45 s, 44.1 kHz, 16-bit recording: speech-like tones, noise, and a 12-harmonic 60 Hz buzz with a wander of about 21 mHz.

- `check`: trace found (17.9 dB at 60 Hz, 10.5 dB at 120 Hz).
- `scrub`: notched harmonics 1–3, 5 and 7–11. On re-check, every notched harmonic read −31 dB or lower, and the unnotched ones sat at noise level (−2.7 to +0.5 dB). Verdict: clean, in 3.0 s.
- A second `scrub` to the same output was refused.

## Output Schema Impact

None to the taxonomy schema. The crate's `[package.metadata.subrosa]` declaration appears in `scope`, the export and the floor page, as for the other crates.
