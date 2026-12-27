# ADR-0011 — The Leverage View (one dataset, two readers)

**Status:** Accepted (operator, 2026-12-27) · **Date:** 2026-12-13 · **Self-grilled:** 2026-12-13 · **Independently grilled:** 2026-12-23, twice (sections below) · **Rewritten:** 2026-12-24 to the operator's decision of 2026-12-23: compute no dates and change no data format · **Build reviewed independently:** 2026-12-24, eight findings, and 2026-12-27, eleven more on those fixes; all answered (sections below). The second round of fixes has had no independent review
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

4. **"One month" is stored as `30`.** GDPR Art. 12(3) gives one *month*, not 30 days. `response_days = 30` folds correctly, but a date computed from it can be a day early or a day late. ADR-0004 F4 (normalization is lossy) named this kind of loss. It was harmless while the number was only folded, and it stops being harmless once the number becomes a date. This is one reason the view computes no date (Decision 4).

Forces: ADR-0001 (no dependencies); ADR-0004 (axes A0–A12 are frozen; additive fields need operator approval; no stored state); and the suite is not legal advice. A requester view is more advice-shaped than anything the suite has shipped so far.

## Decision

1. **Leverage is a view, not a dataset.** `subrosa.py leverage` is a read-only derivation over cells that already exist, like `scope`, `floor` and `diff`. It adds no stored fact about any law. Input: `--markets` (as in `scope`), optional `--rights` (a subset of the `A6.rights` enum) and optional `--data` (as in `scope`, so that sector laws such as PHIPA and HIPAA can be shown). For each regime in scope, the output is:
   - the rights recorded (`A6.rights`), and which of the rights asked for are not recorded there
   - what the record says about response time (`A6.response_days`), as its text
   - the record's other notes on rights (`A6.note`)
   - where to complain (`A1.authority`)
   - for each of these: evidence grade, `checked` date, citation and source
   - `--json` and `--md` as elsewhere

2. **Everything is read as of today** (or `--as-of`), including where to complain: a request made before a regulator was replaced goes to its successor (R5). Rights that are enacted or proposed but not in force are listed apart, as changes ahead.

3. **No data format change.** No new key, field, entity or conflict, and the export's format is the same. The list of places gains one entry, Virginia (see Consequences).

4. **No date is computed, and the stored number is never shown.** `response_days` is a number made for the floor. It has lost the unit (GDPR's month), the right it covers (Vietnam's 10, 15 and 20 days) and the organisation it binds (Australia's agencies). The view prints the cell's text, which keeps all three, and leaves the number out of the JSON as well. There is no flag for a sending or receiving date.

5. **Steps before complaining are shown as the record's text, not listed.** Several laws want an internal appeal or a grievance first (India, the US states, the UK), and the records say so only in prose. The view prints that prose in full with every regime and says that the steps are not held as data. It does not search the text for them: a search that misses one would tell the reader there is none.

6. **What a variant inherits is marked.** Where a variant (`us-states/co`) has no cell of its own, the view shows the base record's cell and says so: it was read for the base law, not for this one (R6). A letter never cites an inherited article number, since it belongs to another law: a Colorado letter would otherwise cite the Virginia Code. A variant's letter always carries the variant's own law name, and a coming change to the base law is marked in the same way, so that a federal bill is not read as a change to Quebec's law.

7. **Letters are a rendering, not a store.** `leverage --letter --rights ...` prints a request letter to stdout, from a CC BY template in `taxonomy/letters/`, with the laws, citations and authorities filled in from cells.
   - Name, contact, account and organisation are blanks the requester fills in afterwards in their own editor. No flag accepts them, because a flag's value stays in the shell history and shows in the process list (G4). The command has no option to write a file.
   - It asks the organisation to confirm the day it received the request and the date by which it will answer. The organisation then states the deadline, and the tool does not guess it.
   - If the request asks for erasure and also for access or portability, it asks for the copy first and the deletion afterwards (EDPB Guidelines 01/2022 v2.1, para. 39 and Example 6, for access; the same reason holds for portability).
   - `--rights` is required, since a letter that asks for every right at once is not a request anyone means.
   - It cites only a law whose record lists the right. What is left out, and why, is printed above the letter.
   - A bare country code (`us`, `ca`, `eu`) also reaches laws of single places in it. A line above the letter says so for each one it names, with the narrower codes to use instead.
   - The suite ships no company-specific letters, contacts or branding. Records about companies are deferred to their own ADR.

8. **The view does not decide that a right applies.** The same rule as ADR-0004 F9 applies: whether the requester is a protected person, and whether the counterparty is a covered organisation, is a legal judgment. Every output opens with the not-legal-advice line and a line naming what the reader must confirm.

9. **Refusal is shown as well as rights.** If a view shows only the requester's levers, the suite becomes advocacy. Every output says that the organisation may have grounds to refuse, charge or ask for proof of identity, and that the records do not hold those grounds as data. Structuring them is left to a later ADR.

10. **The command comes first; the site page waits.** A "Using your rights" page reaches the widest and least expert audience. It is added after the command has been used and reviewed, in a change of its own.

11. **Out of scope:** computed dates, response periods per right as data, a conflict entry for access against erasure (R4), counterparty records and policy-change alerts, and sending, tracking or reminders (a mailer would make Subrosa hold personal data, see F2).

## Considered Options

- **A read-only view over existing cells, text only — chosen.** No second dataset, no drift, and every value the requester sees is graded and dated. The cost: the reader has to read a sentence instead of a date.
- **Computed due and complaint dates, from four new keys on the response cell** — rejected 2026-12-23, after two reviews. The keys could not hold rules the records already contain (R1, R2), and a date that is wrong has a victim (F1). It would also need a calendar per country to be right.
- **Hand-written requester templates per regime, as the toolkit does** — rejected. It repeats the failure in Context 1–2: the templates rot when the law moves, and nothing in CI notices.
- **A separate requester dataset** — rejected. It would be two sources for one fact, and they would disagree within a quarter.
- **Fork or vendor the CC0 toolkit** — rejected as a base, kept as input. Its sequencing insight is credited in the template. Its numbers are not imported.
- **Do not print the suite-graded notes, since some contradicted their own record** — rejected. Four notes (Switzerland, Malaysia, Singapore, Vietnam) said "response clock not located" beside a cell that has one, and the UAE's said it beside a cell recording that the law sets none. The record pages print the same notes, so hiding them here would leave the error there. The notes were corrected, and a test refuses the contradiction.

## Consequences

Easier: "what can I ask for, and who do I complain to" becomes one command with sources. Subrosa becomes useful to people who will never build a system. The requester's side also turns every stale cell into a visible, consequential error, which strengthens the currency incentive.

Harder: the letter template is prose that must stay true for every regime. The suite now has an advice-shaped output aimed at non-experts.

Two states changed for every command that takes `--markets`. `us-ca` now also selects `us-ca-ccpa`, and `va` or `us-va` also selects `us-states`, whose base is Virginia's act (a `[place.va]` entry in the schema, as Ontario has). Each used to select only the state's breach statute, so `scope --markets us-ca` left out the CCPA without saying so. No other code selects a different law. Two outputs changed beside the selection: `scope --markets us` lists Virginia among the places in scope, and `breach --markets va` says that `us-states` records no breach clock.

## Security Considerations & Mitigations

1. **A wrong date has a victim (F1).** A requester who escalates early is rebuffed, and one who escalates late may be out of time. Mitigation: Decision 4. The view does not say when to complain, and says that it does not.
2. **The tool touches personal data for the first time (F2).** It does not: the letter has blanks, and no input accepts a name (Decision 7). One test pins the complete list of flags, the command's own and those given before it. Another runs the command under a Python audit hook that reports network calls, files opened for writing, new processes, databases, the system log, and the loading of `ctypes`, `_posixsubprocess`, `dbm`'s C modules or `readline`, which can act without an event of their own. It runs every output form, with and without `--allow-stale`, and two refusals. A control for each kind shows that the hook sees it (R7). It does not report files opened for reading, and a C module that is not on its list could still act unseen. It guards against accident; it is not a sandbox against a hostile change.
3. **The view runs on stale law (F3).** If a record in scope is stale, `leverage` exits 3 unless `--allow-stale` is passed, and then marks each affected regime. Fail closed (ADR-0005).
4. **Weaponized requests (F4).** Mass or vexatious requests against small organisations are a known abuse pattern. Mitigations: Decision 9, and no batch mode. One invocation prints one letter.
5. **The letter is read as legal advice (F5).** Mitigation: Decision 8. The letter asks under each law "as far as it applies"; it does not claim that it does.
6. **Impersonation (F6).** The letter is in the first person, with no letterhead or seal, and is addressed to no named company.
7. **Overlays change the rules (F7).** HIPAA, FERPA and PHIPA can govern instead of, or as well as, the general law. Those selected with `--data` are shown as regimes of their own, and those not selected are named at the top. Which one displaces the other is not decided, and the output says so.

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

### What the rewrite of 2026-12-24 does with each finding

"Decision N" in the two sections above refers to the version they reviewed, which is in git at `2dbc044`.

| Finding | Now |
|---|---|
| G1, G2, G6, G7, R1, R2 | No date is computed and the number is not shown (Decision 4) |
| G3, R7 | Audit-hook test, with a control per kind of event (Security 2) |
| G4 | No input takes personal data, no file output (Decision 7) |
| G5 | The export does not change (Decision 3) |
| R3 | No new key |
| R4 | No C9; the letter asks for the copy first and does not make deletion wait for a confirmation (Decision 7) |
| R5 | Everything is read as of today (Decision 2) |
| R6 | Inherited cells are marked, and a letter does not cite them (Decision 6) |

### Independent review of the build, 2026-12-24

**Verdict: changes required.** Eight findings on `e6e707f`, all fixed the same day. B1 to B4 were called blocking.

1. **B1 — Iowa and Utah letters named the Virginia act**, because their own rights cells sit under the base record's instrument. A variant's law is now always its own name.
2. **B2 — Federal bills were listed as changes to Quebec's law.** Changes inherited from the base are marked.
3. **B3 — Virginia could not be reached by its code,** and the view said its rights were "not located".
4. **B4 — The flag test read the help text** and missed short flags and positional arguments. It now reads the parser.
5. **B5 — The audit hook missed `ctypes`, `_posixsubprocess` and the system log.** Added, each with a control.
6. **B6 — Two tests passed with their subject broken:** a stored number in the changes ahead, and the line saying that HIPAA was left out of the letter. Undoing each safeguard afterwards found a third, the line naming sector laws not selected.
7. **B7 — The automated-decision request assumed the GDPR's human review,** where US state laws give an opt-out. It now asks for whichever the law gives.
8. **B8 — Missing warnings:** a regulator read for another law or marked VERIFY now has a line above the letter; a sector law says that it may displace the general one; India says that its rights are not in force yet, not that they were not located, and names its Board; Alberta and British Columbia together are no longer headed "Alberta PIPA".

The reviewer compared the breach report before and after across 296 cases, and only `us-ca` differed. It did not check whether the records' legal content is right.

### Independent review of those fixes, 2026-12-27

**Verdict: changes required, nothing blocking.** Eleven findings on `469bf9f`, read as it stood at `a5c3019`. Each was reproduced, or read in the code and then shown by a test that failed, before it was fixed.

1. **C1 — The audit hook missed `dbm` and `readline`,** which write files without an event. Added, each with a control.
2. **C2 — The flag test read only the command's own parser,** so a `--your-name` given before `leverage` passed it. It now reads both.
3. **C3 — The mark on an inherited change said "not" for the variant,** but a base note does reach the variant once in force. It now says which law the text was read for, and to check.
4. **C4 — The test of that mark passed with every inherited change hidden.** It now counts the lines.
5. **C5 — A bill alone made an unread record say "No right is in force".** Only enacted law does now. No record was affected. Three parts of the B8 fix had no test, and have one.
6. **C6 — "Changes ahead (not law yet)" stood above enacted law.** It is now "not in force yet", in `breach` as well.
7. **C7 — A letter for `us` cited the Virginia and California acts for anyone in the US without a line of its own.** See Decision 7.
8. **C8 — Nigeria's act was printed with half a bracket.** Fixed. The names for Malaysia (act and guidelines together) and India (a description of the provisions) are the records' own instrument names and are left, like the one for Virginia.
9. **C9 — A law not yet in force lost its start date** when B1 took the date out of its name. The view prints it again. In the JSON, `law` for a state's breach statute is only the state's name; left, since the view and the letter never print it.
10. **C10 — The audited run left out `--md`, a letter as JSON, and `--allow-stale`.** Added.
11. **C11 — Three sentences here were wrong or could not be checked:** the count of state codes, "selects anything different", and the 392 views in Dogfood. Corrected, and the sweep is now a test.

The reviewer undid 19 parts of the fixes and four survived; all four now fail a test. After this round, 19 faults (each fix undone, and each of the reviewer's gaps put back, except reading a file outside the repo, which the hook does not claim to see) were put into copies one at a time. Each failed the test meant for it, and an unchanged copy passed.

**Accepted 2026-12-27** by the operator, knowing that the C1 to C11 fixes have had no independent review of their own, that `[place.va]` was added during the B3 fix without asking first, and what C8 and C9 leave as it was.

## Enforcement

`tools/tests/test_subrosa.py`, class `Leverage`:

- `test_deny_a_date_or_a_day_count_as_data`: no regime's report holds the stored number or a due date
- `test_australia_shows_who_the_period_binds`: the text names organisations as well as agencies, with its doubt
- `test_deny_silence_where_the_law_sets_no_period`: Japan prints "without delay"
- `test_deny_inherited_cell_shown_as_the_variants_own` and `test_deny_a_letter_citing_another_laws_articles`
- `test_deny_a_right_dropped_without_a_word`: a right asked for and not recorded is named, in the view and above the letter
- `test_deny_a_variants_letter_naming_the_base_law` and `test_deny_a_change_to_the_base_law_shown_as_the_variants`
- `test_rights_not_yet_in_force_are_only_changes_ahead`
- `test_deny_a_bill_making_an_unread_record_say_no_right_is_in_force` and `test_deny_enacted_law_called_not_law`
- `test_letter_flags_a_regulator_that_is_doubted_or_inherited`
- `test_letter_for_a_whole_country_flags_the_law_of_one_place`
- `test_every_regime_prints_in_every_form`: the sweep in Dogfood
- `test_copy_comes_before_deletion`
- `test_deny_network_files_and_processes`, with `test_the_audit_hook_sees_each_kind_of_event` as its control
- `test_deny_a_flag_for_personal_data`: the complete list of flags, before and after the command's name
- `test_deny_stale_record_without_override`
- `test_deny_a_note_that_contradicts_its_own_record`

## Dogfood (run 2026-12-24)

- `leverage --markets eu,uk --rights access,erasure --letter`: asks for the copy before the deletion, names the Information Commission for the UK, cites GDPR Arts. 15-18 and 20-22, and gives the UK law without article numbers, because the record's rights cell was read for the EU text.
- `leverage --markets au --rights access,erasure`: prints *reasonable period* for organisations beside the agencies' 30 days, with the record's doubt, and says that erasure is not recorded.
- `leverage --markets jp`: prints "without delay" and the two-week wait before suit.
- `leverage --markets on --data health`: shows PHIPA beside PIPEDA, each with its own regulator.
- `leverage --markets us-co,us-ca`: showed two flaws, both fixed. `us-ca` did not reach the CCPA, and Colorado's inherited cells carried a bare `[primary]` grade earned by Virginia's text.
- Every regime (98), with no data class and with all of them, repeated 2026-12-27: 588 views (text, Markdown and JSON) and 1,960 letter requests, one per right. 549 letters were printed and 1,411 refused because no law in scope lists the right. None held an unfilled `$name` or, for a US state, the Virginia act.

## Output Schema Impact

**Schema Change Type:** none. No change to the taxonomy schema, the records' format or the export. `leverage --json` is a new output and carries no version, like `scope --json`.
