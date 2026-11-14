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

- `authority:` **National financial supervisors (ECB for significant institutions, BaFin, etc.)** - Sector supervisors under each financial entity's own legislation (for credit institutions the CRD authority, with the ECB for significant institutions); critical ICT third-party providers are overseen by a Lead Overseer among the ESAs, which may impose periodic penalty payments of up to 1% of average daily worldwide turnover for up to six months. Member States set the penalties for financial entities. (Arts. 35(6)-(9), 46, 50-51) `[VERIFY - Read in a law firm's reproduction of the Regulation that also highlights Digital Omnibus proposals; the extracted text did not preserve which passages are proposals, so wording that could be proposed (for example a single entry point in Art. 19(1)) is left out.]`  
  <sub>from 2025-01-17 · [primary](https://www.osborneclarke.com/system/files/documents/25/11/26/DORA-EU-2022_2054_EN_Omnibus.pdf), 2026-11-14</sub>

## S2 - Obligation spine

- **Art. 9:** ICT security policies for resilience, continuity and availability, covering data at rest, in use and in transit; access limited to what approved functions require; strong authentication; cryptographic key protection, with encryption applied according to data classification and risk assessment (9(4)(d)). **Art. 10:** prompt detection of anomalies, layered controls and alert thresholds. **Arts. 28-30:** the entity stays fully responsible; a register of all ICT contracts; contracts must state where functions are provided and data processed and stored, with advance notice of changes (Art. 30(2)(b)). (Arts. 9-10, 28, 30(2)) `[VERIFY - Read in a law firm's reproduction of the Regulation that also highlights Digital Omnibus proposals; the extracted text did not preserve which passages are proposals, so wording that could be proposed (for example a single entry point in Art. 19(1)) is left out.]`  
  <sub>from 2025-01-17 · `ARCH-SATISFIES` · `PROCEDURAL` · [primary](https://www.osborneclarke.com/system/files/documents/25/11/26/DORA-EU-2022_2054_EN_Omnibus.pdf), 2026-11-14</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A7** Art. 10 logging mandates make DORA a party to conflict C2; field-level log minimization is the resolution.  
  <sub>from 2025-01-17 · suite: `taxonomy/regulatory-taxonomy--conflicts.md`, 2026-07-05</sub>
- **A8** `clock_model:` **fixed-clock** - Major ICT-related incidents are reported to the competent authority as an initial notification, intermediate report and final report (DORA Art. 19(4)); the time limits are set by the RTS adopted under Art. 20: Delegated Regulation (EU) 2025/301, Art. 5. (DORA Arts. 19(4), 20; Del. Reg. 2025/301 Art. 5) `[VERIFY - The RTS was read in a reproduction of the OJ text, not on EUR-Lex.]`  
  <sub>from 2025-01-17 · `PROCEDURAL` · [primary](https://www.springlex.eu/en/packages/dora/rts-ir-regulation/article-5/), 2026-11-14</sub>
- **A8** `authority_deadline_hours:` **4** - Initial notification as early as possible and within 4 hours of classifying the incident as major, but no later than 24 hours after awareness (a late classification starts a fresh 4 hours); intermediate report within 72 hours of the initial notification; final report within one month of the latest intermediate report. Weekend and holiday deadlines move to noon of the next working day, except for initial and intermediate reports by credit institutions, CCPs, trading venues and NIS2 essential or important entities. Plan the pipeline against this, not GDPR's 72 hours. (Del. Reg. (EU) 2025/301 Art. 5(1)-(5)) `[VERIFY - The RTS was read in a reproduction of the OJ text, not on EUR-Lex.]`  
  <sub>from 2025-01-17 · [primary](https://www.springlex.eu/en/packages/dora/rts-ir-regulation/article-5/), 2026-11-14</sub>
- **A8** `threshold:` **Major incident by classification on six criteria: clients and counterparts affected and reputational impact; duration and downtime; geographical spread (more than two Member States); data losses; criticality of services; economic impact. Numeric thresholds are in Delegated Regulation (EU) 2024/1772** - The materiality thresholds sit in the RTS (Delegated Regulation (EU) 2024/1772), which was not read; the earlier figures in this cell (10% or 50,000 clients, 0.1% of AUM) are removed until it is. (Art. 18(1), (3)) `[VERIFY - Read in a law firm's reproduction of the Regulation that also highlights Digital Omnibus proposals; the extracted text did not preserve which passages are proposals, so wording that could be proposed (for example a single entry point in Art. 19(1)) is left out.]`  
  <sub>from 2025-01-17 · [primary](https://www.osborneclarke.com/system/files/documents/25/11/26/DORA-EU-2022_2054_EN_Omnibus.pdf), 2026-11-14</sub>
- **A8** `threshold_kind:` **risk-or-scale** - A harm or risk test with a headcount limb among the alternatives, so the clock reaches serious breaches whatever their size. (Art. 18(1), (3)) `[VERIFY - Read in a law firm's reproduction of the Regulation that also highlights Digital Omnibus proposals; the extracted text did not preserve which passages are proposals, so wording that could be proposed (for example a single entry point in Art. 19(1)) is left out.]`  
  <sub>from 2025-01-17 · [primary](https://www.osborneclarke.com/system/files/documents/25/11/26/DORA-EU-2022_2054_EN_Omnibus.pdf), 2026-11-14</sub>
- **A10** Contracts with ICT providers must state the locations (regions or countries) where functions and services are provided and data is processed and stored, and require advance notice of changes. (Art. 30(2)(b)) `[VERIFY - Read in a law firm's reproduction of the Regulation that also highlights Digital Omnibus proposals; the extracted text did not preserve which passages are proposals, so wording that could be proposed (for example a single entry point in Art. 19(1)) is left out.]`  
  <sub>from 2025-01-17 · `PROCEDURAL` · [primary](https://www.osborneclarke.com/system/files/documents/25/11/26/DORA-EU-2022_2054_EN_Omnibus.pdf), 2026-11-14</sub>
- **A11** `standard:` **prescriptive** - Prescriptive in kind: protection, prevention, detection, response and third-party controls are mandated. Encryption is required according to data classification and the ICT risk assessment, not unconditionally (Art. 9(4)(d)); the earlier text overstated it. (Arts. 9-10) `[VERIFY - Read in a law firm's reproduction of the Regulation that also highlights Digital Omnibus proposals; the extracted text did not preserve which passages are proposals, so wording that could be proposed (for example a single entry point in Art. 19(1)) is left out.]`  
  <sub>from 2025-01-17 · P7 · `ARCH-SATISFIES` · [primary](https://www.osborneclarke.com/system/files/documents/25/11/26/DORA-EU-2022_2054_EN_Omnibus.pdf), 2026-11-14</sub>

## S4 - Interactions

- **layers** `eu-gdpr-uk` - Layered with GDPR: the personal-data-breach clock runs separately.
- **layers** `eu-nis2` - Understood to be *lex specialis* to NIS2 for financial entities - the standard rule, not stated in suite sources.

## S5 - Defined lists

- `identifiers:` **credit-institutions, payment-institutions, investment-firms, insurers, credit-rating-agencies, crowdfunding-providers, crypto-asset-service-providers, critical-ict-third-party-providers** - Art. 2(1) lists twenty-one classes, among them credit, payment and e-money institutions, account-information providers, investment firms, crypto-asset service providers, CSDs, CCPs, trading venues and trade repositories, fund managers, insurers and intermediaries, occupational pension funds, credit rating agencies, benchmark administrators, crowdfunding providers, securitisation repositories and ICT third-party service providers. (Art. 2(1)) `[VERIFY - Read in a law firm's reproduction of the Regulation that also highlights Digital Omnibus proposals; the extracted text did not preserve which passages are proposals, so wording that could be proposed (for example a single entry point in Art. 19(1)) is left out.]`  
  <sub>from 2025-01-17 · [primary](https://www.osborneclarke.com/system/files/documents/25/11/26/DORA-EU-2022_2054_EN_Omnibus.pdf), 2026-11-14</sub>
