# Record: Singapore - PDPA

> **GENERATED** from `taxonomy/data/sg-pdpa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `sg-pdpa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `sg-pdpa` | Personal Data Protection Act 2012 (No. 26 of 2012), substantially amended by PDP (Amendment) Act 2020 (No. 40 of 2020), eff. Feb 1 2021 - Read in an archived copy of the Singapore Statutes Online 2020 Revised Edition. | in force 2021-02-01 | 2026-11-14 ([source](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| PDPA amendments and commencement of the data-portability Part | Text read is the 2020 Revised Edition (amendments to 2021). Since then: PDP (Amendment) Regulations 2026 (in force 2026-03-02) widen the recognised certifications for transfers (reg. 12(2)); the Public Sector (Governance) (Amendment) Act, passed 2026-01-12, makes related PDPA changes for public-sector data sharing. A PDPC page dated 10 Dec 2025 with the title 'Amendments to the PDPA and Spam Control Act Passed' did not load; its title matches the 2 Nov 2020 release and it is probably a re-publication. Not confirmed. | 2026-11-14 ([source](https://digitalpolicyalert.org/change/18570-cross-border-data-transfer-regulations-in-personal-data-protection-amendment-regulations-2026)) |
| Has the Data Portability Obligation (2020 amendment) commenced? | Not commenced as of 2026 per secondary sources. This contradicts the A6 note, which describes portability as phased in for banks and telecoms; `portability` is deliberately not in A6.rights. | 2026-11-12 ([source](https://commoner-law.com/singapore/consumer-rights/pdpa-data-subject-rights)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - 'Organisation' covers any body whether or not formed or recognised under Singapore law and whether or not resident, or with an office or place of business, in Singapore. The Act has no separate reach clause; reach follows from this definition. (PDPA s. 2(1))  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>
- `scope:` **Organisations collecting, using or disclosing personal data of individuals in Singapore** - Organisations; not individuals acting in a personal or domestic capacity, employees acting in the course of employment, or public agencies. Data intermediaries carry only the protection, retention and breach duties. Business contact information is largely excluded. Read in the 2020 Revised Edition. (PDPA s. 4)  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/Act/PDPA2012?WholeDoc=1), 2026-11-14</sub>
- Organisations collecting, using, or disclosing personal data of individuals in Singapore; extraterritorial where processing relates to individuals in Singapore.  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - Individuals who suffer loss or damage directly from a contravention may sue (injunction, declaration, damages). (PDPA s. 48O)  
  <sub>from 2021-02-01 · [primary](https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/Advisory-Guidelines-on-Enforcement-of-DP-Provisions_1oct2022.pdf), 2026-11-12</sub>
- `authority:` **Personal Data Protection Commission (PDPC)** - The Info-communications Media Development Authority is designated as the Personal Data Protection Commission. (PDPA s. 5)  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>
- `penalty_ceiling:` **SGD 1M, or 10% of annual Singapore turnover if higher** - Up to SGD 1 million, or 10% of annual turnover in Singapore where that turnover exceeds SGD 10 million; the higher tier applies to contraventions from 2022-10-01. (PDPA s. 48J)  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/Acts-Supp/40-2020), 2026-11-14</sub>
- PDPC. Penalties: up to SGD 1M or **10% of annual Singapore turnover** (whichever higher, egregious cases post-2020 amendment). Private right of action: *not located*.  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- The 10%-of-annual-Singapore-turnover ceiling applies where turnover in Singapore exceeds SGD 10M; otherwise the ceiling is SGD 1M. (PDPA s. 48J(3))  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>
- Offences for individuals who knowingly or recklessly disclose, misuse or re-identify personal data held by an organisation: fine up to SGD 5,000, imprisonment up to 2 years, or both. Financial penalties are imposed by the Commission; a private action lies only once the Commission's decision is final. (PDPA ss. 48D-48F, 48J, 48O)  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric** - No collection, use or disclosure without consent unless the Act requires or authorises it; consent may be actual, deemed (by conduct, contract or notification) or replaced by a First or Second Schedule exception. (PDPA ss. 13-15A, 17)  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>
- `default_posture:` **mixed** - Opt-in consent is the rule, but deemed consent by notification lets an organisation proceed after notice and a reasonable opt-out period, once it has assessed that the purpose is unlikely to have an adverse effect on the individual. (PDPA ss. 13, 15A)  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>
- `sensitive_consent:` **none** - The Act sets no heightened consent rule for any category of data. (PDPA ss. 13-17) `[VERIFY - The First and Second Schedules (consent exceptions) were not read.]`  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>
- `basis_model:` consent-centric **hybrid** — consent (ss. 14–17) plus the 2020 amendment's expanded deemed-consent and exception layer: deemed consent by contractual necessity, deemed consent by notification with opt-out, and a legitimate-interests exception with a proportionality test (ss. 15A–15D). Second Schedule consent exceptions: research/news/artistic, legal proceedings, life-threatening emergencies, publicly available data (narrower than GDPR legitimate interests but meaningful for security research, per source). Notification duty: s. 20. Tag: `PROCEDURAL`.  
  <sub>from 2021-02-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Deemed consent: by volunteering data for a purpose (s. 15(1)), by contractual necessity onward to other organisations (s. 15(3)-(8)), and by notification with an opt-out period after an adverse-effect assessment (s. 15A). Consent may be withdrawn on reasonable notice and the organisation must then stop, and tell its intermediaries to stop (s. 16). Consent cannot be a condition of supplying a product beyond what is reasonable, nor obtained by false or misleading practices (s. 14(2)). (PDPA ss. 14-16)  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>

## A3 - Collection limitation

- `test_type:` **reasonableness** - The Act's stated purpose is to allow collection, use and disclosure for purposes that a reasonable person would consider appropriate in the circumstances. (PDPA s. 3)  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/Act/PDPA2012?WholeDoc=1), 2026-11-14</sub>
- `test_type:` **reasonableness** — s. 18: collect only for purposes "that a reasonable person would consider appropriate." Explicitly contrasted in the source with GDPR's necessity test and CCPA's proportionality test: **a lower but vaguer standard**; PDPC advisory guidelines supply the concrete examples. P-mapping: **P1**. Tag: `ARCH-DISSOLVES` (a minimized design passes any reasonableness inquiry by construction).  
  <sub>from 2021-02-01 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Only for purposes a reasonable person would consider appropriate in the circumstances and, where applicable, that were notified** - Collect, use or disclose only for purposes a reasonable person would consider appropriate in the circumstances and, where applicable, that were notified to the individual under s. 20. (PDPA ss. 18, 20)  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>
- s. 18: collect/use/disclose only for purposes notified and consented to; s. 20 notification at/before collection. P2. Tag: `PROCEDURAL` + `ARCH-SATISFIES`.  
  <sub>from 2021-02-01 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **contextual** - The Act enumerates no special categories of personal data; sensitivity enters through the reasonableness standard and the protection obligation. (PDPA ss. 18, 24) `[VERIFY - The Schedules were not read; PDPC guidance (not read) treats some data as higher-risk.]`  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>
- `sensitive_model:` contextual — **no statutory special-category list appears in suite sources**; the PDPA regulates sensitivity through the reasonableness and protection obligations rather than an enumerated class `[UNVERIFIED — PDPC guidance treats e.g. NRIC numbers, health and financial data as higher-risk; confirm before relying]`. Tag: `ARCH-SATISFIES` (sensitivity-scaled safeguards).  
  <sub>from 2021-02-01 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification** - Access to the data and to how it was used or disclosed in the past year (s. 21); correction, with corrections passed on to organisations that received the data in the past year (s. 22); preservation of a copy after refusing access (s. 22A). The data portability Part (ss. 26F-26J) was not in the text read. (PDPA ss. 21, 22, 22A) `[VERIFY - Portability (Part 5A) not read; secondary sources say it has not commenced.]`  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>
- `response_days:` **30** - Respond as soon as reasonably possible; if that cannot be within 30 days, tell the individual in writing within 30 days when the response will come. (PDP Regulations 2021, reg. 5) `[VERIFY - 30 days is the deadline to respond or to give a date, not a hard completion deadline.]`  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/SL/PDPA2012-S63-2021), 2026-11-14</sub>
- Access **s. 21** (data + past-year use/disclosure; Fifth Schedule exceptions) · correction **s. 22** (with onward correction to prior recipient organisations; Sixth Schedule exceptions) · **s. 22A** preservation duty after refusing access (≥30 days) — web-verified 2026-07-17. Accuracy: s. 23. **Portability: Part VIA** (2020 amendment) — designated organisations must port data in machine-readable format on request; phased, currently banks and telecommunications. Do Not Call Registry: Part IX (marketing to SG numbers; up to SGD 10,000 per message). Response clock: *not located*. Tag: `PROCEDURAL`.  
  <sub>from 2021-02-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Cease to retain documents containing personal data, or remove the means of association with individuals, as soon as it is reasonable to assume the purpose is no longer served and retention is not needed for legal or business purposes. (PDPA s. 25)  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>
- **s. 25 retention limitation** — cease retention when purpose no longer served and retention not legally required. P4. Tag: `ARCH-SATISFIES` (TTL automation is direct performance).  
  <sub>from 2021-02-01 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - An organisation must assess a suspected breach in a reasonable and expeditious manner and notify the Commission as soon as practicable, and no later than 3 calendar days after assessing it as notifiable: one that causes or is likely to cause significant harm, or is of significant scale. Affected individuals are notified where significant harm is likely. (PDPA ss. 26B-26D)  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/Acts-Supp/40-2020), 2026-11-14</sub>
- `authority_deadline_hours:` **72** - The Act says 3 calendar days after the day of assessment, recorded as 72 hours; the true limit can run a little longer than 72 hours from the assessment. (PDPA s. 26D(1))  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/Acts-Supp/40-2020), 2026-11-14</sub>
- `clock_start:` **determination** - From assessing the breach as notifiable, a step after becoming aware. The assessment must itself be reasonable and expeditious. (PDPA s. 26D(1))  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/Acts-Supp/40-2020), 2026-11-14</sub>
- `clock_model:` fixed-clock. ss. 26C–26H (2020 amendment): **3 calendar days to PDPC** from determining a breach notifiable; individuals "as soon as practicable" where significant harm likely (financial loss, physical/psychological harm, humiliation, reputational damage per PDPC guidance); **500+ affected individuals triggers PDPC notification regardless of harm assessment**. Tag: duty `PROCEDURAL`; the 500-person and significant-harm thresholds are direct functions of holdings — minimization shrinks both.  
  <sub>from 2021-02-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `threshold:` **Authority: significant harm (deemed for prescribed data classes or account credentials) or 500+ individuals; individuals: significant harm** - Notifiable where the breach causes or is likely to cause significant harm, or affects 500 or more individuals (reg. 4). Significant harm is deemed where a name, alias or identification number is breached together with a prescribed class (financial, payment and account identifiers, investments, insurance, private keys, listed health matters, abuse and protection cases, adoption), or where an account identifier is breached with its password or other access data (reg. 3, Schedule). Individuals are notified where significant harm is likely. (PDPA ss. 26B, 26D; PDP (Notification of Data Breaches) Regulations 2021, regs. 3-4 and Schedule)  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/subsidiary_legislation/PDPA2012-S64-2021.html), 2026-11-14</sub>
- `threshold_kind:` **risk-or-scale** - Deemed-harm classes plus a 500-person limb as an alternative, so the clock reaches serious breaches whatever their size. (PDP (Notification of Data Breaches) Regulations 2021, regs. 3-4)  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/subsidiary_legislation/PDPA2012-S64-2021.html), 2026-11-14</sub>

## A9 - Children

- `age_source:` **guidance** - No statutory age. PDPC guidance: a minor of 13 or over can usually consent; below 13 the parent or guardian consents. (PDPC Advisory Guidelines on Children's Personal Data (Mar 2024) para. 4.5)  
  <sub>from 2021-02-01 · [primary](https://www.pdpc.gov.sg/-/media/files/pdpc/pdf-files/advisory-guidelines/advisory-guidelines-on-the-pdpa-for-children's-personal-data-in-the-digital-environment_mar24.pdf), 2026-11-12</sub>
- `child_age:` **13** - Below 13: parental or guardian consent. (PDPC Advisory Guidelines on Children's Personal Data (Mar 2024) para. 4.5)  
  <sub>from 2021-02-01 · [primary](https://www.pdpc.gov.sg/-/media/files/pdpc/pdf-files/advisory-guidelines/advisory-guidelines-on-the-pdpa-for-children's-personal-data-in-the-digital-environment_mar24.pdf), 2026-11-12</sub>
- *Not located* — no Singapore row in the suite's children's-consent age table `[UNVERIFIED — PDPC advisory guidance addresses minors' consent capacity; no statutory age in the Act; confirm]`.  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Before transferring, the exporter must take appropriate steps to ensure the recipient is bound by legally enforceable obligations giving at least comparable protection: law, a contract naming the destination countries, binding corporate rules for related recipients, another binding instrument, or a specified certification (APEC CBPR, and for processors APEC PRP, plus since 2026-03-02 the Global CBPR and Global PRP). Deemed satisfied where the individual consents after a written summary of the protection (consent cannot be forced or misled), where consent is deemed for contract chains, where the transfer is needed for a First Schedule purpose, for data in transit, or for data publicly available in Singapore. (PDPA s. 26; PDP Regulations 2021, regs. 9-12)  
  <sub>from 2021-02-01 · [primary](https://sso.agc.gov.sg/SL/PDPA2012-S63-2021), 2026-11-14</sub>
- `transfer_model:` adequacy+mechanisms (comparable-protection standard). **s. 26**: transfer only where the recipient jurisdiction/organisation provides protection comparable to the PDPA. P6. Tag: `PROCEDURAL` + `ARCH-DISSOLVES` for non-personal-before-export designs.  
  <sub>from 2021-02-01 · P6 · `PROCEDURAL` · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A11 - Security safeguards

- `standard:` **principles** - Protect personal data in the organisation's possession or control by making reasonable security arrangements against unauthorised access, collection, use, disclosure, copying, modification, disposal and similar risks, and against loss of storage media. (PDPA s. 24)  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>
- **s. 24 protection obligation** — reasonable security arrangements against unauthorised access, collection, use, disclosure, copying, modification, disposal. Principles-based. **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2021-02-01 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** - The Act requires no general impact assessment. Before relying on deemed consent by notification an organisation must assess adverse effects on the individual; that narrow, basis-specific assessment is not recorded as a DPIA duty. (PDPA s. 15A(4)) `[VERIFY - Judgment call: the s. 15A and legitimate-interests assessments are basis-specific, not processing-wide.]`  
  <sub>from 2021-02-01 · [primary](https://littdb.sfo2.cdn.digitaloceanspaces.com/litt/SG/SSOStatutes/acts/PDPA2012.html), 2026-11-14</sub>
- `dpia_model:` none statutory — PDPC advisory: DPIAs recommended for significant personal-data processing activities (sourced: `skills/privacy-impact-assessment/SKILL.md` regime table — upgraded from [UNVERIFIED] 2026-07-04, see reconciliation log). The Act mandates none.  
  <sub>from 2021-02-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
