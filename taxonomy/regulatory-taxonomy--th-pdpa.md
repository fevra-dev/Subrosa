# Record: Thailand - PDPA

> **GENERATED** from `taxonomy/data/th-pdpa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `th-pdpa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `th-pdpa` | Personal Data Protection Act B.E. 2562 (2019); full force June 1 2022 | in force 2022-06-01 | 2026-11-14 ([source](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| PDPC enforcement and sub-regulations | First reported fines in August 2025: eight fines across five cases, about THB 21.5M in total | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-04. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - Covers controllers and processors in Thailand wherever processing occurs, and those abroad that offer goods or services to people in Thailand (payment or not) or monitor their behaviour in Thailand; such overseas controllers appoint a representative in Thailand. (ss. 5, 37(5)) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- `scope:` **Processing of personal data of individuals in Thailand** (s. 5) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- Territorial and extraterritorial scope at s. 5; overseas controllers caught by s. 5(2) appoint a Thai representative (s. 37(5)), subject to s. 38 exemptions. (ss. 5, 37(5), 38) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - Controllers and processors compensate damage from non-compliance, intentional or negligent, with limited defences; courts may add punitive damages up to twice actual compensation; claims within three years of knowledge or ten years of the act. (ss. 77-78) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- `authority:` **Personal Data Protection Committee (PDPC)** (ss. 8, 16) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- `penalty_ceiling:` **Administrative fines up to THB 5M (sensitive-data violations), 3M (principles, bases, transfers, security, breach) or 1M (notice, records, DPO); criminal up to 1 year and THB 1M; punitive damages up to twice actual** - Tiered administrative fines (ss. 82-90); criminal penalties for unlawful sensitive-data processing causing harm (s. 79) and disclosure by officials (s. 80), with directors liable where they instructed or failed to prevent (s. 81). (ss. 79-90) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- Committee (s. 8) and expert committees enforce; tiered administrative fines (ss. 82-90), criminal penalties (ss. 79-81) and civil damages with punitive multiple (ss. 77-78). See the typed A1 cells. (ss. 8, 71-90) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- Administrative fines run up to THB 5M, and the Committee has begun using them: eight fines in five cases in August 2025 (about THB 21.5M). This confirms the administrative tier the prose record flagged as unverified.  
  <sub>from 2022-06-01 · [secondary](https://www.complyjet.com/blog/data-privacy-laws-by-country), 2026-11-12</sub>
- `admin_penalties:` **yes** - Expert committees impose administrative fines in three tiers up to THB 1M, 3M and 5M, for controllers, processors and representatives. (ss. 82-90) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases** - Consent or a listed basis: research or statistics with safeguards; danger to life, body or health; contract; public task; legitimate interests not overridden by the data subject's rights; legal compliance. (ss. 19, 24) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- `default_posture:` **opt-in** - Consent before or at collection, explicit, in writing or electronically where feasible, separate from other matters, not tied to unnecessary data; withdrawal as easy as giving it. (s. 19) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- `sensitive_consent:` **opt-in-explicit** (s. 26) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- Six non-consent bases including legitimate interests (s. 24); consent standard at s. 19; explicit consent for sensitive data unless an s. 26 exception applies. (ss. 19, 24, 26) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · `PROCEDURAL` · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Collection limited to what is necessary for the controller's lawful purpose. (s. 22) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- Necessity limit on collection (s. 22), backed by a 3M administrative fine (s. 83). (ss. 22, 83) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · P1 · `ARCH-DISSOLVES` · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Use only for notified purposes; a new purpose needs prior notice and consent unless the Act or another law permits** (s. 21) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- Purpose binding at s. 21, with notice at collection including retention period (s. 23). (ss. 21, 23) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · P2 · `PROCEDURAL` · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** (s. 26) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- `categories:` **health, racial-ethnic-origin, religious-beliefs, political-opinions, criminal-data, biometric, genetic, sexual-orientation, disability, trade-union-membership** - Racial or ethnic origin, political opinions, religious or philosophical beliefs (no slug for philosophical), sexual behaviour, criminal records, health, disability, trade union information, genetic and biometric data, and data the Committee designates. Adds trade union membership to the earlier list. (s. 26) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- Prohibited without explicit consent unless an s. 26 exception applies (vital interests, not-for-profit members, manifestly public, legal claims, specified legal obligations with safeguards). (s. 26) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · `ARCH-DISSOLVES` · `PROCEDURAL` · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, portability, objection** (ss. 30-34) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- `response_days:` **30** - Access requests fulfilled without delay and within 30 days of receipt (s. 30). The 2026 PDPC notification on access allows a 30-day extension for large or complex requests (not read). (s. 30; PDPC notification gazetted 2026-07-16) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- Access and copy, including the source of data obtained without consent (s. 30); portability where technically feasible (s. 31); objection with a compelling-grounds test (s. 32); erasure, destruction or anonymisation on listed grounds (s. 33); restriction (s. 34). (ss. 30-34) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · `PROCEDURAL` · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Controllers must run a system that erases data when the retention period ends, the data is no longer relevant, consent is withdrawn or the data subject asks (s. 37(3)); erasure is also a right (s. 33). Corrects 'on-request'. (ss. 33, 37(3)) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- Self-executing erasure system (s. 37(3)); retention period disclosed at collection (s. 23). (ss. 23, 37(3)) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · P4 · `ARCH-SATISFIES` · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - Notify the Office within 72 hours of becoming aware, where feasible, unless the breach is unlikely to risk rights and freedoms; notify data subjects without delay where the risk is high. (s. 37(4)) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- `authority_deadline_hours:` **72** (s. 37(4)) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- 72-hour report to the Office unless risk is unlikely; individuals without delay where high risk (s. 37(4)); processors notify controllers (s. 40). (ss. 37(4), 40) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · `PROCEDURAL` · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>

## A9 - Children

- `age_source:` **statutory** - A minor is under 20 (unless married). Under 10: parental consent always. From 10 to under 20: parental consent unless the minor is competent to do the act alone. (PDPA s. 20)  
  <sub>from 2022-06-01 · [primary](https://pdpathailand.com/pdpa/content_eng/article20_eng.php), 2026-11-13</sub>
- `child_age:` **20** - Section 20 turns on minority, not a stated number: a minor who is not sui juris needs the consent of the holder of parental responsibility as well, unless the act is one a minor may do alone under ss. 22-24 of the Civil and Commercial Code; below 10, consent comes from that person only. Minority ends on completing 20 years (Civil and Commercial Code s. 19) or earlier by marriage (s. 20). Both texts were read in English translations; Thailand publishes no official English version. A 2026 law-journal article confirms the threshold is still 20. (PDPA s. 20; Civil and Commercial Code ss. 19-20)  
  <sub>from 2022-06-01 · [primary](https://pdpathailand.com/pdpa/content_eng/article20_eng.php), 2026-11-14</sub>
- Consent for a minor not sui juris comes from the holder of parental responsibility for acts the minor cannot do alone, and always for children under 10 (s. 20); majority is 20 under the Civil and Commercial Code. (s. 20) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · `PROCEDURAL` · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Adequate destination per Committee standards, or an exception (legal compliance, informed explicit consent, contract, vital interests, public interest) (s. 28); certified intra-group policies (s. 29(1)) or suitable safeguards with enforceable rights and remedies (s. 29(3)). (ss. 28-29) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- See the typed A10 cell; Committee notifications set the adequacy and safeguard standards. (ss. 28-29) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · `PROCEDURAL` · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>

## A11 - Security safeguards

- `standard:` **principles** (s. 37(1)) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- Appropriate security measures reviewed as needed, meeting Committee minimum standards (s. 37(1)); processors bound likewise under written agreement (s. 40). (ss. 37(1), 40) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · P7 · `ARCH-SATISFIES` · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** - The Act mandates no impact assessment; it requires records of processing (s. 39) and a DPO for public authorities, large-scale monitoring and core sensitive-data processing (s. 41). (ss. 39, 41) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
- No statutory DPIA; records (s. 39) and DPO (ss. 41-42). (ss. 39, 41-42) `[VERIFY - Read in the widely circulated unofficial English translation (gazette text of 27 May 2019); the Thai text is authoritative and was not compared.]`  
  <sub>from 2022-06-01 · [primary](https://pdpa.msu.ac.th/wp-content/uploads/2022/05/EN-PDPA-2019.pdf), 2026-11-14</sub>
