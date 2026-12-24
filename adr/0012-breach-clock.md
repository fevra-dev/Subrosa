# ADR-0012 — The Breach Clock

**Status:** Accepted (operator, 2026-12-24; v0 and the Decision 3 fields `clock_start` and `stage` are implemented; the operator approved them on 2026-12-13; `deadline_unit` is deferred) · **Date:** 2026-12-13 · **Self-grilled:** 2026-12-13 (6 findings below; independently grilled 2026-12-23, verdict: not ready; G1 to G8 fixed the same day; a second independent review of the fixes found R1 to R6, fixed the same day; a third found T1 to T7 and a fourth U1 to U6 on 2026-12-24, fixed the same day (sections below))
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
7. **Two-letter codes collide.** `ca` is Canada and California; `in` is India and Indiana. Before this ADR, `--markets in` already selected Indiana's privacy law (`us-states/in`) along with India's. Adding a variant per state would have made `ca` pull in California's breach law for a Canadian product.
8. **Some clocks count from another notice.** California's AG notice is due 15 days after notice to individuals; Connecticut's and Maryland's AG notices come no later than, or before, it. Such a deadline can only be computed when the earlier notice has a fixed deadline of its own.

## Decision

1. **`subrosa.py breach` is a read-only view**, like `scope` and ADR-0011's `leverage`. Inputs: `--discovered` (ISO 8601), `--tz` (IANA zone), `--markets`, `--data`, `--overlays`, `--md`/`--json`, `--allow-stale`.
   - Output: one row per regime in scope, plus fired overlays. Dated rows come first, soonest first; then regimes with no fixed number; then regimes with no clock recorded; then A8 changes ahead (pending or proposed). Each row carries its statutory anchor, evidence grade, `checked` date and the cell's own text.
   - **Law is read as of the discovery date**, not today. The same instant can be the day a rule starts in Delhi and the day before in Toronto, so where a rule changes on any date it could be somewhere in the world at that instant, both versions are shown, each marked with its date. The tool does not choose between them. `--as-of` governs only the currency check.
   - Every rule in force is also printed in its record's own words, because a duty can be stated there without a number of its own.
   - The code is in `tools/subrosa.py` (`due_at`, `breach_report`, `breach_text`), with a README section.

2. **Never later than the law.** Every computed date takes the earliest reasonable reading:
   - the clock runs from the time given, whatever the real trigger (Context 1);
   - where the hours are a whole number of days, the date is the earliest of elapsed hours, calendar days on the reader's clock, and calendar days on the regulator's clocks (Context 2, `due_at`, `LAW_ZONES`). The record does not say whose clock counts, so all are tried;
   - in a chain, each step takes the earlier reading on the local clock;
   - a start given as an offset or UTC does not show daylight-saving changes, so whole-day deadlines are taken an hour early per step, and the output says so;
   - a deadline inside an hour the clocks skip or repeat takes the earlier reading;
   - weekend and holiday extensions are not applied.

   The one known case where this can still be too late is constructive discovery (Context 1). v0 prints the cell text, which says so for HIPAA. Decision 3 makes it structural. A clock that runs from the occurrence of the breach, or whose start is not recorded, carries the same warning.

3. **Additive A8 fields** (operator approval required, as for ADR-0004's approvals):
   - `A8.clock_start`: enum `awareness` / `discovery` / `constructive-discovery` / `classification` / `determination`; `join = "none"`. Where it is `constructive-discovery`, the view prints, before the date: "this clock may have started before the time you gave".
   - `A8.deadline_unit`: enum `hours` / `calendar-days` / `working-days` / `months`, with the value stored in that unit. This uses the same enum as ADR-0011's `A6.response_unit` plus `hours`. The fold keeps its hour-equivalent, so the floor does not move (a test pins this).
   - `A8.stage`: repeatable cells, one per report the law requires. Each has `value` (the deadline, in `deadline_unit`), `stage` (`early-warning` / `preliminary` / `notification` / `intermediate` / `final`), `audience` (`authority` / `individuals` / `media` / `controller`) and `after` (`trigger` or the stage it counts from). `join = "none"`: stages are shown, never folded.

   With stages recorded, APPI's preliminary report sorts first, NIS2 shows all three deadlines, and individual-notice clocks can be computed where the law fixes one.

   **Implemented 2026-12-13:** `clock_start` and `stage` (with `after` able to name another audience's stage, as `individuals:notification`, for Context 8). The validator checks the stage and audience names, that every `after` chain ends at the trigger on every date the record's law changes, that no stage has two versions at once, that a variant's conditional stage does not replace one everyone owes, that a report owed by some kinds of organisation comes with a word on everyone else, and that a regime's unconditional `authority_deadline_hours` equals one of its authority stages that binds everyone, counted from the trigger. A chained deadline is printed as "at the latest", counted from the date shown for the earlier notice. Recorded so far:
   - `clock_start` for GDPR, NIS2, DORA, APPI, HIPAA (`constructive-discovery`), PIPEDA, GLBA and the states with a fixed deadline;
   - stages for APPI (preliminary 72 h from the PPC guideline's "roughly 3 to 5 days", and complete at 30 days), HIPAA (Secretary, individuals and media at 60 days), NIS2 (24 h, 72 h, then the final report), DORA (4 h, then 72 h after the initial notification, then the final report) and the states. A final report due in one month is recorded as 28 days, the shortest a month can be.

   **Added 2026-12-23** (approved by the operator the same day):
   - `entity` on a stage: the kind of organisation it binds, from `[entities]` in the schema. China's 1-hour clock (operators of critical information infrastructure) and 2-hour clock (state organs) are recorded with it. Such a stage never hides the duty of everyone else.
   - `occurrence` as a `clock_start`: Malaysia's guideline can count the 72 hours from the breach itself.
   - `audience` on a `clock_start`, which limits it to the reports sent to that audience. It is needed because Alabama's and Colorado's start is recorded for the individuals' deadline only (R5).

   **Deferred:** `deadline_unit`. `due_at` already gives the never-later reading for whole days, and Vermont's 14 business days is recorded as 14 calendar days.
4. **Coverage debt is printed, not hidden.** A `none` row always carries "Another law may still apply". **Done 2026-12-13:** the `us-breach` record has one variant per state and DC, from the Privacy Rights Clearinghouse 2026 survey (statutes as of 2026-01-01) plus Delaware HB 381 (2026-09-02). Every cell is graded `secondary`. It records the individuals' deadline where fixed (a stage), the regulator, its headcount threshold and its deadline where fixed: conditional on the headcount, or chained to the individuals' notice. Puerto Rico, Guam and the US Virgin Islands are not recorded. Connecticut's 2026 amendment and Vermont's data-broker breach act are watches.
5. **A bare code that is also a country prefix means the country** (Context 7). A same-letter state is reached as `<country>-<code>` (`us-ca`, `us-in`). This also fixes the existing `in` collision.
6. **Fail closed.**
   - A time with no zone, or one the clocks skipped, is refused (exit 2). So is an empty market list. The tool will not guess a timezone for a legal deadline.
   - An unknown market, data class or overlay is refused (exit 2). `floor` refuses an unknown overlay too.
   - Overlays that cover the places given but were not selected are named at the top, with the data classes that bring them in.
   - A stale record in scope stops the command (exit 3) unless `--allow-stale` is passed, and then every stale regime is named at the top.
7. **No "overdue" verdict.** The tool prints deadlines and does not compare them with the current time, so the same inputs always give the same output. Whether a deadline has passed is the reader's call. That also keeps the output safe to paste into an incident ticket.
8. **Out of scope:** reminders, notifications or a running timer (that would be state, and a network surface); drafting the notification itself; deciding whether a breach is notifiable. The threshold is printed for the reader to apply.

## Considered Options

- **A read-only view now, with structural fields later — chosen.** It is useful today, safe by the never-later rule, and honest about what it cannot yet compute.
- **Wait for the stage schema before shipping anything** — rejected. Today's single number already answers "what is due first" for most regimes, and the reader's alternative is reading every statute in the middle of an incident.
- **Parse triggers and stages out of `text`** — rejected. Heuristics over prose in a legal tool are a false assurance (ADR-0004 F4). The text is shown, not interpreted.
- **A separate `clocks.toml` dataset** — rejected, as in ADR-0011: it would be two sources for one fact.
- **Compute against the current time and flag overdue rows** — rejected (Decision 7).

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

## Independent Grill 2026-12-23

**Verdict: not ready to accept.** G1 to G4 break Decision 2, Decision 6 or F2 in shipped code. Findings only, no fixes (the grill and the fix are separate passes). Run against `71c516d`.

1. **G1 — A mistyped overlay is silently ignored.** `breach --markets us --overlays us-hippa` exits 0 with no HIPAA row and no warning. Unknown markets and data classes are refused; unknown overlays are not.
2. **G2 — Leaving out `--data` hides whole laws.** `breach --markets us,eu` prints nothing about HIPAA, GLBA, NIS2 or DORA, and does not say that no data class was given.
3. **G3 — China breaks the never-later rule and hides a duty.** The only row is 4 h, but operators of critical infrastructure owe a report in 1 h and state organs in 2 h (in `text` only). Because a conditional row exists, the base `promptness-standard` duty that applies below the threshold is not printed at all.
4. **G4 — A fixed offset gives a later date than a zone.** HIPAA from `2027-03-01T09:00 --tz America/Toronto` is due 13:00 UTC on 30 April; the same instant as `09:00-05:00` or `14:00Z` gives 14:00 UTC. An offset cannot show the daylight-saving change, so `due_at`'s earlier reading is lost.
5. **G5 — The export carries stages without their names.** All 37 `stage` cells are exported as bare numbers: `stage`, `audience` and `after` are missing, and `format_version` stayed 1.2 despite the bump promised under Output Schema Impact.
6. **G6 — The text claims more than the data.** Decision 3 says NIS2 "shows all three deadlines"; two are recorded. The one-month final reports for NIS2 and DORA are in `text` only. Output Schema Impact still says "Awaiting operator approval" where Status says approved.
7. **G7 — Nine regimes with a deadline have no `clock_start`** (`br-lgpd`, `cn-pipl`, `kr-pipa`, `my-pdpa`, `ng-ndpa`, `sg-pdpa`, `th-pdpa`, `vn-pdpl`, `us-breach/ar`). They print "from the trigger", so a constructive-discovery rule among them would carry no warning.

8. **G8 — A deadline counted from another notice can be an hour late (found during the fix pass).** The earlier date had already been converted to UTC, so the later step lost the local clock. California's AG date (30 days, then 15) was an hour later than the calendar reading for 15 of 365 start dates in Toronto.

### Fix pass 2026-12-23

Each test failed first.

| Finding | Fix | Test |
|---|---|---|
| G1 | An unknown overlay is refused, in `breach` and `floor` | `test_deny_unknown_overlay`, `test_deny_unknown_overlay_in_the_floor_command` |
| G2 | Overlays that were not selected are named at the top | `test_deny_overlays_left_out_in_silence` |
| G3 | The duty below the threshold is printed beside the conditional clock; the 1-hour and 2-hour clocks are dated (`entity`) | `test_deny_a_conditional_clock_hiding_the_duty_below_its_threshold`, `test_china_dates_the_shorter_clocks_of_some_operators` |
| G4 | An offset or UTC gives the hour-early reading, and says why | `test_deny_an_offset_giving_a_later_date_than_the_zone`, `test_an_offset_says_why_its_dates_are_early` |
| G5 | `stage`, `audience` and `after` are exported; format 1.3 | `test_deny_an_exported_stage_without_its_name` |
| G6 | Final reports recorded for NIS2 and DORA; this ADR's text corrected | `test_nis2_and_dora_show_every_report_they_require` |
| G7 | Seven of the nine have a `clock_start`, from text already in their records. China and Arkansas, whose records do not say, warn that the clock may have started earlier | `test_deny_a_dated_row_with_no_word_on_what_starts_it`, `test_malaysia_warns_that_its_clock_runs_from_the_breach_itself` |
| G8 | Every step of a chain is counted on the local clock | `test_deny_a_chained_deadline_later_than_the_local_calendar` |

### Second independent review 2026-12-23

A reviewer who had not seen the work attacked the fix pass (`b5148c5`). **Verdict: not ready.** Every finding was reproduced before it was fixed.

| Finding | Fix | Test |
|---|---|---|
| **R1: a date an hour later than the regulator's calendar** when the reader's clocks change on other dates. HIPAA read from Tokyo: 60 of 365 start dates. NIS2's final report read from Toronto: 14 of 365 | Calendar days are also counted on the regulator's clocks | `test_deny_a_date_later_than_the_regulators_own_calendar` |
| **R2: an empty `--markets` printed an empty report and exited 0** | Refused, in `breach`, `scope`, `conflicts` and `diff` | `test_deny_an_empty_market_list` |
| **R3: `us-il` lost the Illinois-only overlay in silence**, though `il` kept it | Both forms select the place | `test_a_state_named_with_its_country_brings_its_own_overlays` |
| **R4: a local time that never happened was accepted**, on its later reading | Refused; a deadline landing in such an hour takes the earlier reading | `test_deny_a_time_that_never_happened`, `test_deadline_in_a_skipped_hour_takes_the_earlier_reading` |
| **R5: Alabama's and Colorado's regulator rows claimed a start the record does not give** | The start is limited to the individuals' deadline | `test_deny_a_dated_row_with_no_word_on_what_starts_it` |
| **R6: the G8 test passed without the G8 fix** | It now also checks the exact date where no clocks change | `test_deny_a_chained_deadline_later_than_the_local_calendar` |

Minor points also fixed: record text is no longer cut short in the text output, and `floor` refuses an unknown data class.

After the fixes, 219,000 combinations of reader zone, start time, deadline and regulator gave no date later than the regulator's calendar; without the regulator's zones the same check finds 12,154. Each of 16 fixes was removed on a copy, and each removal failed its test.

**Known limits:**
- `LAW_ZONES` lists at least one zone per rule for changing the clocks. A test compares it with the system's own list of each country's zones; for the EU it checks Belgium only. A record from a new country falls back to every listed zone, which only makes dates earlier.
- Some fixed numbers are in a rule's text only, without a date: Brazil's 20-business-day supplement, Malaysia's 30 days for missing items, the clocks of Idaho's and Kentucky's state agencies, and the yearly reports under HIPAA and PHIPA. The text is printed.
- The dates are as good as the machine's time zone database. The tool does not check its age. A country that changed its rules after the database was made can be an hour out.
- `--markets uk` alone also brings in EU overlays (NIS2, DORA) and the EU's proposed 96 hours. It shows too much, not too little.
- China's and Arkansas's records do not say what starts the clock.

### Third independent review 2026-12-24

A fresh reviewer attacked the second fix pass with their own deadline oracle (`.fable/grill-2026-12-24/breach_oracle.py`). **Verdict: changes required.** The date arithmetic held: about 294,600 dates per run gave none later than the law's, apart from Adak (T5). Reading the law, and showing all of it, did not hold.

| Finding | Fix | Test |
|---|---|---|
| **T1: the law was read on the reader's date.** At 20:00 on 2027-05-12 in Toronto, India's 72-hour rule was shown as "not law yet", though it was already the 13th in Delhi | Read on the regulator's calendar; replaced by U1 | `test_deny_a_rule_already_in_force_at_the_regulator_left_out` |
| **T2: deadlines stated in a record were never printed.** Malaysia's 7 days and HIPAA's business associates. Korea's 72 hours and Brazil's three business days to the people affected were missing too | Four stages added, from text already in the records; every rule's text is printed | `test_deadlines_for_people_and_controllers_are_dated`, `test_deny_a_rule_whose_words_are_left_out` |
| **T3: the validator accepted records whose general duty then vanished** (a stage limited to some organisations standing in for everyone's; two versions of one stage) | Refused, and the view prints the general duty anyway | `test_deny_a_clock_for_some_hiding_the_duty_of_everyone_else`, `test_deny_two_versions_of_one_stage_at_once` |
| **T4: three parts of the second fix pass had no test** | Tests added | the first test in T3, `test_deny_an_entity_on_anything_but_a_stage`, `test_exported_stage_names_the_organisation_it_binds` |
| **T5: `LAW_ZONES` missed Adak.** The new test also found Nunavut and Lord Howe | Added | `test_deny_a_regulators_zone_missing_from_the_table` |
| **T6: malformed stages crashed the validator, or the command later** | Refused with a reason | `test_deny_a_stage_without_a_whole_number_of_hours`, `test_deny_a_stage_that_outlives_the_one_it_counts_from`, `test_deny_a_traceback_for_a_date_past_the_calendar` |
| **T7: "no A8 cell yet" was printed for a clock that is only pending**, or for a record that holds a note | The line says which | `test_deny_a_pending_clock_called_not_located`, `test_deny_a_record_with_only_a_note_called_empty` |

India's `clock_start` (awareness) was added from its record's text. After the fixes the oracle, read from Tokyo over the two months when US and EU clocks change, gives no late date with Adak included; the code before them gives 18. Each of 22 fixes was removed on a copy and failed its test; the unchanged copy passed.

### Fourth independent review 2026-12-24

A fresh reviewer attacked the T1 to T7 fixes. **Verdict: changes required.** No date was late with the records as they stand, and the text of every rule with a clock was printed. U2 affected real output; the rest needed a record nobody had written.

| Finding | Fix | Test |
|---|---|---|
| **U1: T1's fix chose one date for the law.** It took the latest among `LAW_ZONES`, a table made for clock changes. A rule that loosens would have hidden the shorter one still in force in the west, and a stricter rule already in force in Helsinki was missed because Brussels stood for the EU | No date is chosen. Both versions are shown for any date it could be, from UTC-12 to UTC+14 | `test_deny_one_version_of_a_rule_that_changes_within_a_day`, `test_a_variant_that_starts_within_a_day_shows_both_versions` |
| **U2: India's pending clock read like "no duty"** | The line says it is not, and that another law may apply | `test_deny_a_pending_clock_called_not_located` |
| **U3: a variant's conditional stage could replace the base's stage for everyone** | Refused | `test_deny_a_variant_replacing_everyones_duty_with_a_conditional_one` |
| **U4: legitimate records were refused**: a clock that changes on a date, a variant not yet in force, and two ways of saying what everyone else owes | Accepted | `test_records_the_validator_must_accept` |
| **U5: some behaviour had no test** | Tests added, or the behaviour removed | `test_a_chained_report_does_not_stand_in_for_the_deadline` and those above |
| **U6: words lost or unclear**: why a deadline is in doubt, the text of a rule that sets no clock, and an internal key shown to the reader | Printed in full, in plain words | `test_text_says_why_a_deadline_is_in_doubt_and_what_it_counts_from`, `test_deny_a_rule_whose_words_are_left_out` |

After the rework, every regime's rows match the code before it, apart from the new `doubt` field, in 18 combinations of date and reader zone where no law changes. Each of 28 parts was removed on a copy and failed its test; the unchanged copy passed.

**Accepted 2026-12-24** by the operator, knowing that the U1 to U6 fixes have had no independent review of their own, that the deadlines added under T2 come from text already in the records with no source re-read, and the known limits above.

## Enforcement

`tools/tests/test_subrosa.py`, class `BreachClock` (58 tests: these 18 and those named in the four tables above, plus four that check the schema names, the zone table and `floor`'s data classes):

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
| `test_deny_stage_chain_that_does_not_reach_the_trigger` | An `after` chain must end at the trigger |
| `test_deny_authority_clock_that_is_not_one_of_its_stages` | An authority clock must be one of its stages |
| `test_deny_unknown_stage_or_audience` | Stage and audience names come from the schema |
| `test_chained_stage_counts_from_the_earlier_notice` | California's AG notice: day 30 + 15 = day 45, at the latest |
| `test_constructive_discovery_is_flagged_on_every_row` | Every HIPAA row warns that its clock may have started earlier |
| `test_appi_preliminary_report_comes_first` | APPI shows 72 h (preliminary) before 720 h (complete) |
| `test_deny_country_code_selecting_a_same_letter_state` | `ca` and `in` select no state; `us-ca` and `us-in` do |
| `test_state_regulator_clock_is_conditional_on_its_headcount` | Texas's 30 days carries its 250-resident threshold |

The stage checks are in `stage_errors` (run by `check`). When `deadline_unit` lands, the validator also checks that it is present wherever there is a deadline and that the floor did not move.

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
| Dec 16, 09:00 | APPI preliminary (added with Decision 3) | 72 h | primary (PPC guideline) |
| Jan 12, 09:00 | APPI complete | 30 days | primary |
| Jan 12, 09:00 | GLBA | 30 days, only at 500+ consumers | primary |
| Feb 11, 09:00 | HIPAA | 60 days | primary |

- No fixed number: PHIPA and PIPEDA.
- No clock in the record: CCPA and `us-states` (with the "another law may apply" warning); `ca-ab-bc-pipa` points to its `ab` and `bc` variants.
- Changes ahead: the GDPR Digital Omnibus's proposed 96 hours.

In the first run, APPI showed only its 30-day complete report (Context 3). With Decision 3 in place, its preliminary report now sorts at 72 hours.

## Output Schema Impact

**v0:** none. A `--json` shape for `breach` only; `export` is unchanged. Since the fourth review that shape has `law_changes`, `rules`, and `law_on` and `doubt` on each row.
**Decision 3:** additive. Three A8 fields (`clock_start`, `deadline_unit`, `stage`) and a validator extension for `stage`; the A0–A12 axes are unchanged. Export `format_version` is 1.3, which adds `stage`, `audience`, `after` and `entity`. Approved by the operator 2026-12-13; `deadline_unit` is deferred.
