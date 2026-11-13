# Record: South Korea - PIPA

> **GENERATED** from `taxonomy/data/kr-pipa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `kr-pipa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `kr-pipa` | Personal Information Protection Act (개인정보 보호법), Act No. 11990 (2011); substantially amended 2023 (Act No. 19234) | in force 2011-09-30 | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| PIPA amendment mostly effective 2026-09-11 | NOT FOLDED: reported to raise the surcharge cap to 10% of total revenue for serious or repeated breaches; the amendment text was not read | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `scope:` **Personal information controllers; reaches processing of personal information of Korean nationals regardless of where the processor is**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Extraterritorial: applies to processing of PI of Korean nationals regardless of processor location (sourced).  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - Damages claim with the burden on the controller to prove no intent or negligence; a court may award up to five times the damage for loss, theft or leakage; statutory damages up to KRW 3 million without proof of actual loss. (PIPA Arts. 39, 39-2)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=75275), 2026-11-14</sub>
- `authority:` **Personal Information Protection Commission (PIPC)**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `penalty_ceiling:` **Surcharge up to 3% of total revenue; up to 10% for serious or repeated violations from 2026-09-11; criminal up to 5 years or KRW 50M** - The 10% tier covers intentional or grossly negligent repeat violations within three years and incidents affecting 10 million or more people. (Art. 64-2; Art. 71)  
  <sub>from 2011-09-30 · [secondary](https://www.shinkim.com/eng/media/newsletter/pdf/3281), 2026-11-12</sub>
- PIPC. Penalties: up to KRW 300M per violation; **up to 3% of annual revenue for data breach**; criminal up to 5 years / KRW 50M (personal liability). Private right of action: *not located*.  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- A 2026 amendment, mostly effective 2026-09-11, is reported to allow surcharges of up to 10% of total revenue in serious or repeated cases. The 3% figure in this record predates it.  
  <sub>from 2011-09-30 · [secondary](https://www.complyjet.com/blog/data-privacy-laws-by-country), 2026-11-12</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `default_posture:` **opt-in**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_consent:` **opt-in-explicit**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `basis_model:` consent-centric hybrid — historically consent-dominated; **2023 amendment added a legitimate-interests basis** (sourced). Sensitive escalation: **Art. 23 — explicit separate consent + storage with technical/administrative safeguards distinct from other PI** (separate consent AND separate storage — the only modeled regime making P6 separation statutory for sensitive data). Tag: `PROCEDURAL` (consent) + the storage-segregation limb is `ARCH-SATISFIES`.  
  <sub>from 2011-09-30 · P6 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **minimum-necessary**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `test_type:` minimum-necessary. **Art. 3(1)/(3)** principles + **Art. 16** — collect the minimum PI necessary for the stated purpose. **Art. 3(7): process anonymously to the extent possible** — a statutory preference for the architecture. P-mapping: **P1** (+ P5 via 3(7)). Tag: `ARCH-DISSOLVES`; Art. 3(7) is statutory endorsement of the dissolution itself.  
  <sub>from 2011-09-30 · P1/P5 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Clear purpose specification; collection bound to it** (Art. 3(1))  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Art. 3(1) clear purpose specification; collection bound to it. P2. Tag: `PROCEDURAL` + `ARCH-SATISFIES`.  
  <sub>from 2011-09-30 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `categories:` **creed, religious-beliefs, trade-union-membership, political-opinions, health, genetic, criminal-data, biometric**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_model:` prohibitive-list (separate-consent + segregation form). **Art. 23:** ideology; religion; labor-union/political-party membership; political views; health/medical; sexual life; genetic information; criminal records; **biometrics for unique identification**; racial/ethnic origin. Tag: `ARCH-DISSOLVES` where provable-not-disclosable; segregation limb `ARCH-SATISFIES`.  
  <sub>from 2011-09-30 · `ARCH-DISSOLVES` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Sensitive information, including ideology, belief, and trade union or political party membership, may not be processed without separate consent or a statutory basis; unique identifiers are restricted in the same way. (PIPA Arts. 23(1), 24(1)) `[VERIFY - Read in the KLRI translation current to Act No. 20897 (2025-04-01); whether the 2026-03-10 amendment touched this article was not checked.]`  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, portability, adm** - Access (Art. 35); transmission of one's data to oneself or to a designated institution or controller (Art. 35-2); correction or erasure (Art. 36); suspension of processing and withdrawal of consent (Art. 37); refusal of, and explanation for, fully automated decisions (Art. 37-2). A legal representative acts for a child under 14 (Art. 38). Read in the KLRI translation of the version that includes the 2026-03-10 amendment; these articles carry no 2026 changes. (PIPA Arts. 4, 35-38)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=75275), 2026-11-14</sub>
- `response_days:` **10** - Access, suspension of processing and automated-decision requests: within 10 days. The Act itself only says 'within the period prescribed by Presidential Decree' (Art. 35) and 'without delay' (Art. 36); the number sits in the Enforcement Decree. (PIPA Art. 35(3); Enforcement Decree Arts. 41, 43, 44) `[VERIFY - The 10-day figure comes from a single low-authority source; the Enforcement Decree's article text could not be fetched, only its table of contents.]`  
  <sub>from 2011-09-30 · [secondary](https://ecosire.com/blog/south-korea-pipa-compliance), 2026-11-12</sub>
- **Arts. 35–40:** access, correction, deletion, suspension of processing; **portability added 2023 (Art. 35-2, machine-readable, transfer to other controllers)**. Response clock: *not located*. Pseudonymization safe harbor expanded (Art. 28-2, 2023). Tag: `PROCEDURAL`.  
  <sub>from 2011-09-30 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **Art. 21:** destroy PI without delay when retention period expires or purpose achieved; **destruction method must be irreversible** (sourced) — the strongest statutory fit for crypto-erasure among modeled regimes, and a new party to conflict C1. P4. Tag: `ARCH-SATISFIES`.  
  <sub>from 2011-09-30 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - Since the 2023 amendment: notify data subjects within 72 hours, and report to the PIPC or KISA within 72 hours where 1,000 or more data subjects or sensitive information are involved. (Art. 34; Enforcement Decree Arts. 39-40)  
  <sub>from 2011-09-30 · [secondary](https://law.asia/doing-business-in-korea-data-privacy-compliance), 2026-11-12</sub>
- `authority_deadline_hours:` **72** - Report to the PIPC or KISA within 72 hours of becoming aware. (Art. 34; Enforcement Decree Art. 40)  
  <sub>from 2011-09-30 · [secondary](https://law.asia/doing-business-in-korea-data-privacy-compliance), 2026-11-12</sub>
- `clock_model:` promptness-standard with guidance clock — **Art. 34:** notify individuals "without delay" (PIPC guidance: within **5 days**); notify PIPC for breaches over **1,000 individuals**. Tag: duty `PROCEDURAL`; the 1,000-threshold is holdings-dependent.  
  <sub>from 2011-09-30 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- The Act requires notice to data subjects and a report to the Commission 'without delay'; the 72-hour figures are in the Enforcement Decree, which was not read. (PIPA Art. 34(1), (3)) `[VERIFY - Read in the KLRI translation current to Act No. 20897 (2025-04-01); whether the 2026-03-10 amendment touched this article was not checked.]`  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>

## A9 - Children

- `age_source:` **statutory**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `child_age:` **14** - Where consent is needed to process the data of a child under 14, it must come from the legal representative, and the controller must confirm it. (PIPA Art. 22-2(1)) `[VERIFY - Read in the KLRI translation current to Act No. 20897 (2025-04-01); whether the 2026-03-10 amendment touched this article was not checked.]`  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- **Art. 22-2 (web-verified 2026-07-17):** under-14 processing requires **legal-representative consent plus confirmation the representative actually consented** (verification element, e.g. SMS); notices to under-14s must use clear, plain language.  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `transfer_model:` adequacy+mechanisms (2023 update, sourced): adequacy decisions and **Standard Protection Clauses (SPCs — Korea's SCC equivalent)**. Tag: `PROCEDURAL` + `ARCH-DISSOLVES` for non-personal-before-export (Art. 28-2 pseudonymization ladder).  
  <sub>from 2011-09-30 · `PROCEDURAL` · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Cross-border transfers are barred unless an exception applies: separate consent, treaty, contract necessity with disclosure, certification, or recognition of an equivalent level of protection. (PIPA Art. 28-8(1)) `[VERIFY - Read in the KLRI translation current to Act No. 20897 (2025-04-01); whether the 2026-03-10 amendment touched this article was not checked.]`  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>

## A11 - Security safeguards

- `standard:` **principles**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Art. 3(6) technical/managerial/physical safeguards; Art. 23 adds the distinct-storage requirement for sensitive PI. **P7 + P6**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2011-09-30 · P6/P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none**  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **Art. 33 (web-verified 2026-07-17): PIAs mandatory for public institutions** (personal-information-file triggers; submitted to the PIPC); **voluntary for the private sector**.  
  <sub>from 2011-09-30 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- The Act requires privacy impact assessments of public institutions for risky personal information files, with results sent to the Commission; other controllers need only endeavour to conduct one. The value 'none' describes the private sector. (PIPA Art. 33(1), (11)) `[VERIFY - Read in the KLRI translation current to Act No. 20897 (2025-04-01); whether the 2026-03-10 amendment touched this article was not checked.]`  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
