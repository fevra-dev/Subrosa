# Record: Vietnam - PDPL (Law No. 91/2025/QH15)

> **GENERATED** from `taxonomy/data/vn-pdpl.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `vn-pdpl` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `vn-pdpl` | Law on Personal Data Protection No. 91/2025/QH15 (enacted June 26 2025, effective January 1 2026) + implementing Decree No. 356/2025/ND-CP (issued Dec 31 2025, effective Jan 1 2026) - Law 91 read in Vietnamese in the Official Gazette (Công báo Nos. 971+972, 24 July 2025) on the Government's site; earlier readings in a copy of the same Gazette text and in an English translation of the Decree. | in force 2026-01-01 | 2026-11-14 ([source](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Sanctions decree for the PDPL | Decree 330/2026/ND-CP, issued and effective 2026-08-19, sets the detailed sanctions framework. Its amounts were not read. | 2026-11-12 ([source](https://www.tilleke.com/insights/vietnam-issues-cybersecurity-and-personal-data-protection-sanctions-decree/19/)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - Applies to foreign agencies, organisations and individuals directly involved in or related to processing personal data of Vietnamese citizens. (Decree 356/2025/ND-CP Art. 2(3))  
  <sub>from 2026-01-01 · [primary](https://english.luatvietnam.vn/decree-no-356-2025-nd-cp-dated-december-31-2025-of-the-government-detailing-a-number-of-articles-and-measures-for-the-implementation-of-the-law-on-p-422896-doc1.html), 2026-11-12</sub>
- `scope:` **Vietnamese and foreign agencies, organisations and individuals processing personal data of Vietnamese citizens; small and micro enterprises get graduated relief** - Vietnamese agencies, organisations and individuals; foreign ones in Vietnam; and foreign ones directly engaged or involved in processing the personal data of Vietnamese citizens. Read in the Official Gazette's English translation. (Law 91/2025/QH15 Art. 1(2))  
  <sub>from 2026-01-01 · [primary](https://static3.luatvietnam.vn/uploaded/vietlawfile/2025/7/91_2025_qh15_incom_110725173542.pdf), 2026-11-14</sub>
- Controllers/processors of Vietnamese personal data. **Graduated application:** small/startup enterprises get a 5-year grace period (from Jan 1 2026) on DPIA and DPO duties; household/micro-enterprises exempt — carve-outs: entities providing data-processing services, directly processing sensitive data, or processing large subject volumes get no grace.  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - A data subject may complain, denounce, sue and claim compensation; controllers are liable to data subjects for damage caused by violations. No amounts are set. (Law 91/2025/QH15 Arts. 4(1)(dd), 8(1), 37)  
  <sub>from 2026-01-01 · [primary](https://static3.luatvietnam.vn/uploaded/vietlawfile/2025/7/91_2025_qh15_incom_110725173542.pdf), 2026-11-14</sub>
- `authority:` **Ministry of Public Security (A05 department)** - The agency in charge of personal data protection under the Ministry of Public Security; the Ministry is the focal state management body, except for matters under the Ministry of National Defence. (Law 91/2025/QH15 Arts. 33, 36)  
  <sub>from 2026-01-01 · [primary](https://static3.luatvietnam.vn/uploaded/vietlawfile/2025/7/91_2025_qh15_incom_110725173542.pdf), 2026-11-14</sub>
- `penalty_ceiling:` **5% of prior-year revenue for cross-border violations; 10 times the illicit gain for buying or selling personal data; VND 3 billion otherwise; half for individuals** - Maximum administrative fines for organisations. The multiple for data trading is of the illicit gain, not of revenue. Where there is no revenue or gain the VND 3 billion cap applies. (Law 91/2025/QH15 Art. 8)  
  <sub>from 2026-01-01 · [primary](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf), 2026-11-14</sub>
- **MPS — A05 department** (Cybersecurity and High-Tech Crime Prevention) receives dossiers and breach notices. Penalties (web-sourced): **illegal data trading — up to 10× revenue gained**; **cross-border violations — up to 5% of prior-year annual revenue** (min VND 3B); other violations — max VND 3B. Criminal tier: *not located in sources*.  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric** - Processing rests on the data subject's consent; the Law lists the cases where consent is not needed, such as emergencies, state administration and other cases set by law. There is no legitimate-interests basis. (Law 91/2025/QH15 Arts. 9, 19(1))  
  <sub>from 2026-01-01 · [primary](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf), 2026-11-14</sub>
- `default_posture:` **opt-in** - Consent must be voluntary, informed, clear and specific, given per purpose and not bundled; silence or non-response is not consent. (Law 91/2025/QH15 Art. 9)  
  <sub>from 2026-01-01 · [primary](https://static3.luatvietnam.vn/uploaded/vietlawfile/2025/7/91_2025_qh15_incom_110725173542.pdf), 2026-11-14</sub>
- `sensitive_consent:` **opt-in-explicit** - The Law sets no separate rule for sensitive data, but every consent must be voluntary, informed, clear and specific, given per purpose, and verifiable or in a written, printable or copyable form; silence is not consent. (Law 91/2025/QH15 Art. 9(2)-(4))  
  <sub>from 2026-01-01 · [primary](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf), 2026-11-14</sub>
- `basis_model:` consent-centric with enumerated exemptions (legitimate-rights defense, contractual necessity for service providers, other cases per law). **Art. 9 = consent:** voluntary, informed, explicit, granular across data types/purposes/controllers, easily revocable (per earlier PDPL check). Specifics delegated to Decree 356/2025. Tag: `PROCEDURAL`.  
  <sub>from 2026-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Collect and process personal data only within the proper scope and for specific and clear purposes. (Law 91/2025/QH15 Art. 3(2)) `[VERIFY - The text is a scope-and-purpose limit; reading it as a necessity test follows secondary commentary that Art. 3 includes data minimisation.]`  
  <sub>from 2026-01-01 · [primary](https://english.luatvietnam.vn/dan-su/law-on-personal-data-protection-law-no-91-2025-qh15-405135-d1.html), 2026-11-12</sub>
- Minimization within the consent-granularity model; dedicated statutory hook *not located* `[UNVERIFIED — the PDPL principles article; sources reviewed give no number]`. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2026-01-01 · P1 · `ARCH-DISSOLVES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Per-purpose granular consent binds processing** - Consent is given for each specific purpose and may not be bundled with other purposes; data may be collected and processed only within the stated scope and purpose. (Law 91/2025/QH15 Arts. 3(2), 9)  
  <sub>from 2026-01-01 · [primary](https://static3.luatvietnam.vn/uploaded/vietlawfile/2025/7/91_2025_qh15_incom_110725173542.pdf), 2026-11-14</sub>
- Per-purpose granular consent binds processing (Art. 9 structure). P2. Tag: `PROCEDURAL`.  
  <sub>from 2026-01-01 · P2 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list**  
  <sub>from 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `categories:` **racial-ethnic-origin, political-opinions, religious-beliefs, health, biometric, genetic, sexual-orientation, criminal-data, precise-geolocation, financial-account-credentials** - The Law leaves the list to the Government. The Decree lists: racial or ethnic origin; political and religious views; private life and personal or family secrets; health; biometric and genetic data; sexual life or orientation; crime and violation data held by law enforcement; location from positioning services; e-identification credentials and images of identity cards; banking credentials, card details and financial transaction records; tracking of online behaviour; and other data the law requires to be kept confidential. Private-life secrets, identity-card images and behavioural tracking have no vocabulary slug. (Decree 356/2025/ND-CP Art. 4; Law 91/2025/QH15 Art. 2)  
  <sub>from 2026-01-01 · [primary](https://english.luatvietnam.vn/decree-no-356-2025-nd-cp-dated-december-31-2025-of-the-government-detailing-a-number-of-articles-and-measures-for-the-implementation-of-the-law-on-p-422896-doc1.html), 2026-11-14</sub>
- `sensitive_model:` two-tier (basic/sensitive) retained; **category lists delegated to the implementing decree** (Decree 356/2025) — sector safeguards named for health, financial, biometric, location data. Tag: `ARCH-DISSOLVES` where provable-not-disclosable; else `PROCEDURAL`.  
  <sub>from 2026-01-01 · `ARCH-DISSOLVES` · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, objection, portability** - To be informed; to consent, refuse or withdraw consent; to access and have data corrected; to request provision, deletion or restriction and to object; to complain, sue and claim compensation; to request protective measures. The Decree's time limits treat provision of data as data portability. (Law 91/2025/QH15 Art. 4(1); Decree 356/2025/ND-CP Art. 5)  
  <sub>from 2026-01-01 · [primary](https://static3.luatvietnam.vn/uploaded/vietlawfile/2025/7/91_2025_qh15_incom_110725173542.pdf), 2026-11-14</sub>
- `response_days:` **10** - Reply within 2 working days. Access, correction and portability carried out within 10 days; withdrawal of consent, restriction and objection within 15; deletion within 20. One extension per request, of 10, 15 or 20 days respectively. The floor field takes the shortest performance period. (Decree 356/2025/ND-CP Art. 5(2)-(5))  
  <sub>from 2026-01-01 · [primary](https://english.luatvietnam.vn/decree-no-356-2025-nd-cp-dated-december-31-2025-of-the-government-detailing-a-number-of-articles-and-measures-for-the-implementation-of-the-law-on-p-422896-doc1.html), 2026-11-14</sub>
- Rights retained from the Decree-13 regime with clarifications — **rights sit at Art. 4** (per PDPL check): informed, access, revoke consent, amend, erase, restrict, object. **Novel: statutory data-subject *obligations*** (self-protection, respecting others' data, accuracy) — unique among modeled regimes. Response clocks: *not located*. Tag: `PROCEDURAL`.  
  <sub>from 2026-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Store personal data for a period appropriate to the purpose of processing. A deletion request must be fulfilled within 20 days. (Law 91/2025/QH15 Art. 3(3); Decree 356/2025/ND-CP Art. 5)  
  <sub>from 2026-01-01 · [primary](https://english.luatvietnam.vn/dan-su/law-on-personal-data-protection-law-no-91-2025-qh15-405135-d1.html), 2026-11-12</sub>
- Erasure right at Art. 4; retention rules delegated to decree — *not located*. P4. Tag: `ARCH-SATISFIES`.  
  <sub>from 2026-01-01 · P4 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - Violations that may harm national defence, security, public order or a data subject's life, health, honour, dignity or property must be reported to the agency in charge within 72 hours of detection. The trigger is a violation of the law, not only a security breach. (Law 91/2025/QH15 Art. 23)  
  <sub>from 2026-01-01 · [primary](https://static3.luatvietnam.vn/uploaded/vietlawfile/2025/7/91_2025_qh15_incom_110725173542.pdf), 2026-11-14</sub>
- `authority_deadline_hours:` **72** - 72 hours from detection. (Law 91/2025/QH15 Art. 23)  
  <sub>from 2026-01-01 · [primary](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf), 2026-11-14</sub>
- `clock_start:` **discovery** - From detection of the violation. (Law 91/2025/QH15 Art. 23)  
  <sub>from 2026-01-01 · [primary](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf), 2026-11-14</sub>
- `clock_model:` fixed-clock — **72 hours from detection to A05** (revised from Decree 13's "from occurrence"); **individual notice for biometric-data incidents and financial-services incidents** (an incident-class trigger, unique among modeled regimes). Tag: duty `PROCEDURAL`.  
  <sub>from 2026-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A9 - Children

- `age_source:` **statutory** - Legal representatives exercise rights for children; publishing a child's private information needs the consent of both the child and the representative once the child is seven or older. The Law sets no general age of digital consent. (Law 91/2025/QH15 Art. 24)  
  <sub>from 2026-01-01 · [primary](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf), 2026-11-14</sub>
- Parental consent generally; **dual consent (child + parent) where data concerns private life/personal secrets and the child is 7+** — the only modeled regime with a child-co-consent mechanic. Tag: `PROCEDURAL`.  
  <sub>from 2026-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **filing** - A cross-border transfer impact assessment dossier must be filed with the agency in charge within 60 days of the first transfer, once for the organisation's operating life and then kept up to date. (Law 91/2025/QH15 Arts. 20, 22)  
  <sub>from 2026-01-01 · [primary](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf), 2026-11-14</sub>
- `transfer_model:` assessment-dossier (filing, not approval): **Data Processing Impact Assessment + Transfer Impact Assessment dossiers to A05**; 6-month update cycle on change; immediate update on restructuring/new provider/new business line. **No data-localization requirement appears in the PDPL text reviewed** — the Decree-13-era localization claim did not carry over `[UNVERIFIED — Vietnam's separate Cybersecurity Law 2018 / Decree 53/2022 localization regime may still apply to in-scope services; confirm before relying on the absence]`. Enforcement teeth: 5%-of-revenue penalty tier attaches here. Tag: `PROCEDURAL` (dossiers) + `ARCH-DISSOLVES` for non-personal-before-export.  
  <sub>from 2026-01-01 · `PROCEDURAL` · `ARCH-DISSOLVES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `transfer_assessment:` **yes** - A cross-border transfer impact assessment dossier, filed with the agency in charge within 60 days of the first transfer and kept up to date. (Law 91/2025/QH15 Art. 20)  
  <sub>from 2026-01-01 · [primary](https://static3.luatvietnam.vn/uploaded/vietlawfile/2025/7/91_2025_qh15_incom_110725173542.pdf), 2026-11-14</sub>

## A11 - Security safeguards

- `standard:` **principles** - Implement coordinated and effective institutional, technical and human measures to protect personal data. (Law 91/2025/QH15 Art. 3(4)) `[VERIFY - Separate decrees are reported to make encryption compulsory in some cases; not read.]`  
  <sub>from 2026-01-01 · [primary](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf), 2026-11-14</sub>
- Delegated to decree; *not located*. **P7**. Tag: `ARCH-SATISFIES` pending anchor.  
  <sub>from 2026-01-01 · P7 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** - Controllers file a processing impact assessment dossier within 60 days of first processing and update it every six months on change, or at once after listed events. (Law 91/2025/QH15 Arts. 21-22)  
  <sub>from 2026-01-01 · [primary](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf), 2026-11-14</sub>
- `dpia_model:` **mandatory-filing** — DPIA (and TIA) dossiers *submitted to the regulator*, not kept on file: the strictest assessment form among modeled regimes; 6-month update cadence. DPO-or-department (or external provider) mandatory, detail in decree; 5-year small-enterprise grace. Tag: `PROCEDURAL`.  
  <sub>from 2026-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
