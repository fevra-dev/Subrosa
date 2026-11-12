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

- `authority:` **FTC (15 U.S.C. § 6805); state attorneys general may also enforce**  
  <sub>from 2023-06-09 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- `penalty_ceiling:` **Civil penalties to USD 100,000 per violation; individuals to USD 10,000 and imprisonment**  
  <sub>from 2023-06-09 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- `private_right_of_action:` **no** - None - standard characterization, not stated in suite sources. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-06-09</sub>

## S2 - Obligation spine

- **§ 314.4 program:** qualified individual (a); written risk assessment (b); access controls (c)(1); **data inventory (c)(2)** - the closest US analog to GDPR Art. 30; encryption at rest and in transit (c)(5); MFA for anyone accessing customer information (c)(6); secure disposal within 2 years of last use (c)(8); change management (c)(9); annual penetration test and semiannual vulnerability assessments (d)(2); service-provider oversight (f); written incident-response plan (h); annual board reporting (i). Under 5,000 customer records exempts the pen-test and audit-trail items only (§ 314.6). (16 CFR § 314.4)  
  <sub>from 2023-06-09 · `ARCH-SATISFIES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A2** `default_posture:` **opt-out** - Privacy Rule: initial and annual notices, and an opt-out before NPI is shared with nonaffiliated third parties. (16 CFR Part 313)  
  <sub>from 2023-06-09 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A7** `deletion_duty:` **self-executing** - Secure disposal no later than 2 years after last use - the most specific retention mandate in US law. Schemas need a last-used date and an enforcement job. (§ 314.4(c)(8))  
  <sub>from 2023-06-09 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A8** `clock_model:` **fixed-clock** - Notice goes to the FTC, not to individuals; consumer notice still comes from state breach laws. Data is treated as unencrypted if the key was also taken.  
  <sub>from 2024-05-13 · `PROCEDURAL` · `ARCH-SATISFIES` when customer information is encrypted and the key is not exposed · [secondary](https://www.radarfirst.com/blog/what-you-need-to-know-about-the-ftc-safeguards-rule-amendment/), 2026-11-12</sub>
- **A8** `authority_deadline_hours:` **720** - As soon as possible and no later than 30 days after discovery.  
  <sub>from 2024-05-13 · [primary](https://public-inspection.federalregister.gov/2026-17331.pdf), 2026-11-12</sub>
- **A8** `threshold:` **Notification event: unencrypted customer information of 500 or more consumers acquired without authorization**  
  <sub>from 2024-05-13 · [primary](https://public-inspection.federalregister.gov/2026-17331.pdf), 2026-11-12</sub>
- **A11** `standard:` **prescriptive** - Encryption and MFA are mandatory, with no low-sensitivity carve-out. (§ 314.4(c)(5)-(6))  
  <sub>from 2023-06-09 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A12** `dpia_model:` **risk-analysis-equivalent** - Written risk assessment plus annual board reporting. (§ 314.4(b), (i))  
  <sub>from 2023-06-09 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S4 - Interactions

- **exempts** `us-ca-ccpa` - GLBA-covered data is generally understood to be CCPA-exempt (Cal. Civ. Code § 1798.145(e)) - not in suite sources.

## S5 - Defined lists

- `identifiers:` **account-balances, transaction-history, credit-scores, payment-history, application-data** - Nonpublic personal information: personally identifiable financial information that is not publicly available. (16 CFR § 313.3(n))  
  <sub>from 2023-06-09 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
