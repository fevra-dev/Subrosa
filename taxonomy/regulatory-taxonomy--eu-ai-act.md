# Sectoral Record: EU - AI Act

> **GENERATED** from `taxonomy/data/eu-ai-act.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `eu-ai-act` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `ai-act` | Regulation (EU) 2024/1689 (AI Act) - phased: prohibitions 2025-02-02; GPAI 2025-08-02; Art. 50 transparency 2026-08-02 | in force 2025-02-02 | 2026-11-14 ([source](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf)) |
| `omnibus-ai` | Regulation (EU) 2026/1744 (Digital Omnibus on AI) - trilogue agreement 2026-05-07; Parliament 2026-06-16; adopted 2026-07-08 | enacted 2026-07-08 · in force 2026-07-27 | 2026-11-14 ([source](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf)) |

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

- `authority:` **National market-surveillance authorities; European AI Office for general-purpose models** - Each Member State designates at least one notifying and one market surveillance authority, one of which is the single point of contact; the Commission (AI Office) supervises general-purpose AI models and can fine their providers. (Arts. 70, 101)  
  <sub>from 2025-02-02 · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- `penalty_ceiling:` **EUR 35M or 7% (prohibited practices); EUR 15M or 3% (operator and transparency duties); EUR 7.5M or 1% (incorrect information); GPAI providers EUR 15M or 3% (Commission). The higher amount applies, except for SMEs and small mid-caps, where the lower does** (Arts. 99(3)-(6a), 101)  
  <sub>from 2025-02-02 · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- `admin_penalties:` **yes** - Member States lay down penalties within the Art. 99 maxima; the Commission fines general-purpose AI model providers directly. (Arts. 99, 101)  
  <sub>from 2025-02-02 · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>

## S2 - Obligation spine

- **Art. 5 prohibitions:** manipulative or deceptive techniques causing significant harm; exploiting age, disability or social or economic vulnerability; social scoring with unjustified detrimental treatment; predicting offending solely from profiling or personality; untargeted scraping of facial images to build recognition databases; emotion inference in workplaces and education (except medical or safety); biometric categorisation inferring race, political opinions, religion, sexual orientation and similar; real-time remote biometric identification in public by law enforcement, save narrow objectives. Two more from 2026-12-02 (see the dated cell). (Art. 5(1)(a)-(h))  
  <sub>from 2025-02-02 · `ARCH-MANDATES` · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- **Art. 10 data governance:** documented practices for training, validation and testing data, including examination and mitigation of bias (10(2)(f)-(g)); datasets relevant, sufficiently representative, as free of errors as possible and complete for the purpose (10(3)). The special-category carve-out for bias detection moved from Art. 10(5) to **Art. 4a**: only where strictly necessary, with no effective alternative (synthetic or anonymised data), re-use limits and pseudonymisation, strict access control, no onward transfer, deletion after correction, and a record of why. Synthetic or differentially private training data is the reading of 'no effective alternative'. (Arts. 4a, 10(2)-(3) (as amended by Reg. 2026/1744))  
  <sub>from 2025-02-02 · P1 · `ARCH-DISSOLVES` when training data is synthetic or differentially private · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- **Art. 53 general-purpose models:** technical documentation for the AI Office and authorities, information for downstream providers, a copyright-compliance policy respecting rights reservations, and a public training-content summary on the AI Office template. Art. 55 adds, for systemic-risk models, standardised evaluation including adversarial testing, Union-level risk mitigation, serious-incident reporting and cybersecurity. High-risk systems must log events automatically over their lifetime (Art. 12); deployers keep logs at least six months (Art. 26(6)). (Arts. 12, 26(6), 53(1), 55)  
  <sub>from 2025-02-02 · `PROCEDURAL` · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- High-risk obligations (Chapter III, Sections 1-3) for **Annex III** systems apply from this date. (Art. 113(c)(i) (as amended by Reg. 2026/1744))  
  <sub>from 2027-12-02 · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- High-risk obligations (Chapter III, Sections 1-3) for **Annex I embedded-product** systems (Art. 6(1)) apply from this date. (Art. 113(c)(ii) (as amended by Reg. 2026/1744))  
  <sub>from 2028-08-02 · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- Generative systems placed on the market before 2026-08-02 must carry machine-readable marking (Art. 50(2)) by this date. Systems placed on the market from 2026-08-02 have had to mark outputs since then, with the other Art. 50 duties. Corrects the earlier text, which deferred marking for all systems. (Arts. 50(2), 111(4), 113)  
  <sub>from 2026-12-02 · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- **Two new Art. 5 prohibitions:** placing on the market, putting into service or using AI systems that generate or manipulate non-consensual intimate material of an identifiable person (Art. 5(1)(ba)), or child sexual abuse material (Art. 5(1)(bb)). The provider answers for reasonably foreseeable misuse. They carry the top penalty tier. (Art. 5(1)(ba), (bb); Art. 113(a))  
  <sub>from 2026-12-02 · `ARCH-MANDATES` · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A0** Applies to providers placing AI systems or general-purpose models on the EU market wherever established, to deployers in the Union, and to third-country providers and deployers whose system output is used in the Union. Read in the EUR-Lex consolidation of 2026-07-27, which includes Regulation (EU) 2026/1744. (Art. 2(1))  
  <sub>from 2025-02-02 · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- **A3** Minimisation extends to training corpora - P1 applied to datasets, not just fields: data must be relevant and representative for the purpose, and special-category data enters only through Art. 4a's strict-necessity gate. (Arts. 4a, 10(3))  
  <sub>from 2025-02-02 · P1 · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- **A5** `categories:` **biometric** - Biometric categorisation that infers race, political opinions, trade union membership, religious or philosophical beliefs, sex life or sexual orientation is prohibited conduct, not consent-gated: the law bans the build. (Art. 5(1)(g))  
  <sub>from 2025-02-02 · `ARCH-MANDATES` · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- **A6** People must be told when they interact with an AI system unless obvious, and when exposed to emotion recognition or biometric categorisation; deepfakes and AI-generated public-interest text must be disclosed (Art. 50); instructions for use go to deployers (Art. 13); the training-content summary is a public disclosure about datasets (Art. 53(1)(d)). (Arts. 13, 50, 53(1)(d))  
  <sub>from 2025-02-02 · `PROCEDURAL` · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- **A8** Providers report serious incidents involving high-risk systems once a causal link is established or reasonably likely, and within 15 days of awareness; within 2 days for widespread infringements or serious disruption of critical infrastructure; within 10 days for a death. Initial incomplete reports are allowed. (Art. 73(2)-(5))  
  <sub>from 2025-02-02 · `PROCEDURAL` · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
- **A12** `dpia_model:` **mandatory-triggered** - Providers run a continuous, documented, lifecycle-long risk management system for high-risk systems (Art. 9) - functionally a rolling DPIA. Public bodies, private entities providing public services, and deployers of credit-scoring and insurance-pricing systems (Annex III 5(b)-(c)) must also carry out a fundamental rights impact assessment before first use and notify the market surveillance authority (Art. 27). Layers onto GDPR Art. 35; bites with the high-risk dates. (Arts. 9, 27)  
  <sub>from 2025-02-02 · `PROCEDURAL` · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>

## S4 - Interactions

- **layers** `eu-gdpr-uk` - Runs alongside GDPR; Art. 10(5) is the one explicit GDPR carve-out. Derived-data rules are the operational bridge.

## S5 - Defined lists

- `identifiers:` **biometrics, critical-infrastructure, education, employment, essential-services, law-enforcement, migration, justice** - Annex III areas: biometrics; critical infrastructure; education and vocational training; employment and workers' management; access to essential private and public services; law enforcement; migration, asylum and border control; administration of justice and democratic processes. (Annex III)  
  <sub>from 2025-02-02 · [primary](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf), 2026-11-14</sub>
