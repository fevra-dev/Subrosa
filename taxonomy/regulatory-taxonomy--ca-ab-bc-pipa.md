# Record: Canada - Alberta PIPA + British Columbia PIPA

> **GENERATED** from `taxonomy/data/ca-ab-bc-pipa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `ca-ab-bc-pipa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |
| **Variants** | `ab` Alberta Personal Information Protection Act, S.A. 2003, c. P-6.5 · `bc` British Columbia Personal Information Protection Act, S.B.C. 2003, c. 63 |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `ab-pipa` | Alberta PIPA, S.A. 2003, c. P-6.5 | in force 2004-01-01 | 2026-11-12 ([source](https://www.alberta.ca/modernizing-albertas-personal-information-protection-act-private-sector-organization-representative-survey)) |
| `bc-pipa` | British Columbia PIPA, S.B.C. 2003, c. 63 | in force 2004-01-01 | 2026-11-12 ([source](https://www.mccarthy.ca/en/insights/publications/navigating-the-legislative-landscape-on-data-breaches-2026-data-breach-insights-part-3)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Alberta PIPA amendment bill following the Feb 2025 committee report (administrative penalties, children's provisions, de-identification definitions) | Government consultation survey closed 2026-02-17; no amendment bill located in this check | 2026-11-12 ([source](https://www.alberta.ca/modernizing-albertas-personal-information-protection-act-private-sector-organization-representative-survey)) |
| BC private-sector mandatory breach notification (recommended by the 2021 Special Committee) | Still none: a 2026 survey of Canadian breach law confirms BC PIPA has no mandatory reporting. Bill 9 (2026-02-26) amends public-sector FIPPA only | 2026-11-12 ([source](https://www.mccarthy.ca/en/insights/publications/navigating-the-legislative-landscape-on-data-breaches-2026-data-breach-insights-part-3)) |

**Role of this record:** for consumer data the Law 25 / GDPR floor already exceeds both PIPAs on every axis. These statutes bind where the federal and Quebec layers do not: intra-provincial processing in AB/BC and, above all, **employee personal information**, which PIPEDA does not reach for provincially regulated employers.

Both are designated substantially similar to PIPEDA (SOR/2004-219 Alberta, SOR/2004-220 BC). Base cells below are shared; the `ab` and `bc` variants carry the divergences. The two that matter: **breach notification** (AB mandatory, BC none) and the **access clock** (AB 45 days, BC 30).

**Migration note (2026-11-12):** no change to either statute was found. Alberta's consultation on modernizing PIPA closed 2026-02-17 and no amendment bill has been located; BC's 2026 privacy bill (Bill 9) amends the public-sector FIPPA only.

## A0 - Scope & applicability

- `scope:` **Private-sector organizations, for personal information collected, used or disclosed within the province. Federal works and cross-border commercial flows stay under PIPEDA** - BC covers all organizations including non-profits; Alberta covers non-profits only for commercial activity (s. 56(1)). The only Canadian regimes with a first-class employee-personal-information category.  
  <sub>from 2004-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- `extraterritorial:` **no** - None asserted; provincial constitutional scope.  
  <sub>from 2004-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- [bc] Read on the King's Printer site (current to 2026-11-10). Applies to every organisation except for personal or domestic, journalistic or artistic purposes, matters under the federal Act or FIPPA, and listed court and legislative records (s. 3). Matches the record on: reasonable-person standard for collection and use (ss. 11, 14); consent required unless deemed or excepted, with an opt-out route scaled to sensitivity (ss. 6-8); access to the information, its uses and recipients, and correction with notice to recipients of the past year (ss. 23-24); reasonable security (s. 34); keep information used for a decision at least one year, then destroy or de-identify (s. 35); offence fines of CAD 10,000 for individuals and 100,000 otherwise (s. 56); damages for actual harm after a final order or conviction (s. 57). (BC ss. 3, 6-8, 11, 14, 23-24, 34-35, 56-57)  
  <sub>from 2004-01-01 · [primary](https://free.bcpublications.ca/civix/document/id/complete/statreg/03063_01), 2026-11-14</sub>

## A1 - Enforcement

- [ab] `authority:` **Office of the Information and Privacy Commissioner of Alberta (orders)**  
  <sub>from 2004-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- [bc] `authority:` **Office of the Information and Privacy Commissioner for British Columbia (orders)** - Monitors the Act, investigates and audits on reasonable grounds, and resolves complaints; after an inquiry must make an order, including stopping unlawful collection, use or disclosure and requiring destruction of improperly collected information. (BC ss. 36, 52)  
  <sub>from 2004-01-01 · [primary](https://free.bcpublications.ca/civix/document/id/complete/statreg/03063_01), 2026-11-14</sub>
- `penalty_ceiling:` **Offence fines: CAD 10,000 individuals / 100,000 organizations** (AB s. 59; BC s. 56)  
  <sub>from 2004-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- `admin_penalties:` **no** - Neither statute has administrative penalties. The Alberta committee recommended adding them.  
  <sub>from 2004-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- `private_right_of_action:` **yes** - Damages after a Commissioner order becomes final (AB: loss or injury; BC: actual harm, also after a conviction). (AB s. 60(1); BC s. 57)  
  <sub>from 2004-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric** - Express, implied/deemed, or opt-out as appropriate (AB s. 8; BC ss. 6-9). **Employee-PI carve-out:** collection, use and disclosure of employee personal information without consent where reasonable for establishing, managing or terminating the employment relationship, with prior notice (AB ss. 15/18/21; BC ss. 13/16/19). Withdrawal on reasonable notice (s. 9 in both).  
  <sub>from 2004-01-01 · P1/P2 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- `default_posture:` **mixed**  
  <sub>from 2004-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- `sensitive_consent:` **none** - No sensitive-category concept in either statute.  
  <sub>from 2004-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>

## A3 - Collection limitation

- `test_type:` **reasonableness** - AB s. 11: only for reasonable purposes and only to the extent reasonable. BC s. 11: only for purposes a reasonable person would consider appropriate. No non-indiscriminate limb (contrast PIPEDA Cl. 4.4.1). (s. 11 (both))  
  <sub>from 2004-01-01 · P1 · `ARCH-DISSOLVES` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Use and disclosure only for reasonable purposes and to a reasonable extent; without-consent grounds enumerated** (AB ss. 16-17, 19-20; BC ss. 14-15, 17-18)  
  <sub>from 2004-01-01 · P2/P4 · `PROCEDURAL` · `ARCH-SATISFIES` when purpose-binding is enforced by separation and scoped identifiers · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>

## A5 - Sensitive categories

- `sensitive_model:` **contextual** - No closed list; safeguards and consent form scale with sensitivity.  
  <sub>from 2004-01-01 · P7 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification** - Access AB s. 24 / BC s. 23; correction AB s. 25 / BC s. 24. No erasure, portability, objection, de-indexing or ADM rights.  
  <sub>from 2004-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- [ab] `response_days:` **45** - Extension under s. 31. Slack, never the design target. (s. 28)  
  <sub>from 2004-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- [bc] `response_days:` **30** - Within 30 days; extendable by up to 30 more days, or longer with the Commissioner's permission, for insufficient detail, volume or consultation, with notice of reasons and complaint rights. (BC ss. 29, 31)  
  <sub>from 2004-01-01 · [primary](https://free.bcpublications.ca/civix/document/id/complete/statreg/03063_01), 2026-11-14</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - AB s. 35: retain only as long as reasonably required for legal or business purposes, then destroy or render non-identifying - anonymization is a statutory alternative to destruction. BC s. 35: destroy when the purpose is no longer served, **but** PI used to make a decision that directly affects the individual must be kept at least one year - TTL automation must encode that floor as well as the ceiling. (s. 35 (both))  
  <sub>from 2004-01-01 · P4 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>

## A8 - Breach notification

- [ab] `clock_model:` **promptness-standard** - Report to the Commissioner without unreasonable delay; the Commissioner may then require the organization to notify individuals (s. 37.1). The regulator, not the organization, controls individual notification. (ss. 34.1, 37.1)  
  <sub>from 2004-01-01 · `PROCEDURAL` · `ARCH-DISSOLVES` when holdings are minimized (the harm threshold is a function of what was held) · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- [ab] `threshold:` **A reasonable person would consider there to be a real risk of significant harm** (s. 34.1)  
  <sub>from 2004-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- [bc] `clock_model:` **none** - No statutory breach notification duty; the Act requires reasonable security arrangements only. Run one breach playbook to the Alberta standard. (BC s. 34)  
  <sub>from 2004-01-01 · [primary](https://free.bcpublications.ca/civix/document/id/complete/statreg/03063_01), 2026-11-14</sub>

## A9 - Children

- `age_source:` **none** - No children's provisions in either statute. The Alberta committee recommended adding them.  
  <sub>from 2004-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>

## A10 - Cross-border transfer

- `transfer_model:` **accountability** - No transfer restriction, localization or assessment duty; organizations stay responsible for PI handled by service providers. Alberta adds a notice duty when a service provider outside Canada collects or receives PI (s. 13.1); BC has no equivalent. (AB s. 13.1)  
  <sub>from 2004-01-01 · P6 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>

## A11 - Security safeguards

- `standard:` **principles** - Reasonable security arrangements against unauthorized access, collection, use, disclosure, copying, modification or disposal. (s. 34 (both))  
  <sub>from 2004-01-01 · P7 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** - No PIA duty in either statute.  
  <sub>from 2004-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
