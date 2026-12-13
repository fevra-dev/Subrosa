# ADR-0012 — The Breach Clock

**Status:** Proposed (v0 shipped on branch `breach-clock`; the schema fields in Decision 3 await approval) · **Date:** 2026-12-13 · **Self-grilled:** 2026-12-13 (6 findings below; an independent `grill-with-threat-model` pass and operator sign-off are still owed before Accepted, per ADR-0000 rules 2 and 5)
**Supersedes:** — · **Superseded-by:** —
**Builds on:** ADR-0004 (structured cells; state is derived), ADR-0011 (read-only views over cells; no invented numbers)

## Context

A8 holds each regime's breach-notification rule as `clock_model`, `authority_deadline_hours`, `threshold` and `threshold_kind`. The floor folds the hours with `min`, which answers the design question: what is the tightest clock a system must be able to meet? It does not answer the incident question: **one breach was discovered at a given time; when is each regulator owed a report?** That question is asked under the most pressure, by someone with the least time to read statutes, so it is the strongest case for a derived view.

Building v0 over the 31 structured records turned up six things a single number per regime hides.

1. **Clocks start on different triggers.**
   - Awareness: GDPR Art. 33(1), NIS2 Art. 23(4), APPI.
   - Discovery: GLBA. HIPAA's discovery is *constructive*: the first day the breach is known **or would have been known with reasonable diligence** (45 CFR § 164.404(a)(2)).
   - Classification as major: DORA, capped at 24 hours from awareness.
   - Determination that a breach occurred: PIPEDA s. 10.1.

   Counting every clock from one given time is safe where the real trigger comes later (classification, determination): the computed date is then early. It is **not** safe for constructive discovery, which can start before anyone knew. There the computed date can be later than the law's.
2. **Day-based clocks are stored as hours.** HIPAA's 60 calendar days is `1440`, and GLBA's and APPI's 30 days are `720`. Across a daylight-saving change, elapsed hours and calendar days on the local clock differ by an hour. DORA moves deadlines that fall on weekends and holidays to noon the next working day, except for some entities' initial and intermediate reports (Del. Reg. 2025/301 Art. 5). That extension makes the real deadline later, so ignoring it is safe.
3. **Clocks have stages, and the recorded number is not always the first.**
   - NIS2: 24 h early warning, 72 h notification, final report at one month.
   - DORA: 4 h, then 72 h, then one month.
   - China: 4 h, 1 h or 2 h depending on the entity, then a final report 30 days after handling ends.
   - APPI: the cell records the 30-day **complete** report, but a preliminary report is due "promptly" before it. A soonest-first list that shows APPI at 30 days puts it lower than its first duty.
4. **Only the regulator clock is a number.** Deadlines for notifying individuals, the media, and the covered entity (HIPAA business associates) live in `text`.
5. **"None" is sometimes a coverage gap, not an absence.** `us-ca-ccpa` and `us-states` record `clock_model = "none"` correctly *for those statutes*. But every US state has a breach-notification statute (California's is Civ. Code § 1798.82), and none of them is in the taxonomy. Read alone, "none" would be the most dangerous line the tool prints.
6. **Province-split regimes have no base cell.** `ca-ab-bc-pipa` records A8 only on its `ab` and `bc` variants, so selecting `ca` shows nothing for it unless the tool points to the variants.

## Decision

1. **`subrosa.py breach` is a read-only view**, like `scope` and ADR-0011's `leverage`. Inputs: `--discovered` (ISO 8601), `--tz` (IANA zone), `--markets`, `--data`, `--overlays`, `--md`/`--json`, `--allow-stale`.
   - Output: one row per regime in scope, plus fired overlays. Dated rows come first, soonest first; then regimes with no fixed number; then regimes with no clock recorded; then A8 changes ahead (pending or proposed). Each row carries its statutory anchor, evidence grade, `checked` date and the cell's own text.
   - **Law is read as of the discovery date**, not today. `--as-of` governs only the currency check.
   - v0 is on the branch: `tools/subrosa.py` (`due_at`, `breach_report`, `breach_text`), 10 tests, and a README section.

2. **Never later than the law.** Every computed date takes the earliest reasonable reading:
   - the clock runs from the time given, whatever the real trigger (Context 1);
   - where the hours are a whole number of days, the date is the earlier of elapsed hours and calendar days on the local clock (Context 2, `due_at`);
   - weekend and holiday extensions are not applied.

   The one known case where this can still be too late is constructive discovery (Context 1). v0 prints the cell text, which says so for HIPAA. Decision 3 makes it structural.

3. **Additive A8 fields** (operator approval required, as for ADR-0004's approvals):
   - `A8.clock_start`: enum `awareness` / `discovery` / `constructive-discovery` / `classification` / `determination`; `join = "none"`. Where it is `constructive-discovery`, the view prints, before the date: "this clock may have started before the time you gave".
   - `A8.deadline_unit`: enum `hours` / `calendar-days` / `working-days` / `months`, with the value stored in that unit. This uses the same enum as ADR-0011's `A6.response_unit` plus `hours`. The fold keeps its hour-equivalent, so the floor does not move (a test pins this).
   - `A8.stage`: repeatable cells, one per report the law requires. Each has `value` (the deadline, in `deadline_unit`), `stage` (`early-warning` / `preliminary` / `notification` / `intermediate` / `final`), `audience` (`authority` / `individuals` / `media` / `controller`) and `after` (`trigger` or the stage it counts from). `join = "none"`: stages are shown, never folded.

   With stages recorded, APPI's preliminary report sorts first, NIS2 shows all three deadlines, and individual-notice clocks can be computed where the law fixes one.
4. **Coverage debt is printed, not hidden.** A `none` row always carries "Another law may still apply". US state breach statutes become a tracked gap: a future `us-breach` record, one variant per state, counted by `sweep` until it exists. The CLI's `none` line names the record that holds it, so no one reads it as "the US has no duty".
5. **Fail closed.**
   - A time with no zone is refused (exit 2). The tool will not guess a timezone for a legal deadline.
   - An unknown market or data class is refused (exit 2).
   - A stale record in scope stops the command (exit 3) unless `--allow-stale` is passed, and then every stale regime is named at the top.
6. **No "overdue" verdict.** The tool prints deadlines and does not compare them with the current time, so the same inputs always give the same output. Whether a deadline has passed is the reader's call. That also keeps the output safe to paste into an incident ticket.
7. **Out of scope:** reminders, notifications or a running timer (that would be state, and a network surface); drafting the notification itself; deciding whether a breach is notifiable. The threshold is printed for the reader to apply.

## Considered Options

- **A read-only view now, with structural fields later — chosen.** It is useful today, safe by the never-later rule, and honest about what it cannot yet compute.
- **Wait for the stage schema before shipping anything** — rejected. Today's single number already answers "what is due first" for most regimes, and the reader's alternative is reading every statute in the middle of an incident.
- **Parse triggers and stages out of `text`** — rejected. Heuristics over prose in a legal tool are a false assurance (ADR-0004 F4). The text is shown, not interpreted.
- **A separate `clocks.toml` dataset** — rejected, as in ADR-0011: it would be two sources for one fact.
- **Compute against the current time and flag overdue rows** — rejected (Decision 6).

## Consequences

Easier: the first hour of an incident starts with one command whose every line carries a source. It also makes a strong portfolio demonstration of the cell model under pressure.

Harder: date arithmetic is now a maintained surface. Stage records add cells to every A8 regime. The US state gap becomes visible debt that someone has to pay down.

## Security Considerations & Mitigations

1. **A date later than the law's (F1).** Covered by the never-later rule (Decision 2). The remaining hole is constructive discovery, closed structurally by `clock_start` (Decision 3). Until then the text is printed on every dated row. Test: `test_due_at_takes_wall_clock_across_daylight_saving`.
2. **A false "no duty" (F2).** `none` and `not-recorded` are separate kinds and printed differently. A split regime points to its variants (`test_split_regime_points_to_its_variants`). `none` always says another law may apply, and Decision 4 tracks the US gap.
3. **Wrong law in force (F3).** Law is read as of discovery (`test_law_is_read_as_of_the_discovery_date`). Stale records stop the command (`test_deny_stale_record_without_override`).
4. **Unverified numbers in the heat of an incident (F4).** Every row carries its grade. `VERIFY` cells are flagged in the text and in the JSON (`test_deny_unflagged_verify_cell`). Brazil's 72 hours is `VERIFY` today, and it shows.
5. **Incident data in the tool (F5).** Inputs are a timestamp, market codes and data classes. No incident details, no file output by default, no network.
6. **Overlay misfire (F6).** Overlays fire on data class and place only, as in `scope`. Every fired overlay is named at the top with "Confirm the entity class first".

## Enforcement

`tools/tests/test_subrosa.py`, class `BreachClock` (10 tests):

| Test | What it checks |
|---|---|
| `test_due_at_takes_wall_clock_across_daylight_saving` | 2027-03-01 09:00 Toronto + 60 days = 2027-04-30 13:00 UTC, not 14:00 |
| `test_due_at_uses_elapsed_hours_for_a_part_day` | A part-day clock is counted in elapsed hours |
| `test_deny_discovery_time_without_a_zone` | A time with no zone is refused |
| `test_deny_date_from_a_promptness_standard` | A regime with no fixed number gets no date |
| `test_deny_no_cell_read_as_no_duty` | A missing cell is "not recorded", never "none" |
| `test_conditional_clock_carries_its_threshold_and_sorts_by_date` | GLBA (conditional, 30 days) sorts before HIPAA (60 days) and carries its 500-consumer threshold |
| `test_deny_unflagged_verify_cell` | A `VERIFY` cell's flag reaches the JSON |
| `test_law_is_read_as_of_the_discovery_date` | India's 72 hours appears only for discoveries after 2027-05-13 |
| `test_split_regime_points_to_its_variants` | Selecting `ca` points to the `ab` and `bc` variants |
| `test_deny_stale_record_without_override` | A stale record stops the command (exit 3) unless `--allow-stale` |

When Decision 3 is approved: `validate.py` gains checks that `deadline_unit` is present wherever there is a deadline, that `stage.after` names a stage in the same regime, and that the floor did not move.

## Dogfood (run 2026-12-13)

```
python3 tools/subrosa.py breach --discovered 2026-12-13T09:00 --tz America/Toronto \
  --markets eu,uk,ca,jp,us --data health,financial,critical-infrastructure
```

| Due (Toronto) | Regime | Clock | Evidence |
|---|---|---|---|
| Dec 13, 13:00 | DORA | 4 h | primary |
| Dec 14, 09:00 | NIS2 | 24 h | primary |
| Dec 16, 09:00 | GDPR | 72 h | primary |
| Dec 16, 09:00 | UK GDPR | 72 h | primary |
| Jan 12, 09:00 | APPI | 30 days | primary |
| Jan 12, 09:00 | GLBA | 30 days, only at 500+ consumers | primary |
| Feb 11, 09:00 | HIPAA | 60 days | primary |

- No fixed number: PHIPA and PIPEDA.
- No clock in the record: CCPA and `us-states` (with the "another law may apply" warning); `ca-ab-bc-pipa` points to its `ab` and `bc` variants.
- Changes ahead: the GDPR Digital Omnibus's proposed 96 hours.

The APPI row shows Context 3: its preliminary report, due "promptly", is the real first duty, and only Decision 3 can sort it there.

## Output Schema Impact

**v0:** none. A `--json` shape for `breach` only; `export` is unchanged.
**Decision 3:** additive. Three A8 fields (`clock_start`, `deadline_unit`, `stage`) and a validator extension for `stage`; the A0–A12 axes are unchanged. Export `format_version` gets a minor bump. **Awaiting operator approval.**
