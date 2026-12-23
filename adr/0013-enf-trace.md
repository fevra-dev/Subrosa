# ADR-0013 — subrosa-enf: the mains-hum trace

**Status:** Proposed · **Date:** 2026-12-13 · **Self-grilled:** 2026-12-13 (5 findings below; independently grilled 2026-12-23, verdict: not ready; G1 to G7 and G9 fixed the same day, G8 reduced, G10 open (section below); a decision on G10 and operator sign-off are still owed before Accepted, per ADR-0000 rules 2 and 5)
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
   - Every channel is examined, and so are their mix and each channel's difference from the first. All channels get the same notches, so no mix of them brings the hum back.
   - Both grids are always searched, 1 Hz either side of nominal. There is no `--grid` option, because it could only hide a trace.
   - A harmonic counts from 6 dB above its neighbourhood. Two or more of the first 20 (three, away from nominal) are hum if they agree on one supply within 0.05 Hz, unless all are multiples of 3 or more, which is the pattern of a note. One alone is hum only among the first four of a supply near nominal. Anything else that stands out is `CouldNotCheck`, and is not notched.
   - Scores are taken over the strongest stretch of about 30 s, so hum in part of a recording counts.
   - `check` exits 1 when a trace is found. `scrub` replaces the harmonics carrying it (above 3 dB) with noise (Decision 8), repeats until nothing more is found, then judges the bytes it is about to write and exits 3 if a trace remains.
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
   - `scrub` notches at the 5th, 50th and 95th percentile of the tracked frequency, so the whole wander falls in the deep part. It then adds noise as loud as the sound beside the harmonic, measured by medians over time and frequency.
   - The noise comes from the operating system's secure generator, because predictable noise could be subtracted. If the generator is unavailable, `scrub` stops and writes nothing.
   - Two runs on one file give different output. This is noise, not a decoy (Decision 6): it carries no time or place.

## Considered Options

- **Notch every harmonic up to the 20th** — rejected after testing. Constant-Q notches shaved 0.8–1.9 dB off tones 20 Hz away, and the damage added up across harmonics.
- **Narrower fixed notches** — rejected. They traded content damage against an incomplete removal at high harmonics, where the wander is widest.
- **Python in `tools/`** — rejected. The stdlib-only rule makes the sweep too slow for real recordings; the Rust crate scrubs 45 s of 44.1 kHz audio in about 3 s.
- **Adaptive cancellation (track the hum and subtract a synthesized copy)** — deferred. It is gentler on content, but it needs the tracker to be right everywhere, and a wrong track leaves a trace while appearing to work. Notches fail more visibly.

## Consequences

Easier: one command answers "does this recording carry a datable hum?", and one more removes it, with a verdict.

Harder: DSP code now needs maintaining. The crate reads WAV only, and video flicker stays out of reach.

## Security Considerations & Mitigations

1. **A trace survives (F1).** Mitigated by the search in Decision 2, the re-check of the written bytes, and exits 3 and 4. Tested by `deny_trace_survives_scrub` and `tests/cli.rs`. **Still open for hum too quiet to stand out (G10 below).**
2. **Content damage (F2).** Only harmonics carrying hum are notched. Tested by `deny_scrub_damaging_content_outside_the_notches` (tones at 440 and 1,000 Hz within 0.5 dB) and `deny_notching_harmonics_without_hum`.
3. **False assurance on silence (F3).** Documented, and the CLI exits 3 rather than declaring the file clean.
4. **Metadata left behind (F4).** Non-audio chunks are dropped on rewrite. Tested by `deny_metadata_chunks_surviving_a_rewrite`.
5. **Dual use (F5).** Removal can also hide where a doctored recording came from. No decoy injection (Decision 6), and the authenticity trade-off is stated wherever the tool is described.

## Independent Grill 2026-12-23

**Verdict: not ready to accept.** At `71c516d`, `scrub` exited 0 on files that still carried the full trace. G1 to G7 describe that version. G1 to G7 and G9 are fixed (table below), G8 is reduced, and G10 is open. Reproduce with `enf_attacks.py` and `enf_seeds.py` in `.fable/grill-2026-12-23/`. "Intact" means the output still correlates above 0.9 with the known hum, by an independent tracker, on synthetic audio. The control (ordinary mono hum) was scrubbed properly in 12 of 12 runs.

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

10. **G10 — Hum too quiet to notice can still date a file (open).** The tool sees hum that stands out in 8 s windows; matching a whole recording against a grid log reaches much lower. Below that point `scrub` changes nothing and exits 0. Two-minute synthetic files, noise at 0.01 rms, four per row; the score is the true log over the best of 100 wrong ones, and unrelated logs typically score 0.8 to 1.0:

    | Hum level | Changed by `scrub` | Score after |
    |---|---|---|
    | 0.0005 | 4 of 4 | 0.73 to 0.95 |
    | 0.00025 | 0 of 4 | 1.93 to 2.37 |
    | 0.000125 | 0 of 4 | 1.62 to 2.19 |
    | 0.00006 | 0 of 4 | 1.22 to 1.55 |

    Longer recordings would expose quieter hum still. The candidate fix is an option that replaces the lowest harmonics of both grids in every file, found or not. It alters recordings that carry no hum, so it waits for the operator.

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

`tests/grid_log.rs` undoes the notch, then matches the file against the true grid log and 100 wrong ones. Median score over five files after a scrub, `12dcf20` against now: loud hum 1.17 and 0.87, restless grid 2.25 and 0.95 (before any scrub: 2.35 and 3.47). It guards the wider notches; the silent-gap test guards the fill, since without the fill this attacker still failed.

Building the fill briefly made `scrub` wipe a recording and exit 0: in digital silence the tracker reported 0 Hz, which broke the filter. A real file showed it, not a fixture, and it was never merged. `deny_digital_silence_wiping_the_recording` and `deny_writing_samples_that_are_not_numbers` pin it. Afterwards 60 more of the operator's files (8 to 45 s) were scrubbed: 9 were changed, by at most 0.6 dB overall, and the other 51 kept their level. Ten minutes of 44.1 kHz stereo takes about a minute.

The wider search first mistook music for hum, which only real files showed. On a random 60 of the operator's own WAV files (10 to 240 s, mostly music by the notes found), `check` answered *found* on 24, most of them on notes such as B3 and G3. With the agreement rule in Decision 2 it answers *found* on 6, all near 50 or 60 Hz or twice that, *could not check* on 29 and *not found* on 25. Whether those 6 truly carry hum was not established. `deny_mistaking_music_for_hum` pins the rule. On synthetic noise, 112 of 112 files were *not found* before that rule, which only makes *found* harder to reach.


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

The command itself is tested in `tests/cli.rs` (13 tests) and `tests/grid_log.rs` (3 tests; see *Fix pass 2026-12-23*).

Also: `tools/validate.py` checks the crate's citations, its `deny_*` test and its declarations, and `cargo clippy -D warnings` must pass.

## Dogfood (2026-12-13, the version before the fix pass)

A synthetic 45 s, 44.1 kHz, 16-bit recording: speech-like tones, noise, and a 12-harmonic 60 Hz buzz with a wander of about 21 mHz.

- `check`: trace found (17.9 dB at 60 Hz, 10.5 dB at 120 Hz).
- `scrub`: notched harmonics 1–3, 5 and 7–11. On re-check, every notched harmonic read −31 dB or lower, and the unnotched ones sat at noise level (−2.7 to +0.5 dB). Verdict: clean, in 3.0 s.
- A second `scrub` to the same output was refused.

## Output Schema Impact

None to the taxonomy schema. The crate's `[package.metadata.subrosa]` declaration appears in `scope`, the export and the floor page, as for the other crates.
