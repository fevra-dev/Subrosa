# ADR-0004 — Structured-Cell Taxonomy (records as data, state as derivation)

**Status:** Accepted (operator, 2026-11-13) · **Date:** 2026-11-12 · **Self-grilled:** 2026-11-12 (8 findings below; independent `grill-with-threat-model` pass and operator sign-off still owed before Accepted, per ADR-0000 rules 2 and 5)
**Supersedes:** — · **Superseded-by:** —
**Numbering:** ADR-0003 is reserved by ADR-0002 for the system-scoped primitives (`lockbox`, `retain`, `auditlog`).

## Context

On 2026-11-12 every one of the 29 records was past the Currency Protocol's one-quarter limit and CI was green. Fourteen of the sixteen records migrated so far were wrong or incomplete on the day they were stamped current. The first four:

- `jp-appi`, stamped 2026-07-17, did not know Act No. 56 of 2026 was promulgated that same day; A9 said "no age threshold" (an under-16 rule is now enacted); A0 denied direct extraterritorial reach (Art. 171 provides it); several anchors used pre-2022 article numbers.
- `ca-pipeda-law25`, stamped 2026-07-17, said no PIPEDA replacement was tabled (Bill C-36: 2026-06-15) and that C-15 was at third reading (royal assent: 2026-03-26).
- The same record carried `test_type: necessity + non-indiscriminate`, a value outside the frozen A3 enum, with nothing to catch it.
- `eu-gdpr-uk`, stamped 2026-07-17, told readers to treat UK GDPR identically to EU GDPR; the Data (Use and Access) Act 2025 had amended it on 2026-02-05 (new lawful basis, Arts. 22A–22D, transfer test).
- `us-ca-ccpa` carried two more off-enum values (`none-specific`, `regulatory risk-assessment`).
- The four overlays: `us-coppa` still called the 2025 Rule amendments "proposed" three months after their compliance date; `us-il-bipa` described per-scan damages accrual two years after SB 2979 ended it; `us-hipaa` omitted the pending Security Rule NPRM; `ca-on-phipa` knew one of three penalty decisions.

These are one defect. A cell holds a single value, but law is a function of time; and `Current as of` is an asserted date with nothing binding it to evidence. Around that, the suite keeps six state machines in prose: record depth (STUB/SCAFFOLD/FULL), cell verification (not located / `[UNVERIFIED]` / `[VERIFY]` / verified), statute lifecycle (only "superseded" has a representation), derived-artifact freshness, conditional enforcement tags, and instrument status. Each is hand-maintained, so each can disagree with the facts.

Forces: ADR-0001 (no dependencies); the records are cited by path from nine skills; the A0–A12 axes are frozen and must not change; the suite has to be usable by people who do not run Claude Code.

## Decision

1. **A record is data.** `taxonomy/data/<id>.toml` holds *instruments*, *watches* and *cells*. `taxonomy/schema.toml` types the frozen axes: every field has a type, an enum where applicable, and a `join`. The axes themselves are unchanged.
2. **A cell is one dated, sourced claim:** `(scope, axis, field) → value`, under an `instrument`, valid `from`/`until` (or `from_by` when commencement is enacted but not yet fixed), with `evidence` ∈ primary / secondary / suite / none, a `source`, a `checked` date, and an optional `doubt`.
3. **No state is asserted; all of it is derived.** (A cell may also say `absent = true`: the regime was read and has no such rule. That counts as located and never enters the fold.)
   - instrument state = f(its dates, today) → bill / enacted / in-force / dead / superseded
   - cell state = f(instrument, interval, today) → proposed / pending / in-force / expired
   - verification = f(evidence, doubt) → the evidence grade, `[VERIFY]`, `[UNVERIFIED]`, or *not located*
   - currency = the **oldest** `checked` across live instruments and watches
   - depth = f(required-field coverage)
   A cell with a future `from` goes live when the clock reaches it. Nobody edits anything.
4. **Currency and verification are different questions and get different dates.** A watch or instrument `checked` answers "is this still the law?"; a cell `checked` answers "did we read it correctly?". The prose header conflated them ("Current as of … (verification pass)").
5. **The record page is generated** (`tools/subrosa.py render`) at the path the skills already cite, deterministically (no dependence on today's date). CI fails if the page differs from its data, so the page cannot be hand-edited and `Current as of` cannot be bumped by typing.
6. **The floor is a fold.** `subrosa.py floor` joins in-force cells through each field's `join` (rank / min / max / any / union). Proposed and pending cells never enter it; they appear in `horizon`. Conflicts (C1–C8) are not derivable and stay hand-authored.
7. **Strangler migration.** A record with a data file is structured; the rest stay prose. `--floor.md`, `--conflicts.md` and `--arch-rollup.md` remain hand-authored and authoritative. The fold must first reproduce the hand-derived Tier-1 floor (it does, as of 2026-11-12 — pinned by a test); `--floor.md` is generated only once the Tier 2–3 records behind its extension column are structured too. The CLI prints the coverage on every fold.
8. **Sectoral overlays reuse the cell.** A `kind = "sectoral"` record has a `[trigger]` (S0: data classes × where × entity text), enforcement as ordinary A1 cells (S1), its own spine and lists on axes S2 and S5, `[[interaction]]` entries (S4), and — the point — **its S3 overlay map is ordinary cells on A0–A12**. An overlay stays out of the fold until it fires: either named (`--overlays us-hipaa`) or because a data class it triggers on is in play in a selected jurisdiction (`--data health`). A fired overlay joins as one more regime, so it can only harden the floor. Displacement (PHIPA displaces PIPEDA in Ontario) is recorded in S4 and deliberately **not** folded: the design floor stays conservative.
9. **Sweeps are an agenda, not a date.** `subrosa.py sweep` derives the worklist (overdue checks, commencements in the look-ahead window, flagged cells, unstructured records); `.github/workflows/currency.yml` runs it weekly and opens one tracking issue; `.fable/04-currency-sweep.md` is the protocol an agent or a person follows to close it.
10. **Out of scope for schema 2.0:** a machine-readable conflict register and the arch-rollup percentage.

## Considered Options

- **Structured cells in TOML, stdlib engine — chosen.** `tomllib` is in the standard library from 3.11; native dates; comments; diffs read cleanly in review.
- **YAML front-matter in the existing markdown** — rejected: no stdlib parser (ADR-0001), and prose would remain the source of truth.
- **JSON** — rejected as the authoring format (no comments, no dates); it is the *output* format (`--json`).
- **SQLite** — rejected: binary diffs defeat review, which is the suite's verification method.
- **Keep prose, add a stricter linter** — rejected: a linter cannot tell that a date is unsupported or that a value has a successor already enacted.

## Consequences

Easier: "who has a child-age rule" is a query; an enacted-but-pending amendment is representable; a sweep is a set of dated, sourced watch findings; a floor for a chosen set of regimes is one command with JSON out; non-Claude tooling can consume the suite. Harder: prose nuance must fit a `text` field or a `note`; migration is manual and each record must be re-read against its source; two encodings coexist until migration ends.

## Security Considerations & Mitigations

1. **`checked` is still typed by a human or an agent (F1).** A date and a URL can be entered without opening the URL. Reduced, not eliminated: one unfalsifiable date per record became one falsifiable claim per watch (URL + finding). Future hardening: store a content hash or archive URL per check.
2. **An undeclared watch is invisible (F2).** Currency is the minimum over *declared* checks; the Japanese amendment was missed because nothing was watching for it. Mitigation: every live instrument is itself a mandatory dated check ("has this been amended?"). Residual: the sweep must actually search for amendments.
3. **Secondary sources disagree (F3).** Two firm notes gave different C-36 penalty figures. The grade is recorded per cell, the disagreement is carried as `doubt`, and the fold flags any floor set by a flagged cell.
4. **Normalization is lossy (F4).** `necessity + non-indiscriminate` collapses to `necessity`; Japan's 30-day confirmed report normalizes to 720 h and hides the 3–5-day preliminary report. Mitigation: the nuance lives in `text` on the same cell; consumers of the fold must read it.
5. **A partial fold understates the floor (F5).** Over Japan and Canada alone the breach clock folds to 720 h; with GDPR in the fold it is 72 h. Mitigation: decision rule 7 and the coverage note on every fold. With Tier 1 structured the fold matches the hand floor on every comparable row, but 26 records (all sectoral overlays among them) are still outside it — **`--floor.md` remains the floor to design to.**
6. **Generating a page overwrites hand-authored prose (F6).** Mitigation: migrate with the old page open, carry prose into `text`/`summary`, record corrections in `.fable/reconciliation-log.md`; git history keeps the original.
7. **Enforcement and data change together (F7, cf. ADR-0002 F9).** `taxonomy/schema.toml`, `tools/subrosa.py` and `tools/tests/` are enforcement files and are added to CODEOWNERS.
8. **Clock skew (F8).** An author in JST can date a check "tomorrow" relative to a UTC runner; the future-date rule allows one day of slack.

9. **The tool cannot decide the entity half of S0 (F9).** Whether you are a covered entity, a custodian or an operator directed at children is a legal judgment. A fired overlay prints its trigger text and asks for confirmation; `--data` is a prompt to look, not a finding that the law applies. Sub-national triggers (Illinois, Ontario) match on country code only and say so in the trigger text.
10. **The A3 strictness order is a judgment (F10).** Ranking `minimum-necessary` above `necessity` and below `proportionality+necessity` follows the `us-hipaa` record's own argument, not a statute. It decides one floor row. **Approved by the operator 2026-11-12.**
11. **Instrument dates carry no evidence grade (F11).** A cell has `evidence`; an instrument's `enacted`/`in_force` dates do not. Dates typed from recall were removed wherever state could be derived without them; the well-known ones that remain (GDPR, CCPA, COPPA, HIPAA and similar) were not individually re-read. A future schema bump should let an instrument date carry a source.

12. **Bulk conversion preserves prose but not judgment (F12).** The thirteen Tier 2-3 records were converted by script: each axis's prose is kept verbatim as a note and typed cells were added from a hand-written table of normalized values. The typed values were chosen from the first lines of each axis, not from a full re-read, and eight of those records were not currency-checked - they derive as stale and say so. Each still needs the `.fable/05-record-migration.md` pass.

## Enforcement

1. `tools/validate.py` → `check_data()`: every data file validates against the schema (types, enums, declared instruments and scopes, evidence shape, no overlapping in-force intervals, no commencement date under a bill) and every generated page matches its data.
2. `tools/tests/test_subrosa.py` (stdlib `unittest`, run in CI): one `deny_*`-style test per rejection, plus the clock tests.
3. `DUE` warning when a `from_by` deadline passes with no `from` recorded; `STALE` as before, now computed from derived currency.

## Dogfood

Run this session, not asserted: all 30 live records structured (five hand-migrated omnibus records, eleven overlays, thirteen Tier 2-3 records converted with their prose preserved, and the new `us-states`); `tools/validate.py` green; 65 tests pass; `cargo test` and `clippy -D warnings` green; appending one character to a generated page fails CI; the Tier-1 fold reproduces the hand-derived floor.

## Addendum 2026-11-13 — provenance, scope, export

Three read-only surfaces over the same derived state; none adds a stored fact.

- **Provenance.** `floor --provenance` and the computed page's Evidence column report the strongest grade behind each floor value. A union is graded by its least-sourced member, so one well-cited regime cannot launder a set. A test pins the fields that still lack a primary setter; that list may shrink, not grow.
- **Scope.** `scope --markets --data` resolves market codes to regimes. A country code selects base regimes; a variant is selected only by its own code, because a variant is not always sub-national (`eu-gdpr-uk/uk`). Unknown codes and data classes are errors, never silently empty results (a typo must not read as "nothing applies").
- **Export.** `export` emits the taxonomy as JSON, shape fixed by `taxonomy/export.schema.json` and checked in tests by a small in-repo validator (no dependency). `format_version` changes on any breaking change to that shape.

Security notes: scope output is advice-shaped, so it carries the not-legal-advice line and the entity-test warning in every format; the export carries `verification` and `checked` on every cell so a consumer cannot take a flagged value for a verified one without ignoring a field. The release workflow has `contents: write` only and has not yet run.

## Addendum 2026-11-13 (second) — typed conflicts, crate links, diff

- **Conflicts are data.** `taxonomy/conflicts.toml` replaces the hand-written register as the source; the page is generated and its prose is carried verbatim (a test asserts every part survives). Each conflict has exactly two sides. A side is a design condition, named regimes, or matchers over cells (`has`, `eq`, `in`, `min`, `exists`, or an overlay's trigger data class). Parties are derived from cells in force on the as-of date, so pending law is not a party and a new record needs no register edit to join.
- **Applicability.** A conflict applies to a selection when both sides are present (a design condition counts as present) and at least one side has a selected party. A conflict with a data gate needs that data class; one with no regime party applies only through its gate (C8).
- **Crate links.** Each crate declares `serves` (axis, principle, claim, `system_must`), `denies`, and the conflicts it bears on, in `[package.metadata.subrosa]`. `system_must` is mandatory: ADR-0002's rule that a library is not a system is now a validated field, not a README sentence. The crate-conflict link is stated on both ends and must agree.
- **Diff.** `diff --from --to` compares the fold and every cell's and instrument's derived state at two dates. It adds no data; it can only show dated facts already recorded.
- **Not done, on purpose.** The audit suggested a retention crate. ADR-0002 already deferred `retain` as a system property a library cannot hold; that reasoning stands and no crate was added.

Export `format_version` is 1.1 (adds `conflicts` and `code`; additive).

## Addendum 2026-11-13 (third) — places, scaffold

- **Places.** An overlay could only say which country it applies in, so Ontario's health law fired for a Quebec product and Illinois's biometric law for a California one. `schema.toml` now has a `[place]` table and a trigger may set `within`. Such an overlay fires only when one of its places is selected. A place code is a market code and selects the omnibus regimes that govern the place; a bare country code means everywhere in it. `floor()` takes `places`; `None` means no place selection was made and nothing is filtered (the whole-suite fold). On the command line, `floor --regimes` without `--places` selects no place, so a confined overlay stays dormant there. That is a behaviour change.
- **Scaffold.** `new` writes a record with an empty cell per required field. A record containing `TODO` fails `check`, so a scaffold cannot merge half-filled while looking finished.

Export `format_version` stays 1.1; `places` is an added top-level key.

## Addendum 2026-11-13 (fourth) — operator decisions

The operator delegated five open items on 2026-11-13 ("do what you suggest"). Recorded here so each can be reversed by name.

1. **ADR accepted.** Status moves from Proposed to Accepted. The independent threat-model grill named in the header is still outstanding and is not waived by acceptance.
2. **`transfer_model` gains `filing`.** Vietnam's rule is a filed assessment with no approval step; `accountability` misdescribed it. `vn-pdpl` now records `filing`. The field does not fold, so no floor moves.
3. **Thailand `child_age` stays 20.** The field folds by maximum and means "the age below which child rules can apply"; the under-10 tier is the stricter sub-rule and is kept in the cell text. The cell keeps its `doubt` because the number 20 comes from the Civil and Commercial Code through secondary sources, not from section 20 itself.
4. **Contributor terms: inbound = outbound, with a DCO sign-off.** No contributor licence agreement. The sign-off is asked for in CONTRIBUTING.md and the pull-request template; nothing enforces it in CI yet.
5. **Conflict matchers.** Left as written; the table of matchers was put to the operator for review, and none is confirmed by this addendum.

## Addendum 2026-11-13 (fifth) — variants that are not yet law

A variant may name the `instrument` that creates it. Until that instrument is in force the variant is not a regime: its view is empty, it is left out of the fold, and `scope` lists it as not yet in force. Without this, a state law signed for 2027 would have inherited every base value and folded today. When it commences it inherits the base where it has no cell of its own; for the four 2026 state laws that inheritance is an assumption (they are reported to follow the Virginia model) and none of the four acts has been read.

Also fixed in this pass: a variant cell marked `absent` now removes the value it would otherwise inherit; and an instrument with a commencement date but no signing date derives as enacted (pending), not as a bill, unless it carries `introduced`. The earlier records had worked around that with a placeholder signing date.

## Output Schema Impact
**Schema Change Type:** additive — schema v2.0 encodes A0–A12 without altering them; unmigrated records stay on v1.0/v1.1. Approved by the operator on 2026-11-12: the A3 strictness order (F10), `transfer_model: none`, and the A5 `categories` controlled vocabulary. Approved 2026-11-13: `basis_model` gains `principles-based` (Switzerland; not folded). Nothing is awaiting approval.
