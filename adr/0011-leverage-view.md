# ADR-0011 — The Leverage View (one dataset, two readers)

**Status:** Proposed · **Date:** 2026-12-13 · **Self-grilled:** 2026-12-13 (7 findings below; independently grilled 2026-12-23, verdict: not ready (section below); a fix pass and operator sign-off are still owed before Accepted, per ADR-0000 rules 2 and 5)
**Supersedes:** — · **Superseded-by:** —
**Builds on:** ADR-0004 (structured cells; state is derived, never asserted)

## Context

Subrosa is written for the controller: the taxonomy says what a system owes, and the architecture layer says how to owe less. Every obligation it records is also something a person can act on. `A6.response_days` is the controller's deadline, and it is also the requester's countdown. `A1.authority` is who fines the controller, and it is also where the requester complains. The data is the same, but there are two readers, and the suite serves only one.

Two public repos, both published in December 2026, show demand for the other reader:

- `0xSero/anthropic-gdpr-toolkit` (CC0) is a set of hand-written access, erasure and escalation letters for one AI vendor, with a table of response deadlines and regulators across eight jurisdictions.
- `sybil-solutions/ai-data-extraction` (MIT) is a set of extractors for the conversation stores of eleven AI coding tools. It is aimed at training data, but it also maps where personal data sits after a vendor deletes it server-side. That is the subject of a separate reference and is not decided here.

Reading the toolkit against our records shows that the requester's side needs exactly the discipline that ADR-0004 built:

1. **Its deadlines have no dates or sources, and one is wrong.** It gives Australia 30 days. Our `au-apps` cell says 30 days applies to agencies, while organisations owe a *reasonable period* (APP 12.4). A requester counting 30 days against a company would escalate on a deadline the law does not set.
2. **Its regulator is stale.** It tells UK requesters to complain to the ICO. Our `eu-gdpr-uk/uk` A1 cell records that the Information Commission succeeded the ICO on 2026-09-30 (DUAA ss. 117–119; SI 2026/1015). This is the failure ADR-0004 was written to stop, now in letters that people send.
3. **It finds a real ordering hazard.** If one request asks for both access and erasure, a controller that erases first destroys what it owed under access. Nothing in our register represents this.

Our own data has a gap that a requester would hit straight away:

4. **"One month" is stored as `30`.** GDPR Art. 12(3) gives one *month*, not 30 days. `response_days = 30` folds correctly, but a date computed from it can be a day early or a day late. ADR-0004 F4 (normalization is lossy) named this kind of loss. It was harmless while the number was only folded, and it stops being harmless once the number becomes a date.

Forces: ADR-0001 (no dependencies); ADR-0004 (axes A0–A12 are frozen; additive fields need operator approval; no stored state); and the suite is not legal advice. A requester view is more advice-shaped than anything the suite has shipped so far.

## Decision

1. **Leverage is a view, not a dataset.** `subrosa.py leverage` is a read-only derivation over cells that already exist, like `scope`, `floor` and `diff`. It adds no stored fact about any law. Input: `--markets` (as in `scope`), optional `--rights` (a subset of the `A6.rights` enum) and optional `--sent YYYY-MM-DD`. For each regime in scope, the output is:
   - rights available (`A6.rights`, in force on the as-of date)
   - the response clock (`A6.response_days` with the new unit fields, see 2), and if `--sent` is given, the computed due date and extension ceiling
   - where to escalate (`A1.authority`)
   - each value's evidence grade, `checked` date and source, as in `floor --provenance`
   - `--json` and `--md` as elsewhere

2. **Additive schema fields on A6** (operator approval required, as for the ADR-0004 approvals):
   - `A6.response_unit`: enum `calendar-days` / `working-days` / `months`. GDPR becomes `value = 1, unit = months`. The fold keeps working on a derived day-equivalent (months × 30, working days × 7/5). That keeps the current floor unchanged, and a test pins it.
   - `A6.extension`: `int` in the same unit, `join = "none"` (not folded). GDPR = 2 months, PIPEDA = 30 days, CCPA = 45 days, AB PIPA = 30 days.
   - `A6.extension_condition`: `text`. It covers notice-within-the-first-period rules and grounds.

   A regime with no number (`jp-appi`, `cn-pipl`, `ng-ndpa`, `ae-pdpl`, `za-popia` today) stays numberless (see 4).

3. **Ordering is a conflict: add C9, "Access vs erasure in one request"** (`kind = "tension"`). Side A: `A6.rights has access`. Side B: `A6.rights has erasure`. Both sides fire in nearly every omnibus regime, and that is the point: it is a design condition for controllers and a sequencing instruction for requesters. Resolution text: the controller freezes processing, delivers the export, then erases after delivery is confirmed. `subrosa-crypto-erase` gains a `system_must` line: *the key must not be destroyed while an access request covering the same subject is open.* The crate and the conflict declare the link on both ends, per the ADR-0004 second addendum.

4. **No number is invented.** Where a regime has no fixed period, the view prints the cell's text ("without delay"), any other fixed period the record holds (Japan: the two-week wait before suit), and no due date. Where a clock comes from guidance or practice and not from law (China's 15 working days from a recommended standard), the view does not use it. A `[VERIFY]` or `[UNVERIFIED]` cell yields a due date only with the flag printed beside it, in every format, the JSON included.

5. **Letters are a rendering, not a store.** `leverage --letter` prints a request letter to stdout. It is built from a CC BY template in `taxonomy/letters/` with statute anchors, deadline and authority filled in from cells. Personal fields (name, email, account identifiers) are placeholders by default and can be filled by flags. They are never written to disk by the tool, never logged and never sent anywhere. The suite ships no company-specific letters, contacts or branding. The counterparty is a placeholder the requester fills in. Records about specific companies (vendor entities, privacy contacts, retention clauses, controller-or-processor role by product tier) are a different kind of record. They are deferred to their own ADR.

6. **The view does not decide that a right applies.** The same rule as ADR-0004 F9 applies: whether the requester is a protected person, and whether the counterparty is a covered controller, is a legal judgment. Every output opens with the not-legal-advice line and an applicability line naming what the reader must confirm (residence or establishment, entity thresholds, the counterparty's role).

7. **Refusal grounds are shown as well as rights.** If a view shows only the requester's levers, the suite becomes advocacy. Where a record has the controller's grounds to refuse or charge (GDPR Art. 12(5) *manifestly unfounded or excessive*, PIPEDA s. 9 exceptions, CCPA verification failure), the view prints them beside the right. A record without them prints "refusal grounds: not structured". That is visible debt, and `sweep` counts it.

8. **The site gets the same view.** `site` adds a "Using your rights" page under the existing `rights` group in `taxonomy/questions.toml`. It is derived and has no hand-written summary that holds a number the cells do not contain (the existing `check` rule).

9. **Out of scope:** counterparty (vendor) records and policy-change alerts (future ADR); the AI-tool residue reference (prose, `skills/metadata-hygiene/references/`, no ADR needed); sending, tracking or reminders (a mailer would make Subrosa hold personal data, see F2).

## Considered Options

- **A read-only view over existing cells, with three additive A6 fields — chosen.** No second dataset, no drift, and every value the requester sees is graded and dated.
- **Hand-written requester templates per regime, as the toolkit does** — rejected. It repeats the failure in Context 1–2: the templates rot when the law moves, and nothing in CI notices. That is the failure ADR-0004 removed.
- **A separate requester dataset** — rejected. It would be two sources for one fact, and they would disagree within a quarter.
- **Fork or vendor the CC0 toolkit** — rejected as a base, kept as input. Its letter structure and its sequencing insight are worth crediting in `taxonomy/letters/`. Its numbers are not to be imported.
- **Leave `response_days = 30` and caveat GDPR in prose** — rejected. A date engine that is right only when someone reads a footnote is the false assurance this suite exists to condemn.

## Consequences

Easier: "how long do they have and who do I complain to" becomes one command with sources. Subrosa becomes useful to people who will never build a system, which widens the audience the operator asked for. The requester's side also turns every stale cell into a visible, consequential error, which strengthens the currency incentive.

Harder: date arithmetic across calendars and working-day rules becomes a maintained surface with its own tests. Letter templates are prose that must track statute anchors. The suite now has an advice-shaped output aimed at non-experts.

## Security Considerations & Mitigations

1. **A wrong date has a victim (F1).** A requester who escalates early is rebuffed, and one who escalates late may be out of time. Mitigations: `response_unit` (Decision 2); month arithmetic follows the end-of-month rule (31 Jan + 1 month = 28/29 Feb) and, for EU/EEA clocks, the rule that a period ending on a Saturday, Sunday or public holiday runs to the next working day (Regulation 1182/71 Art. 3(4), as applied to Art. 12(3) in EDPB Guidelines 01/2022 — `[VERIFY]` before the test is pinned); the rule used is stated in output; working days exclude weekends only and say that public holidays are *not* subtracted; every date is labelled "on or about", with the statutory text beside it; one `deny_*` test per regime pins a computed date.
2. **The tool touches personal data for the first time (F2).** Letter fields are a requester's name, email and account IDs. Mitigations: stdout only; no file output without explicit `--out`; no network; no history; a Semgrep rule fails CI if `leverage` code paths open a socket or write outside `--out`. Rejected for this reason: sending, tracking and reminders (Decision 9).
3. **The view runs on stale law (F3).** The same currency rule as the fold applies. If a record in scope is `STALE`, `leverage` exits non-zero unless `--allow-stale` is passed, and then it prints the staleness on every affected line. Fail closed (ADR-0005, "fail closed on security decisions").
4. **Weaponized requests (F4).** Mass or vexatious requests against small controllers are a known abuse pattern. Mitigations: Decision 7 (refusal grounds shown beside rights). There is no batch mode. One invocation is one regime set and one letter.
5. **The letter is read as legal advice (F5).** Mitigation: Decision 6. The letter template carries no claim that the right applies. It cites the provision and asks the controller to act on it.
6. **Impersonation (F6).** A generated letter must not look like it came from a regulator or a law firm. Templates use first person, no letterhead and no seals. The suite ships nothing addressed to a named company (Decision 5).
7. **Overlays change the clock (F7).** HIPAA access (30 days), FERPA (45 days) and PHIPA (30 days, deemed refusal) can govern instead of, or as well as, the omnibus regime. The view shows fired overlays as separate rows and does not fold them into one deadline. Displacement (S4) is printed, not computed, as ADR-0004 decision 8 does for the floor.

## Independent Grill 2026-12-23

**Verdict: not ready to accept.** Nothing is implemented, and this ADR's own Dogfood section must run before acceptance. Findings only, no fixes (the grill and the fix are separate passes). Checked against the data and CI at `71c516d`.

1. **G1 — The clock starts at the wrong event.** `--sent` starts the count, but the law counts from *receipt* (our own GDPR, CCPA and PIPEDA cells say so). Identity checks can also pause it. A requester who counts from sending escalates early, which is the harm F1 names.
2. **G2 — The Australian dogfood case cannot pass.** `au-apps` stores an unconditional `response_days = 30`; that it binds agencies and not organisations is only in the prose of `text` and `doubt`. The view would print a (flagged) due date for a company, the very error Context 1 criticises in the toolkit.
3. **G3 — The Semgrep control cannot fire.** All three existing rules are `languages: [rust]` and CI runs them over `code/crates/` only. `tools/subrosa.py` is never scanned, so "no network, no writes" has no control behind it.
4. **G4 — Personal data does leave the process.** Decision 5 says fields are never written to disk, but it fills them by command-line flags, which land in shell history and the process list. F2 also allows `--out`, which contradicts "never written to disk by the tool".
5. **G5 — Export version collision.** The ADR moves `format_version` 1.1 to 1.2; 1.2 is already in use for the floor's `conditional` tier.
6. **G6 — Which law applies to an old request is undefined.** Decision 1 reads law "as of" a date without saying whether that is the sent date or today. ADR-0012 chose the event date.

## Enforcement

1. `tools/validate.py` → `check_data()`: `response_unit` is required wherever `response_days` has a value; `extension` is in the same unit; no `leverage` output path reads a cell outside the as-of fold.
2. `tools/tests/test_subrosa.py`:
   - `deny_month_as_30_days`: GDPR, sent 2027-01-31: the month ends 2027-02-28, a Sunday, so the request is due 2027-03-01 (not 2027-03-02, which 30 days would give)
   - `deny_number_from_numberless`: `jp-appi` yields no due date
   - `deny_unflagged_verify`: a `VERIFY` cell's date carries its flag in JSON
   - `deny_stale_without_flag`
   - `deny_folded_floor_moved`: the floor is unchanged by the unit fields
3. Semgrep: no network imports or socket calls in the leverage code path; no writes without `--out`.
4. `taxonomy/conflicts.toml`: C9 present; `subrosa-crypto-erase` declares C9 and C9 names the crate.

## Dogfood (to run before Accepted, not asserted)

- `leverage --markets eu,uk --rights access,erasure --sent 2026-12-13` produces an export-first letter that names the Information Commission (not the ICO) for UK and an Art. 12(3) one-month clock.
- `leverage --markets au` prints *reasonable period* for organisations and no due date.
- `leverage --markets jp` prints "without delay", the two-week wait before suit, and no due date.
- The fold over all records matches `floor` before the unit migration.

## Output Schema Impact

**Schema Change Type:** additive — three A6 fields (`response_unit`, `extension`, `extension_condition`); the A0–A12 axes are unchanged. Export `format_version` 1.1 → 1.2 (additive: per-cell unit fields; a `leverage` key in `--json` output only, not in `export`). **Awaiting operator approval:** the three fields, C9, and the day-equivalent fold rule in Decision 2.
