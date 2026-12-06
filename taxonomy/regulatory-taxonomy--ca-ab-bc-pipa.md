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
| `ab-pipa` | Alberta PIPA, S.A. 2003, c. P-6.5 | in force 2004-01-01 | 2026-11-14 ([source](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf)) |
| `bc-pipa` | British Columbia PIPA, S.B.C. 2003, c. 63 | in force 2004-01-01 | 2026-11-12 ([source](https://www.mccarthy.ca/en/insights/publications/navigating-the-legislative-landscape-on-data-breaches-2026-data-breach-insights-part-3)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Alberta PIPA amendment bill following the Feb 2025 committee report (administrative penalties, children's provisions, de-identification definitions) | No PIPA amendment bill in Legislature 31, Session 2 (2025-2026): no bill title names the Act, and the two omnibus statutes given Royal Assent 2026-12-03 (Bill 34, SA 2026 c24; Bill 37, SA 2026 c23) amend 25 Acts between them, none of them SA 2003 c P-6.5. Consultation survey closed 2026-02-17 | 2026-12-05 ([source](https://www.assembly.ab.ca/assembly-business/bills/bills-by-legislature?legl=31&session=2)) |
| BC private-sector mandatory breach notification (recommended by the 2021 Special Committee) | Still none: a 2026 survey of Canadian breach law confirms BC PIPA has no mandatory reporting. Bill 9 (2026-02-26) amends public-sector FIPPA only. The Legislature was dissolved for the 2026-10-24 general election and is not in session; the 44th Parliament is expected to sit in early 2027, so any reform needs a new bill (leg.bc.ca, read 2026-12-05). The BC Laws consolidation was unreachable (HTTP 502) in this check | 2026-12-05 ([source](https://www.mccarthy.ca/en/insights/publications/navigating-the-legislative-landscape-on-data-breaches-2026-data-breach-insights-part-3)) |

**Role of this record:** for consumer data the Law 25 / GDPR floor already exceeds both PIPAs on every axis. These statutes bind where the federal and Quebec layers do not: intra-provincial processing in AB/BC and, above all, **employee personal information**, which PIPEDA does not reach for provincially regulated employers.

Both are designated substantially similar to PIPEDA (SOR/2004-219 Alberta, SOR/2004-220 BC). Base cells below are shared; the `ab` and `bc` variants carry the divergences. The two that matter: **breach notification** (AB mandatory, BC none) and the **access clock** (AB 45 days, BC 30).

**Migration note (2026-11-12):** no change to either statute was found. Alberta's consultation on modernizing PIPA closed 2026-02-17 and no amendment bill has been located; BC's 2026 privacy bill (Bill 9) amends the public-sector FIPPA only.

## A0 - Scope & applicability

- `scope:` **Private-sector organizations, for personal information collected, used or disclosed within the province. Federal works and cross-border commercial flows stay under PIPEDA** - Alberta: every organisation and all personal information, except public bodies and listed purposes (s. 4); non-profits only for commercial activity (s. 56). BC: every organisation, including non-profits (s. 3). Read in the King's Printer consolidation current to 2025-09-01; the 2026 review has produced no amending bill. (AB ss. 4, 56; BC s. 3)  
  <sub>from 2004-01-01 · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>
- `extraterritorial:` **yes** - Neither statute states a territorial reach, but the courts apply both to out-of-province organisations with a real and substantial connection to the province, whatever the server location. BC: Clearview AI Inc. v. British Columbia (IPC), 2024 BCSC 2311, appeal dismissed 2026 BCCA 67 (2026-02-18): a 'sufficient' or 'real and substantial' connection, the terms being interchangeable (paras. 21, 24), found on Clearview's collection of BC residents' facial data (paras. 52-57), so PIPA applies to it (para. 62). Alberta: Clearview AI Inc v Alberta (IPC), 2025 ABKB 287 (2025-05-08): same test (para. 44); the Commissioner has jurisdiction because Clearview chose to do business in Alberta and collects, uses and discloses Albertans' personal information, some of it on servers in Alberta (para. 61). Clearview's application for leave to appeal 2026 BCCA 67 to the Supreme Court of Canada (docket 42312, filed 2026-04-20) shows no decision on the docket as last updated 2026-06-16. Corrects the earlier 'none asserted'. (2026 BCCA 67, paras. 21-62; 2025 ABKB 287, paras. 44, 61; SCC docket 42312)  
  <sub>from 2004-01-01 · [primary](https://www.bccourts.ca/jdb-txt/ca/26/00/2026BCCA0067.htm), 2026-12-05</sub>
- [bc] Read on the King's Printer site (current to 2026-11-10). Applies to every organisation except for personal or domestic, journalistic or artistic purposes, matters under the federal Act or FIPPA, and listed court and legislative records (s. 3). Matches the record on: reasonable-person standard for collection and use (ss. 11, 14); consent required unless deemed or excepted, with an opt-out route scaled to sensitivity (ss. 6-8); access to the information, its uses and recipients, and correction with notice to recipients of the past year (ss. 23-24); reasonable security (s. 34); keep information used for a decision at least one year, then destroy or de-identify (s. 35); offence fines of CAD 10,000 for individuals and 100,000 otherwise (s. 56); damages for actual harm after a final order or conviction (s. 57). (BC ss. 3, 6-8, 11, 14, 23-24, 34-35, 56-57)  
  <sub>from 2004-01-01 · [primary](https://free.bcpublications.ca/civix/document/id/complete/statreg/03063_01), 2026-11-14</sub>

## A1 - Enforcement

- [ab] `authority:` **Office of the Information and Privacy Commissioner of Alberta (orders)** (AB Parts 4-5, s. 52)  
  <sub>from 2004-01-01 · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>
- [bc] `authority:` **Office of the Information and Privacy Commissioner for British Columbia (orders)** - Monitors the Act, investigates and audits on reasonable grounds, and resolves complaints; after an inquiry must make an order, including stopping unlawful collection, use or disclosure and requiring destruction of improperly collected information. (BC ss. 36, 52)  
  <sub>from 2004-01-01 · [primary](https://free.bcpublications.ca/civix/document/id/complete/statreg/03063_01), 2026-11-14</sub>
- `penalty_ceiling:` **Offence fines: CAD 10,000 individuals / 100,000 organizations** - Both provinces: offences only, fines up to CAD 10,000 for individuals and 100,000 otherwise. Alberta's offences include contravening Part 2 in collecting, using or disclosing, destroying records to evade an access request, and obstructing or misleading the Commissioner. (AB s. 59(1)-(2); BC s. 56)  
  <sub>from 2004-01-01 · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>
- `admin_penalties:` **no** - Neither statute gives the Commissioner a power to impose monetary penalties; enforcement is by order and by prosecution of offences. (AB ss. 52, 59; BC ss. 52, 56)  
  <sub>from 2004-01-01 · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>
- `private_right_of_action:` **yes** - In both provinces, damages once a Commissioner's order or a conviction is final: Alberta for loss or injury, BC for actual harm. Corrects the earlier text, which gave the conviction route to BC only. (AB s. 60(1)-(2); BC s. 57)  
  <sub>from 2004-01-01 · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric** - Consent is the rule (AB s. 7; BC s. 6), with listed exceptions for collection, use and disclosure without consent (AB ss. 14, 17, 20; BC ss. 12, 15, 18) and a separate employee-information regime allowing processing without consent where reasonable for the employment relationship, with notice (AB ss. 15, 18, 21; BC ss. 13, 16, 19). Publicly available information diverges. Alberta: 2025 ABKB 287 declared AB ss. 12, 17 and 20 and Reg. s. 7(e) unconstitutional and struck 'including, but not limited to, a magazine, book or newspaper' from Reg. s. 7(e), leaving 'publication' to mean something intentionally made public, so personal information posted online without privacy settings may be collected, used and disclosed without consent (paras. 149, 183); purposes must still be reasonable (para. 184). The King's Printer consolidation of AR 366/2003 (current as of 2026-06-25) still prints the struck words, and CanLII reports no Alberta Court of Appeal decision on the case (searched 2026-12-05); whether an appeal is pending is not publicly recorded. BC: the same illustrative words in BC Reg. s. 6(1)(d) stand, and the Court of Appeal upheld as reasonable the Commissioner's reading that 'publication' means material of the same kind as magazines, books and newspapers, which does not cover social media content Clearview collected (2026 BCCA 67, paras. 86-91). (AB ss. 7, 14-21, AR 366/2003 s. 7(e); BC ss. 6, 12-19; 2025 ABKB 287, paras. 149, 183-184; 2026 BCCA 67, paras. 86-91)  
  <sub>from 2004-01-01 · P1/P2 · `PROCEDURAL` · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-12-05</sub>
- `default_posture:` **mixed** - Consent written or oral, deemed where information is volunteered for an obvious purpose, or by opt-out notice where reasonable for the sensitivity (AB s. 8; BC s. 8). (AB ss. 7-8; BC ss. 6-8)  
  <sub>from 2004-01-01 · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>
- `sensitive_consent:` **none** - No sensitive-category concept: neither Act lists categories; sensitivity appears only as a factor, for example in when an opt-out notice is enough (AB s. 8(3)(c)). (AB s. 8(3); BC s. 8)  
  <sub>from 2004-01-01 · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>

## A3 - Collection limitation

- `test_type:` **reasonableness** - AB s. 11: collect only for reasonable purposes and only to the extent reasonable for them. BC s. 11: only for purposes a reasonable person would consider appropriate. No non-indiscriminate limb (contrast PIPEDA Cl. 4.4.1). (AB s. 11; BC s. 11)  
  <sub>from 2004-01-01 · P1 · `ARCH-DISSOLVES` · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Use and disclosure only for reasonable purposes and to a reasonable extent; without-consent grounds enumerated** (AB ss. 16-17, 19-20; BC ss. 14-15, 17-18)  
  <sub>from 2004-01-01 · P2/P4 · `PROCEDURAL` · `ARCH-SATISFIES` when purpose-binding is enforced by separation and scoped identifiers · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>

## A5 - Sensitive categories

- `sensitive_model:` **contextual** - No list of sensitive categories in either Act; sensitivity is a factor in choosing the form of consent and in reasonable security. (AB ss. 8(3), 34; BC ss. 8, 34)  
  <sub>from 2004-01-01 · P7 · `ARCH-SATISFIES` · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification** - Access to one's information and to information about its use and disclosure (AB s. 24; BC s. 23); correction of errors or omissions, made as soon as reasonably possible, or annotation if refused (AB s. 25; BC s. 24). No erasure, portability, objection, de-indexing or ADM rights. (AB ss. 24-25; BC ss. 23-24)  
  <sub>from 2004-01-01 · `PROCEDURAL` · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>
- [ab] `response_days:` **45** - No later than 45 days from receipt of the written request; silence is a refusal. Extendable by up to 30 days, or longer with the Commissioner's permission, for insufficient detail, volume, interference with operations or consultation. (AB ss. 28, 31)  
  <sub>from 2004-01-01 · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>
- [bc] `response_days:` **30** - Within 30 days; extendable by up to 30 more days, or longer with the Commissioner's permission, for insufficient detail, volume or consultation, with notice of reasons and complaint rights. (BC ss. 29, 31)  
  <sub>from 2004-01-01 · [primary](https://free.bcpublications.ca/civix/document/id/complete/statreg/03063_01), 2026-11-14</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - AB s. 35: keep only as long as reasonably required for legal or business purposes, then within a reasonable time destroy or render non-identifying; withdrawal of consent does not shorten the period. BC s. 35: keep information used for a decision about the individual at least one year, then destroy or de-identify once no purpose remains. (AB s. 35; BC s. 35)  
  <sub>from 2004-01-01 · P4 · `ARCH-SATISFIES` · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>

## A8 - Breach notification

- [ab] `clock_model:` **promptness-standard** - Notify the Commissioner without unreasonable delay; the Commissioner may then require notice to individuals, in a prescribed form and within a time the Commissioner sets, with an expedited route where the risk is obvious and immediate. The regulator, not the organisation, controls individual notification. (AB ss. 34.1, 37.1)  
  <sub>from 2004-01-01 · `PROCEDURAL` · `ARCH-DISSOLVES` when holdings are minimized (the harm threshold is a function of what was held) · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>
- [ab] `threshold:` **A reasonable person would consider there to be a real risk of significant harm** - Loss of, or unauthorised access to or disclosure of, personal information under the organisation's control. (AB s. 34.1(1))  
  <sub>from 2004-01-01 · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>
- [ab] `threshold_kind:` **risk** - The test is harm or risk; no headcount limb decides whether a breach is notifiable. (AB s. 34.1(1))  
  <sub>from 2004-01-01 · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>
- [bc] `clock_model:` **none** - No statutory breach notification duty; the Act requires reasonable security arrangements only. Run one breach playbook to the Alberta standard. (BC s. 34)  
  <sub>from 2004-01-01 · [primary](https://free.bcpublications.ca/civix/document/id/complete/statreg/03063_01), 2026-11-14</sub>

## A9 - Children

- `age_source:` **none** - Neither statute has children's provisions or an age threshold; the Alberta review raised adding them. (AB; BC)  
  <sub>from 2004-01-01 · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **accountability** - No transfer restriction, localisation or assessment duty; organisations stay responsible for information handled for them. Alberta adds notice: before or when a service provider outside Canada collects, or is sent, personal information collected with consent, tell the individual how to get information about the provider's policies and whom to ask. BC has no equivalent. (AB s. 13.1; BC s. 4(2))  
  <sub>from 2004-01-01 · P6 · `PROCEDURAL` · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>

## A11 - Security safeguards

- `standard:` **principles** - Reasonable security arrangements against unauthorized access, collection, use, disclosure, copying, modification or disposal. (AB s. 34; BC s. 34)  
  <sub>from 2004-01-01 · P7 · `ARCH-SATISFIES` · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** - Neither statute requires a privacy impact assessment. (AB; BC)  
  <sub>from 2004-01-01 · [primary](https://kings-printer.alberta.ca/documents/Acts/P06P5.pdf), 2026-11-14</sub>
