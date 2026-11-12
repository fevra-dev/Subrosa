# Sectoral Record: EU - AI Act

> **GENERATED** from `taxonomy/data/eu-ai-act.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `eu-ai-act` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `ai-act` | Regulation (EU) 2024/1689 (AI Act) - phased: prohibitions 2025-02-02; GPAI 2025-08-02; Art. 50 transparency 2026-08-02 | in force 2025-02-02 | 2026-11-12 ([source](https://www.dawiso.com/glossary/ai-omnibus)) |
| `omnibus-ai` | Regulation (EU) 2026/1744 (Digital Omnibus on AI) - trilogue agreement 2026-05-07; Parliament 2026-06-16; adopted 2026-07-08 | enacted 2026-07-08 · in force 2026-07-27 | 2026-11-12 ([source](https://acompli.ie/news/digital-omnibus-gdpr-cookies-status-september-2026/)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Substantive amendments made by Regulation (EU) 2026/1744, read from the OJ text | Deferrals and the two new Art. 5 prohibitions are folded. Still unfolded: the redrawn line with sectoral product law (safety-component definition), SME simplifications and the AI-literacy change | 2026-11-12 ([source](https://www.dawiso.com/glossary/ai-omnibus)) |

Runs alongside GDPR, not instead of it. Art. 5 prohibitions are negative-form architecture mandates: compliance means not building the capability. Art. 10(3) is the first statutory minimization duty aimed at training corpora.

**Migration note (2026-11-12):** the Digital Omnibus on AI is now law - Regulation (EU) 2026/1744, adopted 2026-07-08, in force 2026-07-27 (the prose record had it as "OJ publication expected"). It defers the high-risk obligations; the deferred dates are carried as dated cells. It also **adds two prohibitions** from 2026-12-02 (non-consensual intimate material; child sexual abuse material) - 'the AI Act was delayed' is a misleading summary. Not yet folded: the redrawn boundary with sectoral product law, SME simplifications, and the AI-literacy change.

## S0 - Scope trigger

**Data:** ai-system, biometric · **Where:** eu

**AI systems placed on the EU market or whose output is used in the EU** (extraterritorial, GDPR-style scope). Tiers: prohibited practices (Art. 5); high-risk (Annex III: biometrics, critical infrastructure, education, employment, essential services, law enforcement, migration, justice); general-purpose AI models (Art. 53; systemic-risk tier Art. 55).

## S1 - Enforcement

- `authority:` **National market-surveillance authorities; European AI Office for general-purpose models**  
  <sub>from 2025-02-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `penalty_ceiling:` **EUR 35M or 7% (prohibited practices); EUR 15M or 3%; EUR 7.5M or 1%**  
  <sub>from 2025-02-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `admin_penalties:` **yes**  
  <sub>from 2025-02-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## S2 - Obligation spine

- **Art. 5 prohibitions** (privacy-relevant): real-time remote biometric identification in public by law enforcement (narrow exceptions); emotion recognition in workplace and education; biometric categorization inferring sensitive attributes - including building the databases. (Art. 5)  
  <sub>from 2025-02-02 · `ARCH-MANDATES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **Art. 10 data governance:** provenance, bias and gap examination of training data (10(2)); training-data minimization (10(3)); a narrow GDPR Art. 9 carve-out for bias auditing (10(5)). Synthetic or differentially private training data is the strongest satisfaction. (Art. 10)  
  <sub>from 2025-02-02 · P1 · `ARCH-DISSOLVES` when training data is synthetic or differentially private · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **Art. 53 general-purpose models:** technical documentation, downstream information, a training-data summary (53(1)(d)), copyright and TDM opt-out compliance. Art. 55 adds adversarial testing and incident reporting for systemic-risk models. **Art. 12** automatic operation logs are a conflict C2 counterparty. (Arts. 12, 53, 55)  
  <sub>from 2025-02-02 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- High-risk obligations for **Annex III** systems apply from this date (deferred by the Omnibus).  
  <sub>from 2027-12-02 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- High-risk obligations for **Annex I embedded-product** systems apply from this date (deferred by the Omnibus).  
  <sub>from 2028-08-02 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- AI-generated-content marking applies from this date; the other Art. 50 transparency duties applied from 2026-08-02.  
  <sub>from 2026-12-02 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- **Two new Art. 5 prohibitions:** placing on the market, putting into service or using AI systems that generate or manipulate non-consensual intimate material of an identifiable person (Art. 5(1)(ba)), or child sexual abuse material (Art. 5(1)(bb)). The provider answers for reasonably foreseeable misuse. They carry the top penalty tier. (Art. 5(1)(ba), (bb))  
  <sub>from 2026-12-02 · `ARCH-MANDATES` · [secondary](https://www.euaiact.com/digital-omnibus-ai), 2026-11-12</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A3** Minimization extends to training corpora - P1 applied to datasets, not just fields. (Art. 10(3))  
  <sub>from 2025-02-02 · P1 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **A5** `categories:` **biometric** - Inferring sensitive attributes from biometrics is prohibited conduct, not consent-gated: the law bans the build. (Art. 5(1))  
  <sub>from 2025-02-02 · `ARCH-MANDATES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **A6** Transparency to deployers (Art. 13); the training-data summary is a disclosure duty about datasets. (Arts. 13, 53(1)(d))  
  <sub>from 2025-02-02 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **A12** `dpia_model:` **mandatory-triggered** - Continuous, lifecycle-long risk management for high-risk systems - functionally a rolling DPIA; layers onto GDPR Art. 35 where personal data is processed. Bites with the high-risk obligations (see the dated cells). (Art. 9)  
  <sub>from 2025-02-02 · `PROCEDURAL` · suite: `skills/privacy-impact-assessment/references/dpia-triggers.md`, 2026-07-17</sub>

## S4 - Interactions

- **layers** `eu-gdpr-uk` - Runs alongside GDPR; Art. 10(5) is the one explicit GDPR carve-out. Derived-data rules are the operational bridge.

## S5 - Defined lists

- `identifiers:` **biometrics, critical-infrastructure, education, employment, essential-services, law-enforcement, migration, justice** - Annex III high-risk categories.  
  <sub>from 2025-02-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
