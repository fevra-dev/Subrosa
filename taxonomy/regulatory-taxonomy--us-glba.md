# Sectoral Record: United States - GLBA

> **GENERATED** from `taxonomy/data/us-glba.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `us-glba` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `glba` | GLBA, 15 U.S.C. §§ 6801-6809; FTC Safeguards Rule, 16 CFR Part 314; FTC Privacy Rule, 16 CFR Part 313 - Safeguards Rule revised Dec 2021, enforced from 2023-06-09 | in force 2023-06-09 | 2026-11-12 ([source](https://public-inspection.federalregister.gov/2026-17331.pdf)) |
| `safeguards-2023` | Safeguards Rule amendment - notification events (published 2023-11-13) | enacted 2023-11-13 · in force 2024-05-13 | 2026-11-12 ([source](https://public-inspection.federalregister.gov/2026-17331.pdf)) |

The most prescriptive US security regulation outside HIPAA. Minimized holdings shrink both the inventory duty and the disposal surface.

**Migration note (2026-11-12):** the prose record (stamped 2026-07-05) had no breach-notification duty. There has been one since 2024-05-13: the Safeguards Rule requires notice to the FTC within 30 days of discovering a notification event involving 500 or more consumers. Added on A8.

## S0 - Scope trigger

**Data:** financial · **Where:** us

**Nonpublic personal information x financial institution under FTC jurisdiction.** Non-bank entities significantly engaged in financial activities: mortgage brokers, payday lenders, tax preparers, auto dealers, credit counselors, debt collectors, non-SEC investment advisers. The FTC has signaled crypto exchanges, DeFi platforms and NFT marketplaces handling financial data may be in scope - verify current guidance.

## S1 - Enforcement

- `authority:` **CFPB, federal banking agencies, NCUA, SEC, state insurance authorities and the FTC, each for the institutions under it** - Enforced by the federal banking agencies (under 12 U.S.C. 1818), the NCUA, the SEC, state insurance authorities, the CFPB, and the FTC for any other financial institution. Read in the Code as in effect through Pub. L. 119-121. (15 U.S.C. § 6805(a))  
  <sub>from 2023-06-09 · [primary](https://uscode.house.gov/us/usc/119-121/t15/s6805/), 2026-11-14</sub>
- `penalty_ceiling:` **No amount in the Act; each regulator applies its own enforcement statute** - The enforcement section sets no penalty amount; violations are pursued under each enforcing agency's own statute, such as 12 U.S.C. 1818 for banks or the FTC Act. Previously recorded as USD 100,000 per violation, a figure that does not appear in the Act. (15 U.S.C. § 6805(a))  
  <sub>from 2023-06-09 · [primary](https://uscode.house.gov/us/usc/119-121/t15/s6805/), 2026-11-14</sub>
- `private_right_of_action:` **no** - The subchapter assigns enforcement to the listed agencies and gives individuals no right to sue. (15 U.S.C. § 6805)  
  <sub>from 2023-06-09 · [primary](https://uscode.house.gov/us/usc/119-121/t15/s6805/), 2026-11-14</sub>

## S2 - Obligation spine

- **§ 314.4 program:** qualified individual (a); written risk assessment (b); access controls (c)(1); **data inventory (c)(2)** - the closest US analog to GDPR Art. 30; encryption at rest and in transit (c)(5); MFA for anyone accessing customer information (c)(6); secure disposal within 2 years of last use (c)(8); change management (c)(9); annual penetration test and semiannual vulnerability assessments (d)(2); service-provider oversight (f); written incident-response plan (h); annual board reporting (i). Under 5,000 customer records exempts the pen-test and audit-trail items only (§ 314.6). (16 CFR § 314.4)  
  <sub>from 2023-06-09 · `ARCH-SATISFIES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A2** `default_posture:` **opt-out** - A financial institution may disclose nonpublic personal information to a nonaffiliated third party only after clearly disclosing that it may, giving the consumer a chance to opt out before the first disclosure, and explaining how. (15 U.S.C. § 6802(b)(1))  
  <sub>from 2023-06-09 · `PROCEDURAL` · [primary](https://www.govinfo.gov/link/uscode/15/6802), 2026-11-14</sub>
- **A7** `deletion_duty:` **self-executing** - Customer information must be securely disposed of no later than two years after it was last used to serve the customer, unless needed for business or legal reasons, with periodic review of the retention policy. The earlier cite to (c)(8) was wrong; (c)(8) is monitoring and logging. Read in the eCFR as of 2026-08-13. (16 CFR § 314.4(c)(6))  
  <sub>from 2023-06-09 · P4 · `ARCH-SATISFIES` · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-314), 2026-11-14</sub>
- **A8** `clock_model:` **fixed-clock** - The FTC must be notified as soon as possible and no later than 30 days after discovery of a notification event involving at least 500 consumers. (16 CFR § 314.4(j))  
  <sub>from 2024-05-13 · `PROCEDURAL` · `ARCH-SATISFIES` when customer information is encrypted and the key is not exposed · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-314), 2026-11-14</sub>
- **A8** `authority_deadline_hours:` **720** - 30 days after discovery, recorded as 720 hours. (16 CFR § 314.4(j)(1))  
  <sub>from 2024-05-13 · binds only above a scale threshold - conditional tier, not the baseline floor · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-314), 2026-11-14</sub>
- **A8** `threshold:` **Notification event: unencrypted customer information of 500 or more consumers acquired without authorization** - A notification event is the acquisition of unencrypted customer information without the authorisation of the individual it pertains to. (16 CFR §§ 314.2, 314.4(j))  
  <sub>from 2024-05-13 · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-314), 2026-11-14</sub>
- **A8** `threshold_kind:` **scale** - A size test only: 500 or more consumers. The clock is recorded as conditional. (16 CFR §§ 314.2, 314.4(j))  
  <sub>from 2024-05-13 · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-314), 2026-11-14</sub>
- **A8** `clock_start:` **discovery** - Treated as discovered on the first day the event is known to the institution; knowledge of any employee, officer or other agent, other than the person who committed it, counts. (16 CFR § 314.4(j)(2))  
  <sub>from 2024-05-13 · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-314), 2026-12-13</sub>
- **A11** `standard:` **prescriptive** - Named controls: access limits, data and system inventory, encryption in transit and at rest, secure development, multi-factor authentication, disposal, change management, and monitoring and logging, under a qualified individual. (16 CFR § 314.4(a), (c)(1)-(8))  
  <sub>from 2023-06-09 · P7 · `ARCH-SATISFIES` · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-314), 2026-11-14</sub>
- **A12** `dpia_model:` **risk-analysis-equivalent** - A written risk assessment, repeated periodically, and a written report to the board at least annually. Institutions holding data on fewer than 5,000 consumers are exempt from the written assessment, incident response plan and board report. (16 CFR §§ 314.4(b), (i), 314.6)  
  <sub>from 2023-06-09 · `PROCEDURAL` · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-314), 2026-11-14</sub>

## S4 - Interactions

- **exempts** `us-ca-ccpa` - GLBA-covered data is generally understood to be CCPA-exempt (Cal. Civ. Code § 1798.145(e)) - not in suite sources.

## S5 - Defined lists

- `identifiers:` **account-balances, transaction-history, credit-scores, payment-history, application-data** - Nonpublic personal information is personally identifiable financial information provided by a consumer, resulting from a transaction or service, or otherwise obtained by the institution, excluding publicly available information. The listed examples are the kinds this covers. (15 U.S.C. § 6809(4))  
  <sub>from 2023-06-09 · [primary](https://www.govinfo.gov/link/uscode/15/6808), 2026-11-14</sub>
