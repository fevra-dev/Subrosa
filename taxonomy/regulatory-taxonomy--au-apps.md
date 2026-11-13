# Record: Australia - Privacy Act 1988 + APPs

> **GENERATED** from `taxonomy/data/au-apps.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `au-apps` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `au-apps` | Privacy Act 1988 (Cth) + Australian Privacy Principles (Schedule 1, as amended 2012); penalty amendments: Privacy and Other Legislation Amendment Act 2024 (s. 13G) | in force 2014-03-12 | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Children's Online Privacy Code | Exposure draft published 2026-03-31; not yet registered | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |
| Second tranche of Privacy Act reforms (small-business exemption, fair-and-reasonable test) | Not checked in this pass | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |

**Distinctive:** the only modeled regime that statutorily mandates *offering* anonymity (APP 2) — see A2 and the arch roll-up.

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - The Act extends to acts and practices outside Australia by an organisation or small business operator with an Australian link, which includes any entity that carries on business in Australia. (Privacy Act 1988 s. 5B(1A)-(3))  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `scope:` **APP entities: agencies and organisations; small businesses (annual turnover AUD 3M or less) generally exempt** - APP entities are agencies and organisations; a small business operator, with annual turnover of AUD 3,000,000 or less in the previous financial year, is not an organisation. Read in Compilation No. 104 (4 June 2026). (Privacy Act 1988 ss. 6C, 6D)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- APP entities. **Small-business exemption:** annual turnover ≤ AUD 3M generally exempt (s. 6C) — narrowing under reform. Extraterritorial reach: *not located* in suite sources `[UNVERIFIED — s. 5B "Australian link" test; confirm]`.  
  <sub>from 2014-03-12 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - A statutory tort: an individual may sue for an intentional or reckless serious invasion of privacy, by intrusion on seclusion or misuse of information, without proof of damage. Non-economic and exemplary damages are capped at the greater of AUD 478,550 or the defamation cap. It is not a general right to sue for APP breaches. (Privacy Act 1988 Sch. 2)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `authority:` **Office of the Australian Information Commissioner (OAIC)**  
  <sub>from 2014-03-12 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `penalty_ceiling:` **AUD 50M, or 3x the benefit obtained, or 30% of adjusted turnover, for serious or repeated interferences** - Serious interference with privacy: for a body corporate the greatest of AUD 50 million, three times the benefit obtained, or 30% of adjusted turnover; up to AUD 2.5 million for an individual. Lower tiers of 2,000 and 200 penalty units apply to other interferences and to listed APP breaches. (Privacy Act 1988 ss. 13G, 13H, 13K)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- OAIC. Penalties (2024 amendment, s. 13G): up to **AUD 50M, or 3× benefit obtained, or 30% of adjusted turnover** — for serious or repeated interferences. Private right of action: *not located* `[UNVERIFIED — a direct right of action was part of the reform agenda; confirm status]`.  
  <sub>from 2014-03-12 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric**  
  <sub>from 2014-03-12 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `default_posture:` **mixed**  
  <sub>from 2014-03-12 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_consent:` **opt-in-explicit** - An APP entity may collect sensitive information only if the individual consents and the collection is reasonably necessary, subject to listed exceptions such as collection required or authorised by law. (APP 3.3-3.4)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `basis_model:` consent-centric hybrid — collection of ordinary PI is necessity-based with notice (APP 3 + APP 5), no consent required; **sensitive information requires consent in addition to the necessity test** (APP 3.3 / s. 6). **APP 2 — anonymity and pseudonymity:** entities must offer individuals the option to interact anonymously or pseudonymously where lawful and practicable — a statutory selective-disclosure mandate. P-mapping: P5 (APP 2, per source), P1/P2 (APP 3/5). Tag: APP 2 is the rare **ARCH-MANDATES** case — the statute requires what the architecture provides; consent/notice mechanics `PROCEDURAL`.  
  <sub>from 2014-03-12 · P1/P2/P5 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - An organisation may collect personal information only where it is reasonably necessary for one or more of its functions or activities, and only by lawful and fair means. (APP 3.2, 3.5)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `test_type:` necessity (reasonableness-qualified). **APP 3:** collect only if reasonably necessary for (or directly related to) the entity's functions or activities; APP 3.3 for sensitive adds consent. Third-party collection only where direct collection not reasonable/practicable. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2014-03-12 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Use or disclose only for the primary purpose of collection, or a secondary purpose with consent or an exception** - Information collected for a primary purpose may not be used or disclosed for another purpose unless the individual consents or a listed exception applies, such as a related purpose the individual would reasonably expect. (APP 6.1-6.2)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- APP 6: use/disclose only for the primary purpose of collection, or a secondary purpose with consent or an exception. APP 5 notification fixes the purpose set. P2. Tag: `PROCEDURAL` + `ARCH-SATISFIES` via separation.  
  <sub>from 2014-03-12 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list**  
  <sub>from 2014-03-12 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `categories:` **racial-ethnic-origin, political-opinions, religious-beliefs, creed, trade-union-membership, sexual-orientation, criminal-data, health, genetic, biometric** - Racial or ethnic origin; political opinions; membership of a political association; religious beliefs or affiliations; philosophical beliefs; membership of a professional or trade association or trade union; sexual orientation or practices; criminal record; health information; genetic information; biometric information used for automated verification or identification, and biometric templates. (Privacy Act 1988 s. 6(1) 'sensitive information')  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `sensitive_model:` prohibitive-list (consent-escalation form). s. 6: racial/ethnic origin; political opinions; membership of political association; religious beliefs/affiliations; **philosophical beliefs**; membership of professional/trade association; trade union membership; sexual orientation or practices; **criminal record**; health; genetic; biometric information. Consent required for collection on top of the APP 3 necessity test. Tag: `ARCH-DISSOLVES` where provable-not-disclosable; else `PROCEDURAL`.  
  <sub>from 2014-03-12 · `ARCH-DISSOLVES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification** - Access to one's personal information (APP 12) and correction of it (APP 13). There is no erasure, portability or objection right; an individual may opt out of direct marketing (APP 7). (APP 7, 12, 13)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `response_days:` **30** - An agency must respond to an access request within 30 days; an organisation must respond within a reasonable period. (APP 12.4) `[VERIFY - The 30-day figure binds agencies. For organisations the principle says only 'a reasonable period'; 30 days is the regulator's guidance.]`  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- Access — APP 12 · correction — APP 13. No erasure *right* (see A7's entity-side duty), no restriction/portability/objection/ADM in suite sources — *not located*. Response clock: *not located* `[UNVERIFIED — "reasonable period"/30-day conventions; confirm]`. Complaint: OAIC. Tag: `PROCEDURAL`.  
  <sub>from 2014-03-12 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- From 2026-12-10, entities must be transparent about automated decision-making that significantly affects individuals (2024 amendment).  
  <sub>from 2026-12-10 · [secondary](https://www.complyjet.com/blog/data-privacy-laws-by-country), 2026-11-12</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - An entity must take reasonable steps to destroy or de-identify personal information it no longer needs for a permitted purpose. (APP 11.2)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- **APP 11.2:** take reasonable steps to **destroy or de-identify** PI no longer needed for any permitted purpose — the APP analog of GDPR Art. 5(1)(e)/PIPEDA 4.5.3 (sourced), framed as an entity duty rather than a data-subject right. P4. Tag: `ARCH-SATISFIES` (TTL/de-identification pipelines are direct performance); de-identify option makes this friendlier to aggregate-retention designs than erasure-only regimes.  
  <sub>from 2014-03-12 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **promptness-standard**  
  <sub>from 2014-03-12 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `clock_model:` promptness-standard. NDB scheme: notify OAIC and individuals **ASAP** where breach is **likely to result in serious harm** (per `skills/consent-language/references/breach-notification.md`). Statutory anchors (web-verified 2026-07-17, OAIC): **Part IIIC — s. 26WE (eligible data breach) · s. 26WK (statement to the Commissioner as soon as practicable) · s. 26WL (notify individuals, or publish where not practicable)**. Tag: duty `PROCEDURAL`; serious-harm threshold is holdings-dependent.  
  <sub>from 2014-03-12 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- An entity that suspects an eligible data breach must complete its assessment within 30 days (s. 26WH), then notify the OAIC and individuals as soon as practicable.  
  <sub>from 2014-03-12 · [secondary](https://nhimg.org/global-privacy-regulatory-map), 2026-11-12</sub>

## A9 - Children

- `age_source:` **guidance**  
  <sub>from 2014-03-12 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `child_age:` **15**  
  <sub>from 2014-03-12 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **Under 15** — OAIC guidance, not statutory (per `skills/consent-language/references/childrens-consent.md`); parental consent. Tag: `PROCEDURAL`.  
  <sub>from 2014-03-12 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **accountability** - Before disclosing to an overseas recipient an entity must take reasonable steps to ensure the recipient does not breach the APPs, and the recipient's acts are treated as the entity's own. (APP 8.1; Privacy Act 1988 s. 16C)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- *Not located in suite sources* `[UNVERIFIED — APP 8 + s. 16C accountability model (transferor remains liable) is the canonical anchor; confirm]`. `transfer_model:` accountability pending confirmation. Tag: `PROCEDURAL`.  
  <sub>from 2014-03-12 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A11 - Security safeguards

- `standard:` **principles** - Reasonable steps to protect information from misuse, interference, loss and unauthorised access, modification or disclosure; such steps include technical and organisational measures. (APP 11.1, 11.3)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- **APP 11:** reasonable steps to protect PI from misuse, interference, loss, unauthorised access/modification/disclosure. Principles-based. **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2014-03-12 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none**  
  <sub>from 2014-03-12 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `dpia_model:` **split** — private sector: none statutory; **agencies: PIA mandatory for all high-privacy-risk projects + published PIA register — Privacy (Australian Government Agencies — Governance) APP Code 2017, s. 12** (web-verified 2026-07-17).  
  <sub>from 2014-03-12 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
