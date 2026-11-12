# Prompt — Phase 5: Migrate a Prose Record to Structured Cells

**Target:** a fresh agent session with web search, working in a clone of this repo. One record per session.
**Status (2026-11-12):** all 30 live records are structured, but thirteen were converted by script (`br-lgpd`, `za-popia`, `cn-pipl`, `sg-pdpa`, `th-pdpa`, `my-pdpa`, `au-apps`, `in-dpdpa`, `ch-nfadp`, `kr-pipa`, `ae-pdpl`, `ng-ndpa`, `vn-pdpl`): prose kept verbatim as notes, typed cells added from a quick reading. Use this prompt to **finish** one of those - currency-check it, turn the prose notes into proper cells with anchors and evidence, fill the not-located fields - or to add a state variant to `us-states`. Start with the eight that derive as stale (`tools/subrosa.py sweep`).

Paste everything below the line, naming the record.

---

Finish `taxonomy/data/<ID>.toml` (or, for a record with no data file yet, migrate `taxonomy/regulatory-taxonomy--<ID>.md` to it). Read `adr/0004-structured-cell-taxonomy.md`, `taxonomy/schema.toml`, and one finished example of the same kind first (`eu-gdpr-uk.toml` for an omnibus record with a variant; `us-coppa.toml` for an overlay with a superseded cell).

**Before transcribing anything, check currency.** Search for amendments, pending bills, commencement orders and regulator decisions since the record's stamp. Every record migrated so far had at least one change its stamp did not know about. Model what you find as instruments (dated) and watches (question, finding, source).

**Then transcribe, cell by cell:**

- One `[[cell]]` per normalized field. Values must come from the schema's enums; if the prose value is off-enum, normalize it and keep the nuance in `text`. If nothing fits, stop and report - do not extend an enum yourself.
- Prose you carry over unchanged is `evidence = "suite"`, with `source` = the suite file it came from and `checked` = the old stamp. Only what you read today is `primary` or `secondary`.
- A claim the old record flagged `[UNVERIFIED]` stays `evidence = "none"`. *Not located* is a cell with no `value`.
- A doubt about an anchor goes in `doubt`; keep the sourced value.
- Overlays: S0 is `[trigger]`; S1 is cells on A1; S2 is notes on axis S2; S3 is ordinary cells on A0-A12; S4 is `[[interaction]]`; S5 is cells on axis S5.

**Finish:** `python3 tools/subrosa.py render`, then compare the generated page against the old one in `git diff` and account for every sentence that disappeared. Run `tools/validate.py` and the tests. Log corrections in `.fable/reconciliation-log.md`. Update the registry row in `taxonomy/regulatory-taxonomy.md`.
