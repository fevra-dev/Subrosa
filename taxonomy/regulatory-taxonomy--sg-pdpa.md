# Record: Singapore - PDPA

> **GENERATED** from `taxonomy/data/sg-pdpa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `sg-pdpa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `sg-pdpa` | Personal Data Protection Act 2012 (No. 26 of 2012), substantially amended by PDP (Amendment) Act 2020 (No. 40 of 2020), eff. Feb 1 2021 | in force 2021-02-01 | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| PDPA amendments and commencement of the data-portability Part | None reported in two October 2026 surveys (weak check) | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |
| Has the Data Portability Obligation (2020 amendment) commenced? | Not commenced as of 2026 per secondary sources. This contradicts the A6 note, which describes portability as phased in for banks and telecoms; `portability` is deliberately not in A6.rights. | 2026-11-12 ([source](https://commoner-law.com/singapore/consumer-rights/pdpa-data-subject-rights)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes**  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `scope:` **Organisations collecting, using or disclosing personal data of individuals in Singapore** - Organisations; not individuals acting in a personal or domestic capacity, employees acting in the course of employment, or public agencies. Data intermediaries carry only the protection, retention and breach duties. Business contact information is largely excluded. Read in the 2020 Revised Edition. (PDPA s. 4)  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/Act/PDPA2012?WholeDoc=1), 2026-11-14</sub>
- Organisations collecting, using, or disclosing personal data of individuals in Singapore; extraterritorial where processing relates to individuals in Singapore.  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - Individuals who suffer loss or damage directly from a contravention may sue (injunction, declaration, damages). (PDPA s. 48O)  
  <sub>from 2021-02-01 · [primary](https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/Advisory-Guidelines-on-Enforcement-of-DP-Provisions_1oct2022.pdf), 2026-11-12</sub>
- `authority:` **Personal Data Protection Commission (PDPC)**  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `penalty_ceiling:` **SGD 1M, or 10% of annual Singapore turnover if higher** - Up to SGD 1 million, or 10% of annual turnover in Singapore where that turnover exceeds SGD 10 million; the higher tier applies to contraventions from 2022-10-01. (PDPA s. 48J)  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/Acts-Supp/40-2020), 2026-11-14</sub>
- PDPC. Penalties: up to SGD 1M or **10% of annual Singapore turnover** (whichever higher, egregious cases post-2020 amendment). Private right of action: *not located*.  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- The 10%-of-annual-turnover ceiling applies to organisations with turnover above SGD 10M; otherwise SGD 1M.  
  <sub>from 2021-02-01 · [secondary](https://www.complyjet.com/blog/data-privacy-laws-by-country), 2026-11-12</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric**  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `default_posture:` **mixed**  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_consent:` **none** `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2021-02-01</sub>
- `basis_model:` consent-centric **hybrid** — consent (ss. 14–17) plus the 2020 amendment's expanded deemed-consent and exception layer: deemed consent by contractual necessity, deemed consent by notification with opt-out, and a legitimate-interests exception with a proportionality test (ss. 15A–15D). Second Schedule consent exceptions: research/news/artistic, legal proceedings, life-threatening emergencies, publicly available data (narrower than GDPR legitimate interests but meaningful for security research, per source). Notification duty: s. 20. Tag: `PROCEDURAL`.  
  <sub>from 2021-02-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **reasonableness** - The Act's stated purpose is to allow collection, use and disclosure for purposes that a reasonable person would consider appropriate in the circumstances. (PDPA s. 3)  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/Act/PDPA2012?WholeDoc=1), 2026-11-14</sub>
- `test_type:` **reasonableness** — s. 18: collect only for purposes "that a reasonable person would consider appropriate." Explicitly contrasted in the source with GDPR's necessity test and CCPA's proportionality test: **a lower but vaguer standard**; PDPC advisory guidelines supply the concrete examples. P-mapping: **P1**. Tag: `ARCH-DISSOLVES` (a minimized design passes any reasonableness inquiry by construction).  
  <sub>from 2021-02-01 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Collect, use or disclose only for purposes notified and consented to** (s. 18)  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- s. 18: collect/use/disclose only for purposes notified and consented to; s. 20 notification at/before collection. P2. Tag: `PROCEDURAL` + `ARCH-SATISFIES`.  
  <sub>from 2021-02-01 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **contextual** `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2021-02-01</sub>
- `sensitive_model:` contextual — **no statutory special-category list appears in suite sources**; the PDPA regulates sensitivity through the reasonableness and protection obligations rather than an enumerated class `[UNVERIFIED — PDPC guidance treats e.g. NRIC numbers, health and financial data as higher-risk; confirm before relying]`. Tag: `ARCH-SATISFIES` (sensitivity-scaled safeguards).  
  <sub>from 2021-02-01 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification**  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `response_days:` **30** - Respond as soon as reasonably possible; if that cannot be within 30 days, tell the individual in writing within 30 days when the response will come. (PDP Regulations reg. 5) `[VERIFY - 30 days is the deadline to respond or to give a date, not a hard completion deadline.]`  
  <sub>from 2021-02-01 · [primary](https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/part-iii---reviews.pdf?la=en), 2026-11-12</sub>
- Access **s. 21** (data + past-year use/disclosure; Fifth Schedule exceptions) · correction **s. 22** (with onward correction to prior recipient organisations; Sixth Schedule exceptions) · **s. 22A** preservation duty after refusing access (≥30 days) — web-verified 2026-07-17. Accuracy: s. 23. **Portability: Part VIA** (2020 amendment) — designated organisations must port data in machine-readable format on request; phased, currently banks and telecommunications. Do Not Call Registry: Part IX (marketing to SG numbers; up to SGD 10,000 per message). Response clock: *not located*. Tag: `PROCEDURAL`.  
  <sub>from 2021-02-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing**  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **s. 25 retention limitation** — cease retention when purpose no longer served and retention not legally required. P4. Tag: `ARCH-SATISFIES` (TTL automation is direct performance).  
  <sub>from 2021-02-01 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - An organisation must assess a suspected breach in a reasonable and expeditious manner and notify the Commission as soon as practicable, and no later than 3 calendar days after assessing it as notifiable: one that causes or is likely to cause significant harm, or is of significant scale. Affected individuals are notified where significant harm is likely. (PDPA ss. 26B-26D)  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/Acts-Supp/40-2020), 2026-11-14</sub>
- `authority_deadline_hours:` **72** - The Act says 3 calendar days after the day of assessment, recorded as 72 hours; the true limit can run a little longer than 72 hours from the assessment. (PDPA s. 26D(1))  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/Acts-Supp/40-2020), 2026-11-14</sub>
- `clock_model:` fixed-clock. ss. 26C–26H (2020 amendment): **3 calendar days to PDPC** from determining a breach notifiable; individuals "as soon as practicable" where significant harm likely (financial loss, physical/psychological harm, humiliation, reputational damage per PDPC guidance); **500+ affected individuals triggers PDPC notification regardless of harm assessment**. Tag: duty `PROCEDURAL`; the 500-person and significant-harm thresholds are direct functions of holdings — minimization shrinks both.  
  <sub>from 2021-02-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A9 - Children

- `age_source:` **guidance** - No statutory age. PDPC guidance: a minor of 13 or over can usually consent; below 13 the parent or guardian consents. (PDPC Advisory Guidelines on Children's Personal Data (Mar 2024) para. 4.5)  
  <sub>from 2021-02-01 · [primary](https://www.pdpc.gov.sg/-/media/files/pdpc/pdf-files/advisory-guidelines/advisory-guidelines-on-the-pdpa-for-children's-personal-data-in-the-digital-environment_mar24.pdf), 2026-11-12</sub>
- `child_age:` **13** - Below 13: parental or guardian consent. (PDPC Advisory Guidelines on Children's Personal Data (Mar 2024) para. 4.5)  
  <sub>from 2021-02-01 · [primary](https://www.pdpc.gov.sg/-/media/files/pdpc/pdf-files/advisory-guidelines/advisory-guidelines-on-the-pdpa-for-children's-personal-data-in-the-digital-environment_mar24.pdf), 2026-11-12</sub>
- *Not located* — no Singapore row in the suite's children's-consent age table `[UNVERIFIED — PDPC advisory guidance addresses minors' consent capacity; no statutory age in the Act; confirm]`.  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms**  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `transfer_model:` adequacy+mechanisms (comparable-protection standard). **s. 26**: transfer only where the recipient jurisdiction/organisation provides protection comparable to the PDPA. P6. Tag: `PROCEDURAL` + `ARCH-DISSOLVES` for non-personal-before-export designs.  
  <sub>from 2021-02-01 · P6 · `PROCEDURAL` · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A11 - Security safeguards

- `standard:` **principles**  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **s. 24 protection obligation** — reasonable security arrangements against unauthorised access, collection, use, disclosure, copying, modification, disposal. Principles-based. **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2021-02-01 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none**  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `dpia_model:` none statutory — PDPC advisory: DPIAs recommended for significant personal-data processing activities (sourced: `skills/privacy-impact-assessment/SKILL.md` regime table — upgraded from [UNVERIFIED] 2026-07-04, see reconciliation log). The Act mandates none.  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
