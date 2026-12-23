# ADR-0011 — The Leverage View (one dataset, two readers)

**Status:** Proposed · **Date:** 2026-12-13 · **Self-grilled:** 2026-12-13 (7 findings below; independently grilled 2026-12-23, verdict: not ready; design corrected the same day and reviewed again, verdict: the data format is not ready to approve (sections below). Nothing is built. Operator decision 2026-12-23: compute no dates and change no data format; Decisions 1, 2, 3, 5 and 10 are to be rewritten to match. That rewrite, the build, its dogfood and operator sign-off are still owed before Accepted, per ADR-0000 rules 2 and 5)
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

1. **Leverage is a view, not a dataset.** `subrosa.py leverage` is a read-only derivation over cells that already exist, like `scope`, `floor` and `diff`. It adds no stored fact about any law. Input: `--markets` (as in `scope`), optional `--rights` (a subset of the `A6.rights` enum) and optional `--received YYYY-MM-DD`, the day the request reached the organisation. There is no `--sent`: the law counts from receipt, so a sending date gives no due date (G1). For each regime in scope, the output is:
   - rights available (`A6.rights`)
   - for each right, the response period, and with `--received` the dates in Decision 10
   - where to escalate (`A1.authority`)
   - each value's evidence grade, `checked` date and source, as in `floor --provenance`
   - `--json` and `--md` as elsewhere

   Law is read as of the day of receipt, or today without one, as ADR-0012 does with the discovery date (G6). Currency (`STALE`) is always judged as of today. The output states the date used.

2. **Four optional keys on the existing `A6.response_days` cell, and no new field** (operator approval required). `value` stays the number the floor folds, so the floor, the site and the export's existing values do not move, and no day-equivalent rule is needed.

   | Key | Meaning | Example |
   |---|---|---|
   | `covers` | The rights this period applies to, from the `A6.rights` enum | Vietnam: access, rectification, portability |
   | `months` | The period as the law states it, when that is months. `value` must equal months × 30 | GDPR: 1 |
   | `extension` | How far it can be extended, in the same unit. `0` means the law gives none; no key means not recorded | GDPR 2 (months), CCPA 45, Quebec 0 |
   | `entity` | The only kind of organisation it binds, from `[entities]`, with one new entry, `government-agency` | Australia |

   **One number per law is not enough (G7).** Vietnam gives 10 days for access, 15 for objection and 20 for deletion; Malaysia's 21 days are for access and correction only; California's 45 days do not cover opt-outs. The view gives a date only for a right listed in `covers`. For any other right it prints the cell's text and says that no period is recorded for that right. A cell without `covers` gives no date at all, so a missing key cannot produce a wrong date.

   Of the 19 cells with a number, the text of 7 already says which rights it covers (`au-apps`, `br-lgpd`, `ca-on-phipa`, `kr-pipa`, `my-pdpa`, `th-pdpa`, `vn-pdpl`). The other 12 are read against their source before they get the key.

   With `entity`, the view prints who the period binds, and gives no date unless the reader says the organisation is one (`--entity government-agency`) (G2). The floor keeps Australia at 30 days, which is stricter than the law for a company; the cell's `doubt` already says so.

3. **Ordering is a conflict: add C9, "Access vs erasure in one request"** (`kind = "tension"`). Side A: `A6.rights has access`. Side B: `A6.rights has erasure`. Both sides fire in nearly every omnibus regime, and that is the point: it is a design condition for controllers and a sequencing instruction for requesters. Resolution text: the controller freezes processing, delivers the export, then erases after delivery is confirmed. `subrosa-crypto-erase` gains a `system_must` line: *the key must not be destroyed while an access request covering the same subject is open.* The crate and the conflict declare the link on both ends, per the ADR-0004 second addendum.

4. **No number is invented.** Where a regime has no fixed period, the view prints the cell's text ("without delay"), any other fixed period the record holds (Japan: the two-week wait before suit), and no due date. Where a clock comes from guidance or practice and not from law (China's 15 working days from a recommended standard), the view does not use it. A `[VERIFY]` or `[UNVERIFIED]` cell yields a due date only with the flag printed beside it, in every format, the JSON included.

5. **Letters are a rendering, not a store.** `leverage --letter` prints a request letter to stdout. It is built from a CC BY template in `taxonomy/letters/` with statute anchors and authority filled in from cells. Personal fields (name, email, account identifiers) and the organisation's name are blanks the requester fills in afterwards, in their own editor. No flag accepts them, because a flag's value stays in the shell history and shows in the process list (G4). The tool never sees them, and it has no option to write a file. The suite ships no company-specific letters, contacts or branding. Records about specific companies (vendor entities, privacy contacts, retention clauses, controller-or-processor role by product tier) are a different kind of record. They are deferred to their own ADR.

6. **The view does not decide that a right applies.** The same rule as ADR-0004 F9 applies: whether the requester is a protected person, and whether the counterparty is a covered controller, is a legal judgment. Every output opens with the not-legal-advice line and an applicability line naming what the reader must confirm (residence or establishment, entity thresholds, the counterparty's role).

7. **Refusal is shown as well as rights.** If a view shows only the requester's levers, the suite becomes advocacy. Every regime prints that the organisation may have grounds to refuse, charge or ask for proof of identity, and that the records do not hold those grounds as data yet. The regime's `A6` notes are printed with it, since several state them in prose. Structuring the grounds is left to a later ADR.

8. **The command comes first; the site page waits.** A "Using your rights" page puts dates in front of the widest and least expert audience. It is added after the command has been dogfooded and reviewed, in a change of its own.

9. **Out of scope:** counterparty (vendor) records and policy-change alerts (future ADR); the AI-tool residue reference (prose, `skills/metadata-hygiene/references/`, no ADR needed); sending, tracking or reminders (a mailer would make Subrosa hold personal data, see F2); periods that differ by right as separate numbers (Vietnam's 15 and 20 days stay in the cell's text).

10. **Dates err late, never early.** Someone who complains too early is turned away (F1), so the view never prints a complaint date before the period has certainly ended. For each covered right it prints:
   - **Answer due by:** the day of receipt plus the period. A month ends on the same date of the next month, or on its last day if there is no such date (received 31 August, due 30 September).
   - **Complain from:** the day after. If the due date falls on a Saturday or Sunday, the due date first moves to Monday. This is the rule for GDPR and is applied to every regime, because it can only make the date later. Public holidays are not known to the tool, and the output says to allow for them.
   - **If they told you in time that they need longer:** the same two dates with the extension added, counted from receipt.
   - A line saying that an identity check or a request to clarify can pause the period, so the dates hold only if there was none.

   Source for GDPR: EDPB Guidelines 01/2022 v2.1, paras. 157-161 (receipt, pause, Regulation 1182/71, last day of a shorter month, next working day), read 2026-12-23. For the UK, the record's own Art. 12A note holds the pause.

## Considered Options

- **A read-only view over existing cells, with four optional keys on the response cell — chosen.** No second dataset, no drift, and every value the requester sees is graded and dated.
- **Hand-written requester templates per regime, as the toolkit does** — rejected. It repeats the failure in Context 1–2: the templates rot when the law moves, and nothing in CI notices. That is the failure ADR-0004 removed.
- **A separate requester dataset** — rejected. It would be two sources for one fact, and they would disagree within a quarter.
- **Fork or vendor the CC0 toolkit** — rejected as a base, kept as input. Its letter structure and its sequencing insight are worth crediting in `taxonomy/letters/`. Its numbers are not to be imported.
- **Leave `response_days = 30` and caveat GDPR in prose** — rejected. A date engine that is right only when someone reads a footnote is the false assurance this suite exists to condemn.

- **Store GDPR's period as `value = 1, unit = months` and fold a day-equivalent** (this ADR's first design) — replaced 2026-12-23. It changed what an existing number means for every reader of the export, and needed a new fold rule, to record one cell's unit.
- **Separate numbers per right** — deferred. It is the full answer to G7, but it changes how cells are keyed and folded. `covers` prevents the wrong date now.

## Consequences

Easier: "how long do they have and who do I complain to" becomes one command with sources. Subrosa becomes useful to people who will never build a system, which widens the audience the operator asked for. The requester's side also turns every stale cell into a visible, consequential error, which strengthens the currency incentive.

Harder: date arithmetic across calendars and working-day rules becomes a maintained surface with its own tests. Letter templates are prose that must track statute anchors. The suite now has an advice-shaped output aimed at non-experts.

## Security Considerations & Mitigations

1. **A wrong date has a victim (F1).** A requester who escalates early is rebuffed, and one who escalates late may be out of time. Mitigations: Decision 10 (dates err late); `covers` and `entity` (no date for a right or an organisation the period does not name); the statutory text beside every date. The view does not compute the requester's own time limit for complaining or suing, and says so: a record that holds one in prose (Chile's 30 working days) prints it as text.
2. **The tool touches personal data for the first time (F2).** It does not: the letter has blanks, and no input accepts a name (Decision 5). A test runs `leverage` with a Python audit hook that fails on any network call, any file opened for writing and any new process, with a control showing that the hook catches a command that does write (G3). The Semgrep rules are not used for this: they are Rust-only and CI runs them on `code/crates/`.
3. **The view runs on stale law (F3).** The same currency rule as the fold applies. If a record in scope is `STALE`, `leverage` exits non-zero unless `--allow-stale` is passed, and then it prints the staleness on every affected line. Fail closed (ADR-0005, "fail closed on security decisions").
4. **Weaponized requests (F4).** Mass or vexatious requests against small controllers are a known abuse pattern. Mitigations: Decision 7 (refusal shown beside rights). There is no batch mode. One invocation is one regime set and one letter.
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

## Design correction 2026-12-23

| Finding | Correction |
|---|---|
| G1 | `--received` replaces `--sent`; pauses are stated (Decisions 1 and 10) |
| G2 | `entity` on the response cell (Decision 2) |
| G3 | An audit-hook test on the Python command replaces the Semgrep rule (Security 2) |
| G4 | No input takes personal data, and there is no `--out` (Decision 5) |
| G5 | The export moves from 1.3 to 1.4 |
| G6 | Law as of the day of receipt (Decision 1) |

Found while correcting it: **G7 — One period per law, but many laws set it per right.** The first design would have told someone in Vietnam to complain about a deletion request after 10 days, when the law gives 20. Corrected with `covers` (Decision 2).

### Independent review of the corrected design

**Verdict: the data format is not ready to approve.** The missing-key rule is safe, but the four keys cannot hold rules the records already contain. R1 to R4 were checked against the records and the EDPB text on 2026-12-23; the rest are as the reviewer reported them.

1. **R1 — A complaint date computed from one period is wrong in several regimes.** Thailand counts from a complete and valid request, after up to 15 days to verify it (`th-pdpa`). In India the 90 days is the grievance period, and grievance comes before the Board (`in-dpdpa`). US state laws have an appeal stage, answered within 60 days (`us-states`). UK controllers must handle complaints themselves, and the month runs from the "relevant time" (`eu-gdpr-uk/uk`).
2. **R2 — An extension is not always a number.** Alberta and British Columbia allow longer with the Commissioner's permission. In Singapore the organisation may name its own date.
3. **R3 — `entity` duplicates `state-organ` and is not needed.** Leaving `covers` off `au-apps` gives the same safety.
4. **R4 — C9's resolution goes beyond its source.** EDPB Guidelines 01/2022 para. 39 and Example 6 support "give access first and delete the data afterwards". They do not support waiting for the requester to confirm delivery, which could make the erasure late.
5. **R5 — Where to complain must be read as of today,** not the day of receipt: a request made before a regulator was replaced goes to its successor.
6. **R6 — Variants inherit the base's keys,** so a state whose act was not read would show Virginia's.
7. **R7 — The audit hook** trips on Python's own cache files and misses SQLite; it needs a control per kind of event, and a test that no flag accepts personal data.

## Enforcement

1. `subrosa.py check`: the four keys are legal only on `A6.response_days`; `covers` names rights the same record and scope hold; `value` equals `months` × 30; `entity` is in `[entities]`; `extension` is zero or more.
2. `tools/tests/test_subrosa.py`:
   - `deny_month_as_30_days`: GDPR, received 2027-01-31: the month ends 2027-02-28, a Sunday, so the answer is due 2027-03-01 and the complaint date is 2027-03-02
   - `deny_date_for_a_right_not_covered`: Vietnam, erasure: no date
   - `deny_date_without_covers`: a cell without the key gives no date
   - `deny_agency_period_for_a_company`: `au-apps` gives no date without `--entity government-agency`
   - `deny_number_from_numberless`: `jp-appi` yields no date
   - `deny_complaint_date_before_the_period_ends`: every regime, every day of two years
   - `deny_unflagged_verify`: a doubted or `VERIFY` cell's date carries its flag in text and JSON
   - `deny_stale_without_flag`
   - `deny_folded_floor_moved`: the floor is identical before and after the keys are added
   - `deny_leverage_touching_network_or_files`: the audit hook, with its control
3. `taxonomy/conflicts.toml`: C9 present; `subrosa-crypto-erase` declares C9 and C9 names the crate.

## Dogfood (to run before Accepted, not asserted)

- `leverage --markets eu,uk --rights access,erasure --received 2026-12-13 --letter` produces an export-first letter that names the Information Commission (not the ICO) for the UK, and the view gives 2027-01-13 as the due date.
- `leverage --markets au --received 2026-12-13` prints *reasonable period* for organisations and no due date.
- `leverage --markets jp` prints "without delay", the two-week wait before suit, and no due date.
- `leverage --markets vn --rights access,erasure --received 2026-12-13` dates access and does not date erasure.
- The floor over all records is identical before and after the keys are added.

## Output Schema Impact

**Schema Change Type:** additive. Four optional keys on the `A6.response_days` cell (`covers`, `months`, `extension`, `entity`), one new `[entities]` entry (`government-agency`) and one conflict (C9). No new field, no change to any fold, and axes A0–A12 are unchanged. Export `format_version` 1.3 → 1.4 (the four keys; the view itself is not exported). **Awaiting operator approval:** the four keys, the entity, C9 and the version.
