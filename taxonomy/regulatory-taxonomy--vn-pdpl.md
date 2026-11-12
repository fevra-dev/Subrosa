# Record: Vietnam - PDPL (Law No. 91/2025/QH15)

> **GENERATED** from `taxonomy/data/vn-pdpl.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `vn-pdpl` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `vn-pdpl` | Law on Personal Data Protection No. 91/2025/QH15 (enacted June 26 2025, effective January 1 2026) + implementing Decree No. 356/2025/ND-CP (issued Dec 31 2025, effective Jan 1 2026) | in force 2026-01-01 | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Sanctions decree for the PDPL | Decree 330/2026/ND-CP, issued and effective 2026-08-19, sets the detailed sanctions framework. Its amounts were not read. | 2026-11-12 ([source](https://www.tilleke.com/insights/vietnam-issues-cybersecurity-and-personal-data-protection-sanctions-decree/19/)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - Applies to foreign agencies, organisations and individuals directly involved in or related to processing personal data of Vietnamese citizens. (Decree 356/2025/ND-CP Art. 2(3))  
  <sub>from 2026-01-01 · [primary](https://english.luatvietnam.vn/decree-no-356-2025-nd-cp-dated-december-31-2025-of-the-government-detailing-a-number-of-articles-and-measures-for-the-implementation-of-the-law-on-p-422896-doc1.html), 2026-11-12</sub>
- `scope:` **Vietnamese and foreign agencies, organisations and individuals processing personal data of Vietnamese citizens; small and micro enterprises get graduated relief**  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- Controllers/processors of Vietnamese personal data. **Graduated application:** small/startup enterprises get a 5-year grace period (from Jan 1 2026) on DPIA and DPO duties; household/micro-enterprises exempt — carve-outs: entities providing data-processing services, directly processing sensitive data, or processing large subject volumes get no grace.  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - Compensation for damages is available alongside administrative and criminal sanctions. `[VERIFY - The source says compensation is 'possible'; the article and the procedure were not read.]`  
  <sub>from 2026-01-01 · [secondary](https://biopreviewuat.hoganlovells.com/en/publications/vietnam-enacts-landmark-law-on-personal-data-protection-stable-standing-with-stricter-compliance), 2026-11-12</sub>
- `authority:` **Ministry of Public Security (A05 department)**  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `penalty_ceiling:` **5% of prior-year revenue for cross-border violations; 10x revenue gained for illegal data trading; VND 3B otherwise**  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- **MPS — A05 department** (Cybersecurity and High-Tech Crime Prevention) receives dossiers and breach notices. Penalties (web-sourced): **illegal data trading — up to 10× revenue gained**; **cross-border violations — up to 5% of prior-year annual revenue** (min VND 3B); other violations — max VND 3B. Criminal tier: *not located in sources*.  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric**  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `default_posture:` **opt-in**  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `sensitive_consent:` *not located*  
  <sub>from 2026-01-01</sub>
- `basis_model:` consent-centric with enumerated exemptions (legitimate-rights defense, contractual necessity for service providers, other cases per law). **Art. 9 = consent:** voluntary, informed, explicit, granular across data types/purposes/controllers, easily revocable (per earlier PDPL check). Specifics delegated to Decree 356/2025. Tag: `PROCEDURAL`.  
  <sub>from 2026-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Collect and process personal data only within the proper scope and for specific and clear purposes. (Law 91/2025/QH15 Art. 3(2)) `[VERIFY - The text is a scope-and-purpose limit; reading it as a necessity test follows secondary commentary that Art. 3 includes data minimisation.]`  
  <sub>from 2026-01-01 · [primary](https://english.luatvietnam.vn/dan-su/law-on-personal-data-protection-law-no-91-2025-qh15-405135-d1.html), 2026-11-12</sub>
- Minimization within the consent-granularity model; dedicated statutory hook *not located* `[UNVERIFIED — the PDPL principles article; sources reviewed give no number]`. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2026-01-01 · P1 · `ARCH-DISSOLVES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Per-purpose granular consent binds processing** (Art. 9)  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- Per-purpose granular consent binds processing (Art. 9 structure). P2. Tag: `PROCEDURAL`.  
  <sub>from 2026-01-01 · P2 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list**  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `categories:` **health, financial-account-credentials, biometric, precise-geolocation**  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `sensitive_model:` two-tier (basic/sensitive) retained; **category lists delegated to the implementing decree** (Decree 356/2025) — sector safeguards named for health, financial, biometric, location data. Tag: `ARCH-DISSOLVES` where provable-not-disclosable; else `PROCEDURAL`.  
  <sub>from 2026-01-01 · `ARCH-DISSOLVES` · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, objection**  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `response_days:` **10** - Respond within 2 working days. Complete access, correction or provision within 10 days; withdrawal, restriction or objection within 15; deletion within 20. Longer where a processor or third party is involved. (Decree 356/2025/ND-CP Art. 5)  
  <sub>from 2026-01-01 · [primary](https://english.luatvietnam.vn/decree-no-356-2025-nd-cp-dated-december-31-2025-of-the-government-detailing-a-number-of-articles-and-measures-for-the-implementation-of-the-law-on-p-422896-doc1.html), 2026-11-13</sub>
- Rights retained from the Decree-13 regime with clarifications — **rights sit at Art. 4** (per PDPL check): informed, access, revoke consent, amend, erase, restrict, object. **Novel: statutory data-subject *obligations*** (self-protection, respecting others' data, accuracy) — unique among modeled regimes. Response clocks: *not located*. Tag: `PROCEDURAL`.  
  <sub>from 2026-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Store personal data for a period appropriate to the purpose of processing. A deletion request must be fulfilled within 20 days. (Law 91/2025/QH15 Art. 3(3); Decree 356/2025/ND-CP Art. 5)  
  <sub>from 2026-01-01 · [primary](https://english.luatvietnam.vn/dan-su/law-on-personal-data-protection-law-no-91-2025-qh15-405135-d1.html), 2026-11-12</sub>
- Erasure right at Art. 4; retention rules delegated to decree — *not located*. P4. Tag: `ARCH-SATISFIES`.  
  <sub>from 2026-01-01 · P4 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock**  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `authority_deadline_hours:` **72**  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `clock_model:` fixed-clock — **72 hours from detection to A05** (revised from Decree 13's "from occurrence"); **individual notice for biometric-data incidents and financial-services incidents** (an incident-class trigger, unique among modeled regimes). Tag: duty `PROCEDURAL`.  
  <sub>from 2026-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A9 - Children

- `age_source:` **statutory** - The Law has specific rules for children's data, with a tier at age 7. `[VERIFY - Sources conflict: the record's note says parental consent is general with dual consent from age 7; one firm reads the Law as requiring dual consent only for processing that discloses a child's private life. No child_age is recorded.]`  
  <sub>from 2026-01-01 · [secondary](https://conventuslaw.com/?p=128377), 2026-11-12</sub>
- Parental consent generally; **dual consent (child + parent) where data concerns private life/personal secrets and the child is 7+** — the only modeled regime with a child-co-consent mechanic. Tag: `PROCEDURAL`.  
  <sub>from 2026-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **accountability** - Filing, not approval: a transfer impact assessment goes to the Ministry of Public Security within 60 days of the first transfer; the Ministry can order transfers stopped. `[VERIFY - No enum value fits a filing model exactly; `accountability` is the nearest. Not `approval-based`.]`  
  <sub>from 2026-01-01 · [secondary](https://connectontech.bakermckenzie.com/?p=5530), 2026-11-12</sub>
- `transfer_model:` assessment-dossier (filing, not approval): **Data Processing Impact Assessment + Transfer Impact Assessment dossiers to A05**; 6-month update cycle on change; immediate update on restructuring/new provider/new business line. **No data-localization requirement appears in the PDPL text reviewed** — the Decree-13-era localization claim did not carry over `[UNVERIFIED — Vietnam's separate Cybersecurity Law 2018 / Decree 53/2022 localization regime may still apply to in-scope services; confirm before relying on the absence]`. Enforcement teeth: 5%-of-revenue penalty tier attaches here. Tag: `PROCEDURAL` (dossiers) + `ARCH-DISSOLVES` for non-personal-before-export.  
  <sub>from 2026-01-01 · `PROCEDURAL` · `ARCH-DISSOLVES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A11 - Security safeguards

- `standard:` **principles** - Implement institutional, technical and human measures to protect personal data. (Law 91/2025/QH15 Art. 3(4)) `[VERIFY - Separate decrees are reported to make encryption compulsory in some cases; not read.]`  
  <sub>from 2026-01-01 · [secondary](https://www.dlapiperdataprotection.com/?c=VN&t=law), 2026-11-12</sub>
- Delegated to decree; *not located*. **P7**. Tag: `ARCH-SATISFIES` pending anchor.  
  <sub>from 2026-01-01 · P7 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered**  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `dpia_model:` **mandatory-filing** — DPIA (and TIA) dossiers *submitted to the regulator*, not kept on file: the strictest assessment form among modeled regimes; 6-month update cadence. DPO-or-department (or external provider) mandatory, detail in decree; 5-year small-enterprise grace. Tag: `PROCEDURAL`.  
  <sub>from 2026-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
