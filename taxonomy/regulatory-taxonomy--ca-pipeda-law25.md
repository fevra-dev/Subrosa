# Record: Canada - PIPEDA + Quebec Law 25

> **GENERATED** from `taxonomy/data/ca-pipeda-law25.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `ca-pipeda-law25` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |
| **Variants** | `qc` Quebec Law 25 (PPIPS as amended) - overlay for Quebec data subjects |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `pipeda` | Personal Information Protection and Electronic Documents Act, S.C. 2000, c. 5 - Schedule 1 principles; breach ss. 10.1-10.3 | enacted 2000-04-13 · in force 2001-01-01 | 2026-11-12 ([source](https://kukie.io/blog/preparing-for-canadas-privacy-law-reform-pipeda-to-cppa)) |
| `law25` | Quebec Law 25, S.Q. 2021, c. 25 (amending PPIPS) - substantive obligations in force 2023-09-22 | enacted 2021-09-22 · in force 2023-09-22 | 2026-11-12 ([source](https://kukie.io/blog/preparing-for-canadas-privacy-law-reform-pipeda-to-cppa)) |
| `c-15` | Budget 2025 Implementation Act, No. 1 (Bill C-15), S.C. 2026, c. 3 - Div. 23 of Part 5 adds a data-mobility framework to PIPEDA (new s. 10.4); operative only once regulations prescribe a framework | introduced 2025-11-18 · enacted 2026-03-26 | 2026-11-12 ([source](https://www.parl.ca/LegisInfo/en/bill/45-1/C-15)) |
| `c-27` | Bill C-27 (Consumer Privacy Protection Act / AIDA) | died 2025-01-06 | - |
| `c-36` | Bill C-36, Protecting Privacy and Consumer Data Act (PPCDA) - would repeal PIPEDA Part 1; at second reading as of Oct 2026; commencement by Order in Council with a transition period | introduced 2026-06-15 | 2026-11-12 ([source](https://kukie.io/blog/preparing-for-canadas-privacy-law-reform-pipeda-to-cppa)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Bill C-36 stage in Parliament | Second reading in the House of Commons as of October 2026; PIPEDA remains the law in force | 2026-11-12 ([source](https://kukie.io/blog/preparing-for-canadas-privacy-law-reform-pipeda-to-cppa)) |
| Regulations prescribing a data-mobility framework under PIPEDA s. 10.4 (C-15) | Statute enacted 2026-03-26; the right applies only between organizations subject to a prescribed framework. No regulations located in this check - re-check Canada Gazette | 2026-11-12 ([source](https://www.jdsupra.com/legalnews/blakes-data-governor-spring-2026-2294656/)) |

**Design rule (sourced):** design to Law 25 standard for any Quebec data subjects - stricter than PIPEDA on all counts and materially aligned with GDPR.

**Provincial layer:** `--ca-ab-bc-pipa.md` (AB/BC private-sector statutes: intra-provincial and employee-PI scope PIPEDA doesn't reach) · `--ca-on-phipa.md` (Ontario health custodians). Design to the strictest applicable layer.

**Migration note (2026-11-12):** the prose record (stamped 2026-07-17) said no PIPEDA replacement had been tabled and that Bill C-15 was at third reading. Both were already out of date: C-15 received royal assent on 2026-03-26 and Bill C-36 was introduced on 2026-06-15. Bill C-36 cells below are *proposed* - they never enter the floor.

## A0 - Scope & applicability

- `scope:` **Private-sector organizations (federal statute); enforcement under s. 11**  
  <sub>from 2001-01-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- [qc] `scope:` **Stricter obligations for Quebec data subjects, CAI-enforced**  
  <sub>from 2023-09-22 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `extraterritorial:` **yes** - Applies to a foreign organization where there is a real and substantial connection to Canada, weighed on connecting factors; physical location is not determinative (*A.T. v. Globe24h.com*, 2017 FC 114).  
  <sub>from 2001-01-01 · [secondary](https://news.bloomberglaw.com/privacy-and-data-security/federal-court-of-canada-finds-pipeda-has-extraterritorial-application), 2026-11-12</sub>

## A1 - Enforcement

- `authority:` **Office of the Privacy Commissioner of Canada (OPC)** (s. 11)  
  <sub>from 2001-01-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- [qc] `authority:` **Commission d'accès à l'information (CAI)**  
  <sub>from 2023-09-22 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `penalty_ceiling:` **Offence fines only: maximum CAD 10,000 or CAD 100,000 depending on the offence - e.g. for failing to report a breach or notify individuals. The OPC cannot fine** (s. 28)  
  <sub>from 2001-01-01 · [secondary](https://constangy.com/data-privacy-ca), 2026-11-12</sub>
- `admin_penalties:` **no** - The OPC investigates, reports and recommends; it has no power to impose monetary penalties.  
  <sub>from 2001-01-01 · [secondary](https://www.clym.io/blog/quebec-law-25), 2026-11-12</sub>
- [qc] `admin_penalties:` **yes** - The CAI imposes administrative monetary penalties directly: up to CAD 10M or 2% of worldwide turnover (CAD 50,000 for natural persons).  
  <sub>from 2023-09-22 · [secondary](https://www.osler.com/en/insights/updates/law-25-a-new-enforcement-scheme-for-protection-of-personal-information-in-the-private-sector-in-que/), 2026-11-12</sub>
- [qc] `penalty_ceiling:` **Penal: CAD 25M or 4% of worldwide turnover. Administrative: CAD 10M or 2%** - Two tiers. Monetary administrative penalties sit in ss. 90.1-90.17 (the maximum at s. 90.12); penal offences in ss. 91-93. The suite had attached the penal figure to 'Art. 90.1', which is the administrative regime. (ss. 90.1-90.17 (administrative); ss. 91-93 (penal))  
  <sub>from 2023-09-22 · [secondary](https://www.blg.com/-/media/insights/documents/blg-quebec-bill-64-guide-en-upd.pdf), 2026-11-12</sub>
- `private_right_of_action:` **yes** - After the Commissioner's report, the complainant may apply to the Federal Court (s. 14), which may order compliance and award damages, including for humiliation (s. 16). The bar for damages is high in practice. (ss. 14, 16)  
  <sub>from 2001-01-01 · [primary](https://priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/pipeda-complaints-and-enforcement-process/federal-court-applications-under-pipeda), 2026-11-12</sub>
- [qc] `private_right_of_action:` **yes** - Statutory punitive damages of at least CAD 1,000 where an infringement of a right under the Act (or arts. 35-40 of the Civil Code) is intentional or results from gross fault and causes injury. (s. 93.1 PPIPS)  
  <sub>from 2023-09-22 · [secondary](https://www.osler.com/en/insights/updates/law-25-a-new-enforcement-scheme-for-protection-of-personal-information-in-the-private-sector-in-que/), 2026-11-12</sub>
- `authority:` **Digital Safety and Data Protection Commission of Canada (Privacy and Consumer Data Commissioner)** - Would take over private-sector enforcement from the OPC, with audit, compliance-order and penalty powers.  
  <sub>**proposed** (c-36, not law) · [secondary](https://www.lawsonlundell.com/publication/canada-rewriting-privacy-rule-book-bill-c-36), 2026-11-12</sub>
- `admin_penalties:` **yes**  
  <sub>**proposed** (c-36, not law) · [secondary](https://www.lawsonlundell.com/publication/canada-rewriting-privacy-rule-book-bill-c-36), 2026-11-12</sub>
- `penalty_ceiling:` **Administrative: greater of CAD 10M or 3% of gross global revenue per investigation; offence tier reported as CAD 25M or 5% for knowing violations** `[VERIFY - two secondary sources give the two tiers separately; confirm both against the bill text]`  
  <sub>**proposed** (c-36, not law) · [secondary](https://www.lawsonlundell.com/publication/canada-rewriting-privacy-rule-book-bill-c-36), 2026-11-12</sub>
- `private_right_of_action:` **yes** - First federal private right of action for damages.  
  <sub>**proposed** (c-36, not law) · [secondary](https://www.lawsonlundell.com/publication/canada-rewriting-privacy-rule-book-bill-c-36), 2026-11-12</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric** - No enumerated basis list; meaningful consent for collection, use and disclosure. Withdrawal hook Cl. 4.3.8. (Cl. 4.3)  
  <sub>from 2001-01-01 · P1/P2 · `PROCEDURAL` · suite: `skills/data-minimization/references/pipeda-gdpr.md`, 2026-07-17</sub>
- `default_posture:` **mixed** - Express or implied as appropriate to sensitivity.  
  <sub>from 2001-01-01 · suite: `skills/consent-language/SKILL.md`, 2026-07-17</sub>
- [qc] `sensitive_consent:` **opt-in-explicit** - Explicit opt-in for sensitive PI; opt-out insufficient. (Art. 12 PPIPS)  
  <sub>from 2023-09-22 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Consent stays central with higher validity standards; purposes stated and recorded before collection; narrow legitimate-interest exceptions; mandatory privacy management program producible to the regulator on request.  
  <sub>**proposed** (c-36, not law) · `PROCEDURAL` · [secondary](https://www.lawsonlundell.com/publication/canada-rewriting-privacy-rule-book-bill-c-36), 2026-11-12</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Necessity plus non-indiscriminate: collect only what is necessary for the stated purpose; Cl. 4.4.1 bars indiscriminate collection, so every field without a documented purpose is a 4.4.1 violation. Law 25 overlay: Art. 9 (necessity). (Cl. 4.4, 4.4.1)  
  <sub>from 2001-01-01 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/pipeda-gdpr.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Identify purposes before or at collection; no use or disclosure for other purposes without consent** (Cl. 4.2, 4.5)  
  <sub>from 2001-01-01 · P2/P4 · `PROCEDURAL` · `ARCH-SATISFIES` when purpose-binding is enforced by separation (P6) and scoped identifiers (P5) · suite: `skills/data-minimization/references/pipeda-gdpr.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **contextual** - No closed list; safeguards scale to sensitivity. Law 25 requires explicit consent for 'sensitive PI' but the suite sources enumerate no Quebec category list. (Cl. 4.7.1)  
  <sub>from 2001-01-01 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/pipeda-gdpr.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, objection** - Access and rectification Cl. 4.9; destruction when no longer required Cl. 4.5.3; objection/withdrawal Cl. 4.3.8. Complaints to the OPC. (Cl. 4.9, 4.5.3, 4.3.8)  
  <sub>from 2001-01-01 · `PROCEDURAL` · suite: `skills/consent-language/references/rights-language.md`, 2026-07-17</sub>
- [qc] `rights:` **access, rectification, erasure, portability, de-indexing, adm** - Access and a copy, with computerised information the person supplied also available in a structured, commonly used format and sendable to an authorised person or body (s. 27); rectification of inaccurate, incomplete or equivocal information, or where collection, communication or keeping is not authorised by law (s. 28; s. 35 provides for an attestation of deletion); cessation of dissemination, de-indexing or re-indexing where dissemination breaks the law or a court order, or causes serious injury that clearly outweighs the public interest (s. 28.1); for decisions based exclusively on automated processing, notice, the factors used and a chance to submit observations to a person who can review the decision (s. 12.1). Reply within 30 days (s. 32). Read in the official consolidation updated to 2026-10-15. The Act has no free-standing deletion right; 'erasure' here rests on ss. 28 and 35. (Act respecting the protection of personal information in the private sector (CQLR c. P-39.1), ss. 12.1, 27, 28, 28.1, 32, 35)  
  <sub>from 2023-09-22 · `PROCEDURAL` · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- `response_days:` **30** - Reasonable extension with notice before expiry.  
  <sub>from 2001-01-01 · suite: `skills/consent-language/references/rights-language.md`, 2026-07-17</sub>
- [qc] `response_days:` **30** - Plus a 10-day extension with notice.  
  <sub>from 2023-09-22 · suite: `skills/consent-language/references/rights-language.md`, 2026-07-17</sub>
- Data-mobility right: on request, an organization must disclose the individual's personal information to another organization - only where both are subject to a data-mobility framework prescribed by regulation. Narrower than Law 25 or GDPR portability; aimed first at open banking. (PIPEDA s. 10.4 (as added))  
  <sub>**enacted, commencement not fixed** · `PROCEDURAL` · [secondary](https://www.blakes.com/insights/budget-implementation-act-financial-services-highlights/), 2026-11-12</sub>
- `rights:` **access, rectification, erasure, objection, portability, adm** - Adds a disposal right (deletion or anonymization, with retention exceptions), data mobility by regulation, and obligations on automated decision systems. Access/rectification/objection carried over from PIPEDA by assumption. `[VERIFY - source confirms deletion, mobility and ADM; carry-over of the existing rights is assumed, not read from the bill]`  
  <sub>**proposed** (c-36, not law) · [secondary](https://www.lawsonlundell.com/publication/canada-rewriting-privacy-rule-book-bill-c-36), 2026-11-12</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - PI no longer required should be destroyed, erased or made anonymous. (Cl. 4.5.3)  
  <sub>from 2001-01-01 · P4 · `ARCH-SATISFIES` · `ARCH-DISSOLVES` when data is held only in anonymized or aggregate form · suite: `skills/data-minimization/references/pipeda-gdpr.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **promptness-standard** - Report to the OPC and notify individuals as soon as feasible. (ss. 10.1-10.3)  
  <sub>from 2001-01-01 · `PROCEDURAL` · `ARCH-DISSOLVES` when holdings are minimized or commitment-only (the threshold is a function of what was held) · suite: `skills/consent-language/references/breach-notification.md`, 2026-07-17</sub>
- `threshold:` **Real risk of significant harm (RROSH); factors: sensitivity, number affected, systemic nature** (s. 10.1(3))  
  <sub>from 2001-01-01 · suite: `skills/consent-language/references/breach-notification.md`, 2026-07-17</sub>
- [qc] `clock_model:` **promptness-standard** - Notify the CAI and affected individuals promptly; the suite's earlier 72-hour clock was folklore (corrected 2026-07-05).  
  <sub>from 2023-09-22 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-05</sub>
- [qc] `threshold:` **Risk of serious injury; a confidentiality-incident register is kept for all incidents regardless of threshold**  
  <sub>from 2023-09-22 · suite: `.fable/reconciliation-log.md`, 2026-07-05</sub>

## A9 - Children

- `age_source:` **guidance** - No statutory threshold.  
  <sub>from 2001-01-01 · `PROCEDURAL` · suite: `skills/consent-language/references/childrens-consent.md`, 2026-07-17</sub>
- `child_age:` **13** - OPC guidance: under 13 needs meaningful parental consent.  
  <sub>from 2001-01-01 · suite: `skills/consent-language/references/childrens-consent.md`, 2026-07-17</sub>
- [qc] `age_source:` **statutory**  
  <sub>from 2023-09-22 · [secondary](https://www.clydeco.com/en/insights/2023/09/law-25-quebec-s-second-wave-of-new-privacy-amendme), 2026-11-12</sub>
- [qc] `child_age:` **14** - For a minor under 14, consent is given by the person having parental authority or the tutor. The prose record carried no Quebec age: 'no statutory threshold' was true of PIPEDA only. (ss. 4.1, 14)  
  <sub>from 2023-09-22 · [primary](https://www.publicationsduquebec.gouv.qc.ca/fileadmin/gazette/pdf_encrypte/gaz_entiere/2202-A.pdf), 2026-11-12</sub>

## A10 - Cross-border transfer

- `transfer_model:` **accountability** - The organization remains responsible for PI transferred for processing. The specific OPC transfer-for-processing guideline is not in suite sources. (Cl. 4.1) `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2001-01-01 · P6 · `PROCEDURAL` · `ARCH-DISSOLVES` when processing is local-only or data is non-personal before transfer</sub>
- [qc] PI may not be communicated outside Quebec without an adequate-protection assessment. (Art. 17 PPIPS)  
  <sub>from 2023-09-22 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Transfers outside Canada stay permitted; the transferring organization stays accountable for equivalent protection down the service-provider chain.  
  <sub>**proposed** (c-36, not law) · [secondary](https://www.lawsonlundell.com/publication/canada-rewriting-privacy-rule-book-bill-c-36), 2026-11-12</sub>

## A11 - Security safeguards

- `standard:` **principles** - Safeguards appropriate to sensitivity (4.7.1); methods must include physical, organizational and technical measures (4.7.3). (Cl. 4.7)  
  <sub>from 2001-01-01 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/pipeda-gdpr.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** - No statutory duty; OPC guidance recommends PIAs for significant new projects.  
  <sub>from 2001-01-01 · suite: `skills/privacy-impact-assessment/SKILL.md`, 2026-07-17</sub>
- [qc] `dpia_model:` **mandatory-triggered** - PIA mandatory for any technology project involving PI that presents privacy risks, before implementation, updated on material change. CAI consultation only if the PIA finds unmitigable high risk. Triggers: new or redesigned systems, new collection or use, new third-party sharing, cross-border transfer, AI/ML, outsourcing, new retention processes, M&A, marketing projects. (Art. 63.5 PPIPS)  
  <sub>from 2023-09-22 · `PROCEDURAL` · suite: `skills/privacy-impact-assessment/references/dpia-triggers.md`, 2026-07-17</sub>
