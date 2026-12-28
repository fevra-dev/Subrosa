# subrosa-enf: detect and refuse, implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans, inline, one task at a time (operator's rule). Opus, high effort.

**Goal:** `scrub` never exits 0 on X1 or X2 files, and `check` finds quiet and modulated hum that it misses today.

**Architecture:** Three additions to the crate. The per-harmonic check weighs the channels against the sound beside each harmonic. A blind search follows one drifting line through all harmonics, and through the squared sidebands. `scrub` keeps the trace it removed and tries it against its own output. Verdicts combine to the worst one.

**Tech stack:** Rust, no new dependency (ADR-0001). Prototypes to port: numpy, in `.fable/grill-2026-12-27-enf/design/`.

**Spec:** `adr/0013-enf-trace.md`, section "Changes to the Decision, 2026-12-27", approved that day. Where this plan and the ADR differ, the ADR wins.

## Global constraints

- Only `getrandom` as a dependency. `#![forbid(unsafe_code)]`. `cargo +stable clippy --workspace --all-targets -- -D warnings` passes.
- A new search can only make the answer worse. Order: `Found`, then `CouldNotCheck`, then `NotFound`.
- Exit codes keep their meaning: 0, 1 (`check`), 2, 3 (`scrub`, trace remains), 4 (could not check).
- No file names or audio from the operator's machine in the repo, a log or a commit. Report counts only.
- Each test is seen failing without its fix, on a copy, with an unchanged copy passing.
- One `CARGO_TARGET_DIR`. Delete its `tmp` fixtures after a run (216 MB; 2.2 GB free on 2026-12-27).

## Review focus

Each is pinned by a test in the task named.

1. One silent channel, or two identical ones: the covariance is singular. Expected: the same verdict as the file in mono (Task 1).
2. Music without hum: must not become `Found` through the new searches (Task 2).
3. A 20 s file: too few copies to rank against. Expected: exit 4, never 0 (Task 3).
4. Two supplies in one file, only one of them modulated: exit 3 (Task 3).
5. Hum that was clipped, bitcrushed or downsampled without a filter: exit 0 only if the true log cannot date the output (Task 4).

## Files

- `src/lib.rs`: `analyse`, `scrub`, `Report`, `Notched`. Loses the equal mix and the differences from the per-harmonic check.
- `src/weigh.rs` (new): covariance beside a harmonic, weighed power, the mix it implies.
- `src/blind.rs` (new): the search without a log.
- `src/own_trace.rs` (new): reading the removed trace, its altered copies, the ranking.
- `src/main.rs`: combining verdicts, messages. `tests/cli.rs`, `tests/grid_log.rs`: tests.

All paths are under `code/crates/subrosa-enf/`.

---

### Task 0: grill. Done 2026-12-27, Y1 to Y10 in the ADR.

### Task 1: weigh the channels (X2)

**Produces:** `weigh::Weighed { power: Vec<f64>, mix: Vec<f64> }` for one window and harmonic; `Report.mix: Vec<f64>`, one real weight per channel, unit length, for the signal the trace was strongest in. Tasks 2 and 3 use `Report.mix`.

- [ ] **Test**, `tests/cli.rs`. The common sound is 0.05, separate noise 0.001, hum 0.0003 on harmonics 1 to 3, 60 s, `Float32`:
  - `deny_hum_under_unequally_panned_sound_passing`: left `C + h + e1`, right `0.5 C + h + e2`. `check` exits 1. After `scrub`, `stands_out(left - 2 right, 50.0, k) < 3.0` for k in 1..=3.
  - `deny_hum_between_the_second_and_third_channel_passing`: `A + e1`, `C + h + e2`, `C - h + e3`, measured in channel 2 minus channel 3.
  - `a_silent_or_doubled_channel_changes_nothing`: noise at 0.01 rms with and without hum at 0.002, as mono, as `[x, zeros]` and as `[x, x]`. Same exit code for all three.
- [ ] Run `cargo +stable test -p subrosa-enf --test cli`. Expected: the first two fail with `check` exiting 0.
- [ ] **Implement** `v^H N^-1 v`. `N` is averaged over the bins `neighbourhood(k)` covers and over the window and 4 either side, plus `1e-9 * trace/n + 1e-30` on the diagonal. Port of `scores(white=True)` in `a_white.py`. Hold 9 windows of spectra in a ring, not the file: ten minutes of stereo would need about 630 MB. Feed the result to the existing `peak`. `mix` is the real part of `N^-1 v` at the peak, averaged over the strongest stretch after aligning signs. The per-harmonic check examines each channel plus this.
- [ ] Run the crate's tests. Expected: all pass. The prototype read 10 to 25 dB on these files; a reading under 8 dB means the port is wrong.
- [ ] Commit.

### Task 2: the blind search (X1 in `check`, G10)

**Produces:** `blind::search(x: &[f32], rate: u32) -> Option<Blind>`, `None` when the audio is too short; `Blind { harmonics: [f64; 2], sidebands: [f64; 2], track: Vec<f64> }`, scores for 50 and 60 Hz. `Report.evidence: Option<Evidence>`, with `enum Evidence { Harmonics, Drift, Sidebands }`.

- [ ] **Test**, `tests/cli.rs`:
  - `deny_quiet_hum_on_many_harmonics_passing_check`: noise 0.01 rms, hum 0.000125 on harmonics 1 to 20, 120 s. `check` exits 1.
  - `deny_sidebands_left_by_a_notch_passing_check`: hum 0.02 on 1 to 3, the whole signal times `ride(t)`, then each harmonic notched in the fixture so the carrier is gone. `check` exits 1 and the text names sidebands. `ride` is `exp(0.35 * s / rms(s))`, `s` the sum of sines at 1.7, 2.9, 4.3, 5.9 and 7.6 Hz.
  - `a_ride_without_hum_passes`: the same ride on noise alone. Exit 0.
  - Extend `deny_mistaking_music_for_hum`: its files must not become `Found`.
- [ ] Run. Expected: the first two fail with exit 0.
- [ ] **Implement** as a port of `comb`, `side` and `path` in `h_blind.py`, with its values: 8 s windows every 2 s; 0.3 Hz either side of nominal in 0.005 Hz steps; a step cost of `|df| / 0.03`; `ln(1 + P / median)` summed over harmonics and divided by the root of their number; sidebands from 0.75k to 16 Hz, squared, on harmonics 1 to 3; the 12 comparison frequencies in `DEC`. Score is the distance from their mean in their standard deviations. `Found` from **6.0**: 13.6 was the lowest hit and 4.2 the highest on a file without hum. Run it on each channel and on `Report.mix`.
- [ ] `scrub` on `Evidence::Drift` replaces the harmonics whose level along `track` is more than 3 standard deviations above their level along the comparison frequencies. On `Evidence::Sidebands` there is nothing to replace: it stops, and the re-check gives exit 3.
- [ ] Run the crate's tests. Update the comment on `FAINT` in `grid_log.rs`, which says plain `scrub` leaves such files alone.
- [ ] Commit.

### Task 3: `scrub` tries the removed trace on its output (X1, X4, and X3's repeated detector)

**Produces:** `Notched.trace: own_trace::Trace`; `pub fn still_readable(channels: &[Vec<f32>], rate: u32, removed: &Notched, s: &Settings) -> Verdict`.

- [ ] **Test**, `tests/cli.rs`, all with `const TRACE_REMAINS: i32 = 3`:
  - `deny_modulated_hum_passing_a_scrub`: hum 0.02 and 0.005 on 1 to 3 under `ride`, 60 s, plain and `--always`. Exit 3.
  - `deny_one_modulated_supply_hiding_behind_a_clean_one`: 50 Hz steady plus 60 Hz under `ride`. Exit 3.
  - `deny_a_clip_too_short_to_judge_passing`: steady hum 0.02, 20 s. Exit 4, and the text says it is too short to test the result. The same clip under `ride`: not 0.
  - `steady_hum_still_passes`: 60 s, ten seeds, at least 9 exit 0.
- [ ] Run. Expected: the first two and the 20 s case fail with exit 0.
- [ ] **Implement** as a port of `own_logs` in `c_lib.py`, with `coherent_scores` in `enflib.py` and `shell` in `b_side.py`. Read the trace before the notch, from the strongest harmonic of `Report.mix`: 0.5k + 0.5 Hz either side, unwrapped phase, 2 s Hann smoothing, clipped at 0.6 Hz. Copies: shifted by 10 s and up in 4 s steps, plain, reversed, inverted and both. Two statistics: on the harmonics, in 10 s stretches; on the sidebands, 1 to 16 Hz, squared, in stretches of `min(10, length / 4)` s. Compute each over the harmonics replaced, and again over all harmonics examined (Y7). First place in any of the four is `Found`. Fewer than 12 copies is `CouldNotCheck`.
- [ ] `main.rs` calls it once per `Notched`, on the decoded bytes, and takes the worst verdict. The message for exit 3 names the harmonics and says the level of the hum was probably being changed. It gives no remedy that has not been measured (Y9).
- [ ] Existing fixtures under 30 s that expect exit 0 after a scrub: lengthen them to 60 s. Do not relax the assertion.
- [ ] Run, then commit.

### Task 4: distorted hum, and an attack test that can fail (Y5, X8)

- [ ] **Test**, `tests/grid_log.rs`: `deny_dating_a_distorted_file_that_passed`. Hum 0.02 on 1 to 3, seeds 1 to 5, each changed one way: clipped at 1.5 times its rms; rounded to 8 bits; rounded to 4 bits; every second sample kept, no filter, written at 4000 Hz. For each output that exits 0, `advantage` stays under 1.3, also at the folded frequencies `4000 - 60k` for the last.
- [ ] Add a leaking control: the same attack on an X1 output must exceed 1.3, using the sideband statistic. It shows the attack can see such a leak.
- [ ] If a distortion leaks with exit 0, stop. Add it to Limits in `enf-trace.md` and to Y5 in the ADR, mark that case as a known failure in the test, and tell the operator.
- [ ] Commit.

### Task 5: real files, time and memory (Y8, Y10)

- [ ] Write `design/real_sweep.py`: 60 random WAV files of 30 s and over from the operator's folders, read only, printing counts. For `main` and for this branch: exit codes of `check` and `scrub`, and which evidence led to `Found`. Repeat with hum added 30 and 40 dB below each file, as the control.
- [ ] Pass: no file moves from 0 to `Found` without its evidence being looked at, and no control found on `main` is missed on the branch. If the 6.0 threshold has to move, sweep it from 4 to 10 and record the table in the ADR.
- [ ] Time and peak memory (`/usr/bin/time -l`) on ten minutes of 44.1 kHz stereo with `--always`. It was 3.7 minutes and 1.6 GB on 2026-12-23. Over 8 minutes or 2 GB: stop and ask the operator.
- [ ] Commit the script and the counts.

### Task 6: documents

- [ ] ADR-0013: move the approved changes into Decisions 2 and 8, replace prototype numbers with the crate's own, mark X1 to X4 with what happened to them, update the test counts. Status stays Proposed.
- [ ] `enf-trace.md`, crate docs, `--help`, the claim in `Cargo.toml`: rewrite the X1 and X2 warnings to what is now true. The "do not rely on" warning stays until the review in Task 7 is answered. Run `tools/subrosa.py render`.
- [ ] `tools/validate.py`, the Python tests, clippy, the workspace tests. Commit.

### Task 7: independent review

- [ ] A fresh-context `reviewer` with no stake, given the code as a proposal. Ask it to attack: moving sound and reverb (Y6), codecs (Y5), files of 28 to 35 s, a second quiet supply, the 6.0 threshold, whether any path skips `still_readable`. Ask for a control per claim. Then `/code-review`, then the PR.

## Not in this plan

X5 to X7 and X9 to X15 come next, from `FINDINGS.md`. Widening the replaced band and rebuilding speech are later work (ADR-0013).
