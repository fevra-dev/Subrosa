# Record: Malaysia - PDPA

> **GENERATED** from `taxonomy/data/my-pdpa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `my-pdpa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `my-pdpa` | Personal Data Protection Act 2010 (Act 709) + PDP (Amendment) Act 2024 (Act A1727 — royal assent Oct 9 2024, gazetted Oct 17 2024, in force in three phases: Jan 1 / Apr 1 / Jun 1 2025) + Commissioner's Guidelines (2025): Data Breach Notification · DPO Appointment · Cross-Border Personal Data Transfer (No. 3/2025, issued Apr 29 2025) | in force 2025-06-01 | 2026-11-12 ([source](https://www.dlapiperdataprotection.com/?c=MY&t=law)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Commissioner's guidelines under Act A1727 | Second tranche issued 2026-04-30: DPIA, Data Protection by Design, Automated Decision-Making and Profiling. Data-portability guideline still to come | 2026-11-12 ([source](https://www.roedl.com/en/insights/malaysia-new-personal-data-protection-guidelines/)) |
| State of the 2024 amendment's transfer and breach rules | Cross-border rules in force 2025-04-01 (transfer guidelines 2025-04-29 require a transfer impact assessment); breach notification under s. 12B operative 2025-06-01. | 2026-11-12 ([source](https://www.dlapiperdataprotection.com/?c=MY)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **no**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `scope:` **Processing of personal data in commercial transactions; federal and state governments excluded**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- Processing of personal data in respect of **commercial transactions**; Federal/State Governments excluded. 2024 Amendment renames "data user" → **"data controller"** and extends direct obligations to **data processors** (security). Extraterritorial reach: limited (established-in-Malaysia or equipment-in-Malaysia model).  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **no** - No express private right of action under the PDPA; a 2020 consultation paper proposed one.  
  <sub>from 2025-06-01 · [secondary](https://www.dlapiperdataprotection.com/?c=MY), 2026-11-12</sub>
- `authority:` **Personal Data Protection Commissioner**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `penalty_ceiling:` **RM 1,000,000 and 3 years imprisonment for breach of the Data Protection Principles**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- Personal Data Protection Commissioner (JPDP/PDPD). Penalties (web-verified): Data Protection Principles breaches raised **RM300,000 → RM1,000,000** and imprisonment **2 → 3 years** (A1727). Private right of action: *not located*.  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `default_posture:` **opt-in**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `sensitive_consent:` **opt-in-explicit**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `basis_model:` consent-centric — General Principle requires consent unless a listed necessity ground applies (contract, legal obligation, vital interests, justice, public functions). Seven Personal Data Protection Principles structure the Act (General; Notice & Choice; Disclosure; Security; Retention; Data Integrity; Access). Sensitive personal data: explicit consent. Tag: `PROCEDURAL`.  
  <sub>from 2025-06-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **necessity**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `test_type:` necessity — personal data must not be excessive in relation to purpose. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2025-06-01 · P1 · `ARCH-DISSOLVES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Notice and Choice fixes the purpose set; no disclosure for another purpose without consent**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- Notice & Choice fixes the purpose set; Disclosure Principle bars other-purpose disclosure without consent. P2. Tag: `PROCEDURAL`.  
  <sub>from 2025-06-01 · P2 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `categories:` **health, political-opinions, religious-beliefs, criminal-data, biometric**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `sensitive_model:` prohibitive-list (consent-escalation form): physical/mental health; political opinions; religious or similar beliefs; commission/alleged commission of an offence; **+ biometric data (added by A1727, web-verified — "personal data resulting from technical processing of physical, physiological or behavioural characteristics")**. Explicit consent required. Tag: `PROCEDURAL`.  
  <sub>from 2025-06-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, portability**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `response_days:` **21** - Comply with a data access request within 21 days of receipt; if unable, say so in writing before the period ends and comply as far as possible. A correction request must be complied with in full no later than 14 days after that period. (PDPA ss. 31, 35) `[VERIFY - Read from a reproduction of the Act, not the gazetted text; whether the 2024 amendment changed these periods was not checked.]`  
  <sub>from 2025-06-01 · [secondary](https://database.cyberpolicyportal.org/en/entity/xxt1d21fjs?page=32), 2026-11-12</sub>
- Access + correction (Act 709 principles) `[section anchors UNVERIFIED]`; consent withdrawal; direct-marketing cessation. **Data portability: NEW from June 1 2025 (A1727, web-verified)** — direct controller-to-controller transmission on request, subject to technical feasibility and format compatibility. Response clocks: *not located*. Tag: `PROCEDURAL`.  
  <sub>from 2025-06-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- Retention Principle: no longer than necessary; reasonable steps to destroy or permanently delete thereafter. P4. Tag: `ARCH-SATISFIES`.  
  <sub>from 2025-06-01 · P4 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `authority_deadline_hours:` **72** `[VERIFY - A February 2026 secondary summary describes the s. 12B duty to the Commissioner as 'as soon as possible'; the 72-hour figure was not re-read against the Commissioner's guideline.]`  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `clock_model:` **fixed-clock (web-verified, from June 1 2025):** notify the Commissioner as soon as practicable and **no later than 72 hours** from becoming aware of the breach; notify affected individuals **without unnecessary delay where significant harm is likely** (Commissioner's Guidelines, 2025). Pre-2024 the Act had no breach duty. Tag: duty `PROCEDURAL`.  
  <sub>from 2025-06-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A9 - Children

- `age_source:` **statutory** - For a data subject under 18, consent comes from a parent or guardian. `[VERIFY - The provision number was not on the page read.]`  
  <sub>from 2025-06-01 · [secondary](https://www.dlapiperdataprotection.com/?c=MY), 2026-11-12</sub>
- `child_age:` **18** - Under 18: parental or guardian consent.  
  <sub>from 2025-06-01 · [secondary](https://www.dlapiperdataprotection.com/?c=MY), 2026-11-12</sub>
- No statutory age threshold or child-consent regime — *not located*. Tag: —.  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `transfer_model:` **receiving-jurisdiction assessment (whitelist removed)** — A1727 removed the s. 129 ministerial whitelist `[UNVERIFIED at section level]`. **CBPDT Guidelines No. 3/2025 (Apr 29 2025; contents web-verified 2026-07-17):** transfer permitted where the destination has law **substantially similar** to the PDPA, or ensures protection **at least equivalent**, or under enumerated exceptions — a risk-based assessment model replacing the whitelist. Tag: `PROCEDURAL`.  
  <sub>from 2025-06-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A11 - Security safeguards

- `standard:` **principles**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- Security Principle: practical protective steps; A1727 extends security obligations **directly to data processors** (web-verified). **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2025-06-01 · P7 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none**  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `dpia_model:` none in the Act. **DPO mandatory from June 1 2025 (web-verified)** for controllers *and* processors meeting thresholds: **>20,000 data subjects; or >10,000 sensitive-data subjects; or regular and systematic monitoring** — Commissioner notified of appointments. (Governance-roles fact — parked for the v1.1 A1 field.) Tag: `PROCEDURAL`.  
  <sub>from 2025-06-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- Since 2026-04-30 there is a Commissioner's **DPIA Guideline** (with a template; review after significant change or at least every two years), alongside guidelines on Data Protection by Design (voluntary) and Automated Decision-Making and Profiling. The Act itself still mandates no DPIA; whether the DPIA Guideline binds was not confirmed.  
  <sub>from 2025-06-01 · [secondary](https://hlc.com/en/publications/malaysia-issues-three-data-protection-risk-management-guides), 2026-11-12</sub>
