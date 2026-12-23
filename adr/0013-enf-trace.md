# ADR-0013 — subrosa-enf: the mains-hum trace

**Status:** Proposed · **Date:** 2026-12-13 · **Self-grilled:** 2026-12-13 (5 findings below; independently grilled 2026-12-23, verdict: not ready (section below); a fix pass and operator sign-off are still owed before Accepted, per ADR-0000 rules 2 and 5)
**Supersedes:** — · **Superseded-by:** —
**Builds on:** ADR-0001 (no dependencies), ADR-0002 (code layer: one primitive, `# Preconditions`, `deny_*` tests)

## Context

Audio recorded near mains power carries the grid's hum, and the hum carries the grid's frequency wander. Forensic practice matches that wander against logged grid frequency to date a recording, detect edits and indicate the grid. The trace is in the signal, not the metadata, so `metadata-hygiene` has had nothing to offer against it.

A search on 2026-12-13 found open-source tools that *extract* ENF for authentication (for example Open ENF), but none on the privacy side that check a file for the trace before release or remove it. Subrosa's audience includes people protecting sources, and the operator has an audio-engineering background, so this is a gap the suite is unusually placed to fill.

## Decision

1. **A new crate, `code/crates/subrosa-enf`, with no dependencies.** Everything is hand-written: WAV parsing, a windowed-sinc decimator, a Goertzel sweep tracker with parabolic interpolation, and RBJ notch biquads run forward and backward. None of it is cryptography, so ADR-0001's preference for audited crates does not apply, and the code is small enough to read in one sitting.
   - It `serves` A3 / P1: incidental collection of a time-and-grid signal.
   - It `denies` a recoverable trace after scrubbing.
2. **`analyse` reports; `scrub` removes; the CLI verifies.**
   - `check` exits 1 when a trace is found.
   - `scrub` notches only harmonics measured as carrying hum (above 1 dB, where pure noise reads about −1.5 dB), up to the 20th. It then re-checks every examined harmonic at a 6 dB bar and exits 3 if anything remains.
   - Notch widths scale with the harmonic number, because the wander scales with it.
3. **Calibrated scores.** A harmonic's score compares the highest of the swept bins with the highest of an equal number of off-band bins. Max against median would read about 8 dB on pure noise, and the first design did exactly that and notched every harmonic, damaging the content around them.
4. **Fail closed.**
   - A file too short to measure gets its first three harmonics notched anyway.
   - Over digital silence a residual stays trackable, and the CLI says so rather than calling the file clean.
   - An existing output is never overwritten, so the input can never be.
5. **Metadata goes too.** A rewrite keeps only the `fmt ` and `data` chunks and reports what it dropped, which includes `bext` origination timestamps and `LIST/INFO` names.
6. **No decoy.** There is no function to add a hum from another time or place. Planting a false ENF trace would fabricate evidence of when and where a recording was made, and could make a doctored recording pass an authenticity check. The crate removes the trace; it does not forge one.
7. **Authenticity is the reader's trade-off.** The crate docs and `skills/metadata-hygiene/references/enf-trace.md` say plainly that removing the trace also removes a way to prove the recording genuine, and advise keeping the original under the source's own protection.

## Considered Options

- **Notch every harmonic up to the 20th** — rejected after testing. Constant-Q notches shaved 0.8–1.9 dB off tones 20 Hz away, and the damage added up across harmonics.
- **Narrower fixed notches** — rejected. They traded content damage against an incomplete removal at high harmonics, where the wander is widest.
- **Python in `tools/`** — rejected. The stdlib-only rule makes the sweep too slow for real recordings; the Rust crate scrubs 45 s of 44.1 kHz audio in about 3 s.
- **Adaptive cancellation (track the hum and subtract a synthesized copy)** — deferred. It is gentler on content, but it needs the tracker to be right everywhere, and a wrong track leaves a trace while appearing to work. Notches fail more visibly.

## Consequences

Easier: one command answers "does this recording carry a datable hum?", and one more removes it, with a verdict.

Harder: DSP code now needs maintaining. The crate reads WAV only, and video flicker stays out of reach.

## Security Considerations & Mitigations

1. **A trace survives (F1).** Mitigated by the presence scan up to the 20th harmonic, the strict re-check, and exit 3. Tested by `deny_trace_survives_scrub`.
2. **Content damage (F2).** Only harmonics carrying hum are notched. Tested by `deny_scrub_damaging_content_outside_the_notches` (tones at 440 and 1,000 Hz within 0.5 dB) and `deny_notching_harmonics_without_hum`.
3. **False assurance on silence (F3).** Documented, and the CLI exits 3 rather than declaring the file clean.
4. **Metadata left behind (F4).** Non-audio chunks are dropped on rewrite. Tested by `deny_metadata_chunks_surviving_a_rewrite`.
5. **Dual use (F5).** Removal can also hide where a doctored recording came from. No decoy injection (Decision 6), and the authenticity trade-off is stated wherever the tool is described.

## Independent Grill 2026-12-23

**Verdict: not ready to accept, and the tool should not be relied on until G1 to G4 are fixed.** `scrub` exits 0 on files that still carry the full trace. Findings only, no fixes (the grill and the fix are separate passes). Reproduce with `enf_attacks.py` and `enf_seeds.py` in `.fable/grill-2026-12-23/`. "Intact" means the output still correlates above 0.9 with the known hum, by an independent tracker, on synthetic audio. The control (ordinary mono hum) was scrubbed properly in 12 of 12 runs.

1. **G1 — When the hum is not detected, the grid is guessed from noise.** `scrub` takes the grid from the first analysis even when that analysis found nothing. A wrong guess notches the wrong frequencies, and the re-check then looks only at the wrong grid. Every run exited 0. The trace was intact in exactly the runs that guessed wrong, and in none with `--grid 60` given. Two ordinary recordings trigger it:
   - out-of-phase stereo, because the mono mix cancels the hum: intact in 5 of 12;
   - phone-band audio with hum only at harmonics 6, 8 and 10, because `analyse` examines four: intact in 4 of 12.
2. **G2 — Hum outside ±0.2 Hz is invisible.** A 50.6 Hz supply (a generator or a weak grid) is reported "not found", nothing useful is notched, and the trace was intact in 12 of 12, with or without `--grid`. Sources in such places are part of the audience.
3. **G3 — `check` gives a false "not found" on both G1 recordings**, whichever grid is guessed, for the same two reasons.
4. **G4 — "Could not check" is reported as "not found".** A 6 s file is shorter than the 8 s window, so no measurement is possible, yet `check` and `scrub` both exit 0. This contradicts Decision 4, "Fail closed".
5. **G5 — Hum in part of a recording is missed.** Scores are medians over the whole file. Hum in 30 s of an 80 s file read "not found", and `scrub` notched two of its three harmonics.
6. **G6 — Only one grid is scrubbed.** A file with 50 and 60 Hz hum exited 0 after the 60 Hz scrub, while `check --grid 50` on the output still found a trace.
7. **G7 — One NaN sample destroys the file.** A float WAV with a single NaN came out as 320,000 NaN samples of 320,000, with exit 0.
8. **G8 — The notches are themselves a mark (by design, not run).** Gaps at multiples of 50 or 60 Hz show that the file was scrubbed and on which grid it was made. The ADR does not say so.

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

Also: `tools/validate.py` checks the crate's citations, its `deny_*` test and its declarations, and `cargo clippy -D warnings` must pass.

## Dogfood (2026-12-13)

A synthetic 45 s, 44.1 kHz, 16-bit recording: speech-like tones, noise, and a 12-harmonic 60 Hz buzz with a wander of about 21 mHz.

- `check`: trace found (17.9 dB at 60 Hz, 10.5 dB at 120 Hz).
- `scrub`: notched harmonics 1–3, 5 and 7–11. On re-check, every notched harmonic read −31 dB or lower, and the unnotched ones sat at noise level (−2.7 to +0.5 dB). Verdict: clean, in 3.0 s.
- A second `scrub` to the same output was refused.

## Output Schema Impact

None to the taxonomy schema. The crate's `[package.metadata.subrosa]` declaration appears in `scope`, the export and the floor page, as for the other crates.
