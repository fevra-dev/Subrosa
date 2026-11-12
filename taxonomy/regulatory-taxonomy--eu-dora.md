# Sectoral Record: EU - DORA

> **GENERATED** from `taxonomy/data/eu-dora.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `eu-dora` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `dora` | Regulation (EU) 2022/2554 (Digital Operational Resilience Act) | enacted 2022-12-14 · in force 2025-01-17 | 2026-11-12 ([source](https://www.legiscope.com/blog/nis2-enforcement-tracker-2026.html)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Digital Omnibus single entry point: effect on DORA incident reporting | Proposed only; ENISA would build the entry point within 18 months of the Omnibus entering into force | 2026-11-12 ([source](https://data.consilium.europa.eu/doc/document/WK-2399-2026-INIT/en/pdf)) |

The 4-hour initial notification is the tightest clock in the suite. Minimized client-data holdings shrink the "data affected" classification criterion - dissolution logic operating inside a resilience regulation.

**Migration note (2026-11-12):** no amendment to DORA itself was found. The Digital Omnibus proposes folding its incident reporting into a single EU entry point; that is tracked on the NIS2 record.

## S0 - Scope trigger

**Data:** financial · **Where:** eu

**Financial entities** - credit, payment and investment institutions, insurers, credit-rating agencies, crowdfunding, crypto-asset service providers under MiCA - and their **critical ICT third-party providers**, which are directly supervised. A CASP using AI tooling or cloud must run DORA third-party due diligence on it.

## S1 - Enforcement

- `authority:` **National financial supervisors (ECB for significant institutions, BaFin, etc.)**  
  <sub>from 2025-01-17 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S2 - Obligation spine

- **Art. 9:** information-security policy; encryption of data at rest and in transit (Art. 9(2)); access control; strong authentication; data classification. **Art. 10:** logging, anomaly detection, documented incident management. **Arts. 28-30:** ICT third-party contracts must cover data location, audit rights, security standards and incident reporting. (Arts. 9, 10, 28-30)  
  <sub>from 2025-01-17 · `ARCH-SATISFIES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A7** Art. 10 logging mandates make DORA a party to conflict C2; field-level log minimization is the resolution.  
  <sub>from 2025-01-17 · suite: `taxonomy/regulatory-taxonomy--conflicts.md`, 2026-07-05</sub>
- **A8** `clock_model:` **fixed-clock** (Art. 17)  
  <sub>from 2025-01-17 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A8** `authority_deadline_hours:` **4** - Initial notification within 4 hours of classifying a major incident (or 24 hours of awareness); intermediate report at 72 hours; final at one month. Plan the pipeline against this, not GDPR's 72 hours. (Art. 17) `[VERIFY - the suite anchors the clocks to Art. 17; the reporting article and its technical standards were not read]`  
  <sub>from 2025-01-17 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A8** `threshold:` **Major incident by classification: clients affected (over 10% or 50,000), duration over 24h, data loss over 0.1% of AUM, three or more member states, reputational impact** (Art. 17)  
  <sub>from 2025-01-17 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A10** Data-location terms must be contractualized with every ICT provider. (Arts. 28-30)  
  <sub>from 2025-01-17 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A11** `standard:` **prescriptive** - Encryption at rest and in transit is mandated - P7 as regulation. (Art. 9(2))  
  <sub>from 2025-01-17 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S4 - Interactions

- **layers** `eu-gdpr-uk` - Layered with GDPR: the personal-data-breach clock runs separately.
- **layers** `eu-nis2` - Understood to be *lex specialis* to NIS2 for financial entities - the standard rule, not stated in suite sources.

## S5 - Defined lists

- `identifiers:` **credit-institutions, payment-institutions, investment-firms, insurers, credit-rating-agencies, crowdfunding-providers, crypto-asset-service-providers, critical-ict-third-party-providers** - Financial-entity classes in scope.  
  <sub>from 2025-01-17 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
