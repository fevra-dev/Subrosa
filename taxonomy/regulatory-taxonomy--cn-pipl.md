# Record: China - PIPL

> **GENERATED** from `taxonomy/data/cn-pipl.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `cn-pipl` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-14 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `cn-pipl` | Personal Information Protection Law of the PRC, promulgated Aug 20 2021, effective Nov 1 2021 | in force 2021-11-01 | 2026-11-14 ([source](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm)) |
| `cn-incident-2025` | National Cybersecurity Incident Reporting Management Measures (CAC, 2025-09-11) | in force 2025-11-01 | 2026-11-14 ([source](https://www.cac.gov.cn/2025-09/15/c_1759583017717009.htm)) |
| `cn-ndsmr` | Network Data Security Management Regulations (State Council Order No. 790) | enacted 2024-09-24 · in force 2025-01-01 | 2026-11-14 ([source](https://www.cac.gov.cn/2024-09/30/c_1729384452307680.htm)) |
| `cn-csl-2025` | NPCSC Decision amending the Cybersecurity Law (2025-10-28) | enacted 2025-10-28 · in force 2026-01-01 | 2026-11-14 ([source](https://www.ncsti.gov.cn/zcfg/flfg/202510/t20251029_223557.html)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Adjacent law: amended Cybersecurity Law | In force 2026-01-01; read 2026-11-14. Personal-information duties stay with the PIPL (new Art. 42(2)); PI violations are penalised under the relevant laws (Art. 71); security-duty fines raised (Art. 61). See the cn-csl-2025 cells | 2026-11-14 ([source](https://www.ncsti.gov.cn/zcfg/flfg/202510/t20251029_223557.html)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - Applies to processing abroad of personal information of individuals in China where the purpose is to provide them products or services, to analyse or assess their behaviour, or in other cases set by law; such overseas processors must set up a dedicated body or appoint a representative in China and report it. (Arts. 3(2), 53)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- `scope:` **Processing within China, and processing abroad to provide products or services to, or to analyse the behaviour of, individuals in China** (Art. 3)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Personal information is information about an identified or identifiable natural person recorded electronically or otherwise, excluding anonymised information; anonymisation means the person cannot be identified and the processing cannot be reversed. Processing covers collection, storage, use, processing, transmission, provision, disclosure and deletion. (Arts. 4, 73(4))  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - An individual may sue if a processor refuses a rights request (Art. 50); infringement liability is fault-presumed, with damages by the individual's loss or the processor's gain, or as the court determines (Art. 69); procuratorates, designated consumer organisations and CAC-designated organisations may bring public-interest suits where many individuals are harmed (Art. 70). (Arts. 50, 69, 70)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- `authority:` **Cyberspace Administration of China (CAC), with sector regulators** - The CAC coordinates personal information protection and related supervision; State Council departments act within their remits and local authorities as the State sets; together they are the 'departments performing personal information protection duties'. (Art. 60)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- `penalty_ceiling:` **RMB 50M or 5% of prior-year revenue; responsible individuals up to RMB 1M** - Ordinary violations: correction, warning, confiscation of unlawful gains, suspension or termination of offending apps, and on refusal to correct up to RMB 1M (responsible individuals RMB 10,000-100,000). Serious violations, by provincial-level or higher authorities: up to RMB 50M or 5% of prior-year turnover, suspension of business, revocation of licences, and responsible individuals RMB 100,000-1M plus bans from senior roles. (Art. 66)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Enforcement sits with the CAC and sector departments (Art. 60); penalties are two-tier (Art. 66). Responsible individuals face personal fines and bans from senior roles. See the typed A1 cells. (Arts. 60, 66)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Regulation fines: for listed violations (including Arts. 12 and 22 and platform duties) up to RMB 1M with suspension or licence revocation, and RMB 10,000-100,000 for responsible individuals; personal-information violations not listed fall back to the PIPL's Art. 66. (NDSMR Arts. 55, 58)  
  <sub>from 2025-01-01 · [primary](https://www.cac.gov.cn/2024-09/30/c_1729384452307680.htm), 2026-11-14</sub>
- Amended Cybersecurity Law: network operators processing personal information must comply with the Civil Code and the PIPL (Art. 42(2)); personal-information violations are penalised under the relevant laws, not the CSL (Art. 71). Security-duty fines rise: RMB 10,000-50,000 base for general operators, up to RMB 500,000 on refusal or harm; RMB 500,000-2M for serious harm such as large-scale data leaks; RMB 2-10M for especially serious harm, with personal fines up to RMB 1M (Art. 61). New AI clause (Art. 20) and mitigation under the Administrative Penalty Law (Art. 73). (CSL Arts. 20, 42(2), 61, 71, 73 (as amended))  
  <sub>from 2026-01-01 · [primary](https://www.ncsti.gov.cn/zcfg/flfg/202510/t20251029_223557.html), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases** - Seven bases: consent; necessity for a contract with the individual or for HR management under lawful rules or collective contracts; statutory duties; public-health emergencies or protecting life, health or property in emergencies; news reporting and public-opinion oversight within reasonable limits; information the individual disclosed or that was lawfully disclosed, within reasonable limits; other cases set by law. No legitimate-interests basis. (Art. 13)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- `default_posture:` **opt-in** - Consent must be informed, voluntary and explicit; separate or written consent where the law requires; fresh consent when the purpose, method or categories change. (Art. 14)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- `sensitive_consent:` **opt-in-explicit** - Separate consent for sensitive personal information, written where law or regulation requires. (Art. 29)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Consent is one of seven bases (Art. 13), not the default for every use, but there is no legitimate-interests basis - a structural gap compared with GDPR. Consent standard: informed, voluntary, explicit, refreshed on change (Art. 14). (Arts. 13-14)  
  <sub>from 2021-11-01 · `PROCEDURAL` · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Consent-based processing: collect only what the product or service needs; no consent obtained by misleading, fraud or coercion; separate consent for sensitive information; guardian consent under 14; no repeated consent requests after an explicit refusal; fresh consent on change. Processing rules must be published in one place, prominently and clearly, including retention periods and how to exercise each right, with separate rules for under-14s. (NDSMR Arts. 21-22)  
  <sub>from 2025-01-01 · [primary](https://www.cac.gov.cn/2024-09/30/c_1729384452307680.htm), 2026-11-14</sub>

## A3 - Collection limitation

- `test_type:` **minimum-necessary** - A clear and reasonable purpose, directly related processing, the method with the least impact on the individual's rights, collection limited to the minimum scope needed, and no excessive collection. (Art. 6)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Minimum-necessary plus an express prohibition on excessive collection, and a least-impact method requirement. (Art. 6)  
  <sub>from 2021-11-01 · P1 · `ARCH-DISSOLVES` · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Processing must be directly related to the purpose and use the method with least impact** (Arts. 6, 14)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Processing directly related to the purpose; a change of purpose, method or categories needs fresh consent where consent is the basis. (Arts. 6, 14(2))  
  <sub>from 2021-11-01 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Sensitive personal information may be processed only with a specific purpose, real necessity and strict protection, and separate consent; minors' information under 14 is sensitive by definition. (Arts. 28-29, 31)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- `categories:` **biometric, religious-beliefs, health, financial-account-credentials, precise-geolocation** - Information whose leak or misuse readily harms dignity or personal or property safety: biometrics, religious beliefs, specific identities (no slug), medical and health, financial accounts, whereabouts, and any information of minors under 14 (no slug). (Art. 28)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Heightened-requirements list rather than a prohibition: specific purpose, sufficient necessity, strict protection and separate consent (Arts. 28-29); a PIA is required before processing (Art. 55). (Arts. 28-29, 55)  
  <sub>from 2021-11-01 · `ARCH-DISSOLVES` · `PROCEDURAL` · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, objection, portability, adm** - Know and decide, and restrict or refuse processing (Art. 44); access and copy (Art. 45(1)); transfer to another processor where CAC conditions are met (Art. 45(3)); correction and completion (Art. 46); erasure on listed grounds (Art. 47); explanation of, and refusal of, solely automated decisions with major impact (Art. 24). (Arts. 24, 44-47)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- `response_days:` **none** - No fixed period in the Law: processors keep a convenient mechanism for requests and give reasons for any refusal; a refused individual may sue (PIPL Art. 50). The 2025 Regulations add only 'promptly', with no unreasonable conditions (Art. 23). The 15-working-day figure in practice comes from a recommended national standard, not law. (PIPL Art. 50; NDSMR Art. 23)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Rights at Arts. 44-47 and 24; requests handled through a convenient mechanism with reasons for refusal (Art. 50). Guardians act for minors under 14 (Art. 31). (Arts. 24, 31, 44-47, 50)  
  <sub>from 2021-11-01 · `PROCEDURAL` · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Processors must accept requests to access, copy, correct, supplement, delete or restrict, to cancel accounts and to withdraw consent, through convenient channels, promptly. Portability: give a designated processor access where identity is verified, the data was provided by consent or under a contract, transfer is technically feasible and does not harm others; necessary fees only for excessive requests. Large platforms using automated push must offer an easy off switch for personalised recommendation and let users delete tags. (NDSMR Arts. 23, 25, 42)  
  <sub>from 2025-01-01 · [primary](https://www.cac.gov.cn/2024-09/30/c_1729384452307680.htm), 2026-11-14</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Retain only for the shortest period necessary for the purpose (Art. 19); the processor must delete on its own initiative when the purpose is achieved or lapses, the service ends or the retention period expires, consent is withdrawn, or processing breaks the law; where deletion is technically infeasible or a legal retention period runs, stop all processing except storage and security. (Arts. 19, 47)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Retention period disclosed in notice (Art. 17); self-executing deletion with listed triggers (Art. 47). (Arts. 17, 19, 47)  
  <sub>from 2021-11-01 · P4 · `ARCH-SATISFIES` · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Delete or anonymise data collected beyond necessity (including by automated collection), collected without lawful consent, or tied to a cancelled account; where a legal retention period runs or deletion is infeasible, stop all processing except storage and security. Records of providing or entrusting personal information kept at least three years. (NDSMR Arts. 12, 24)  
  <sub>from 2025-01-01 · [primary](https://www.cac.gov.cn/2024-09/30/c_1729384452307680.htm), 2026-11-14</sub>

## A8 - Breach notification

- `clock_model:` **promptness-standard** - On an actual or possible leak, tampering or loss, take remedial measures immediately and notify the authority and the individuals (categories, cause and possible harm; remedies; what individuals can do; contact). Individual notice may be skipped where measures effectively avoid harm, unless the authority requires it. (Art. 57)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- PIPL sets no number of hours. Since 2025-11-01 the CAC's incident-reporting measures add hour clocks for incidents rated relatively major or above, including leaks of 1 million people's information (see the dated cells). (Art. 57)  
  <sub>from 2021-11-01 · `PROCEDURAL` · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- `authority_deadline_hours:` **4** - Network operators report incidents rated relatively major or above to the provincial CAC within 4 hours; critical information infrastructure operators within 1 hour to their protection department and the police; central and state organs within 2 hours. An initial report may carry only the basics, with the rest supplemented; a final report within 30 days after handling ends. (Measures Arts. 4, 7, 8)  
  <sub>from 2025-11-01 · binds only above a scale threshold - conditional tier, not the baseline floor · [primary](https://www.cac.gov.cn/2025-09/15/c_1759583017717009.htm), 2026-11-14</sub>
- `stage notification -> authority` (trigger + **1 h**) - Critical information infrastructure operators report incidents rated relatively major or above within 1 hour, to their protection department and the police. (Measures Arts. 4, 7, 8)  
  <sub>from 2025-11-01 · binds only above a scale threshold - conditional tier, not the baseline floor · [primary](https://www.cac.gov.cn/2025-09/15/c_1759583017717009.htm), 2026-11-14</sub>
- `stage notification -> authority` (trigger + **2 h**) - Central and state organs report incidents rated relatively major or above within 2 hours. (Measures Arts. 4, 7, 8)  
  <sub>from 2025-11-01 · binds only above a scale threshold - conditional tier, not the baseline floor · [primary](https://www.cac.gov.cn/2025-09/15/c_1759583017717009.htm), 2026-11-14</sub>
- `threshold:` **Relatively major or above under the grading guide: typically personal information of 1 million or more people leaked or stolen, or direct loss of RMB 5 million or more (major: 10 million people or RMB 20 million; particularly major: 100 million people or RMB 100 million)** - Thresholds are indicative ('typically'); qualitative criteria also apply. Incidents below them are 'general' and outside the reporting procedure. (Measures Art. 4; Annex (grading guide))  
  <sub>from 2025-11-01 · [primary](https://www.cac.gov.cn/2025-09/15/c_1759583017717009.htm), 2026-11-14</sub>
- `threshold_kind:` **scale** - The stated typical criteria are counts of people (1 million or more) and amounts of loss (RMB 5 million or more), so the 4-hour clock binds only for the largest incidents and is recorded as conditional. (Measures Art. 4; Annex (grading guide))  
  <sub>from 2025-11-01 · [primary](https://www.cac.gov.cn/2025-09/15/c_1759583017717009.htm), 2026-11-14</sub>
- Keep an incident response plan and activate it immediately; report to the competent authorities as required; notify affected persons promptly where their rights are harmed (phone, SMS, messaging, e-mail or public notice); report suspected crimes. No fixed clock here: the hour clocks come from the 2025 incident-reporting measures. (NDSMR Art. 11)  
  <sub>from 2025-01-01 · [primary](https://www.cac.gov.cn/2024-09/30/c_1729384452307680.htm), 2026-11-14</sub>

## A9 - Children

- `age_source:` **statutory** (Arts. 28, 31)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- `child_age:` **14** - Under 14: parent or guardian consent and dedicated processing rules; such information is sensitive by definition. (Arts. 28, 31)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- **Under 14** - minors' information is sensitive (Art. 28): guardian consent and dedicated processing rules (Art. 31). (Arts. 28, 31)  
  <sub>from 2021-11-01 · `PROCEDURAL` · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **approval-based** - One of: a CAC security assessment, certification, the CAC standard contract, or other conditions set by law or the CAC; the recipient must meet PIPL-level protection. CII operators and processors over CAC-set volumes store data in China and pass a security assessment to transfer. (Arts. 38, 40)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Volume bands since 2024-03-22 (counted from 1 January each year, non-CII processors): under 100,000 people's non-sensitive information, exempt; 100,000 to under 1 million non-sensitive, or under 10,000 sensitive, standard contract or certification; over 1 million non-sensitive, over 10,000 sensitive, or any important data, CAC security assessment, valid three years and extendable. CII operators always need an assessment. Also exempt: transfers necessary for a contract with the individual, cross-border HR, emergencies, and data collected abroad and re-exported; free trade zones may publish negative lists. Replaces the earlier 2022 thresholds in this note. (Provisions on Promoting and Regulating Cross-Border Data Flows (CAC Order No. 16), Arts. 3-9)  
  <sub>from 2021-11-01 · `PROCEDURAL` · `ARCH-DISSOLVES` · [primary](https://www.cac.gov.cn/2024-03/22/c_1712776611775634.htm), 2026-11-14</sub>
- Personal information may go abroad on any of eight grounds: CAC security assessment, certification, the standard contract, necessity for a contract with the individual, cross-border HR, legal duties, emergencies, or other conditions set by law or the CAC; important data always needs an assessment, but data not notified or published as important need not be declared; transfers stay within the approved scope. (NDSMR Arts. 35-38)  
  <sub>from 2025-01-01 · [primary](https://www.cac.gov.cn/2024-09/30/c_1729384452307680.htm), 2026-11-14</sub>
- `transfer_assessment:` **yes** - A personal information protection impact assessment is required before providing personal information abroad, alongside the transfer mechanism itself. (PIPL Arts. 38, 55(4))  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>

## A11 - Security safeguards

- `standard:` **principles** (Art. 51)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- Internal rules and procedures; classified management; encryption and de-identification; access limits and training; incident response plans; and other measures (Art. 51). Processors above CAC volumes appoint a protection officer (Art. 52). (Arts. 51-52)  
  <sub>from 2021-11-01 · P7 · `ARCH-SATISFIES` · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** (Arts. 55-56)  
  <sub>from 2021-11-01 · [primary](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), 2026-11-14</sub>
- PIA before processing sensitive information, automated decision-making, entrusting, sharing or disclosing, overseas transfer, and other processing with major impact; it covers lawfulness and necessity, impact and risk, and the adequacy of safeguards; reports kept three years (PIPL Arts. 55-56). Since 2025-05-01 processors of more than 10 million people's information must run a compliance audit at least every two years, and authorities may order audits after incidents or where risk is high. (PIPL Arts. 54-56, 64; Compliance Audit Measures (CAC Order No. 18))  
  <sub>from 2021-11-01 · `PROCEDURAL` · [primary](https://www.cac.gov.cn/2025-02/14/c_1741232791991016.htm), 2026-11-14</sub>
- Processors of more than 10 million people's personal information take on the important-data duties: a network data security responsible person from management and a security management body that sets policies and incident plans and runs risk monitoring, assessments, drills and training. Large platforms (50 million registered or 10 million monthly active users) publish an annual personal-information social responsibility report. (NDSMR Arts. 28, 30, 32, 44, 62(8))  
  <sub>from 2025-01-01 · [primary](https://www.cac.gov.cn/2024-09/30/c_1729384452307680.htm), 2026-11-14</sub>
