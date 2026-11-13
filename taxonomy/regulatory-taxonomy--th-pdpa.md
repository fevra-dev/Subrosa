# Record: Thailand - PDPA

> **GENERATED** from `taxonomy/data/th-pdpa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `th-pdpa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `th-pdpa` | Personal Data Protection Act B.E. 2562 (2019); full force June 1 2022 | in force 2022-06-01 | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| PDPC enforcement and sub-regulations | First reported fines in August 2025: eight fines across five cases, about THB 21.5M in total | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-04. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - Applies to controllers and processors outside Thailand that offer goods or services to, or monitor the behaviour of, data subjects in Thailand. (PDPA s. 5)  
  <sub>from 2022-06-01 · [secondary](https://practiceguides.chambers.com/practice-guides/data-protection-privacy-2026/thailand), 2026-11-12</sub>
- `scope:` **Processing of personal data of individuals in Thailand**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- Processing of personal data of individuals in Thailand. Extraterritorial reach `[UNVERIFIED — s. 5 extends to overseas controllers offering goods/services to or monitoring data subjects in Thailand; not in suite sources]`.  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - Injured data subjects can sue for actual damages; the court may add punitive damages up to twice the actual damages. Class actions are available.  
  <sub>from 2022-06-01 · [secondary](https://law.asia/thailand-data-protection-laws/), 2026-11-12</sub>
- `authority:` **Personal Data Protection Committee (PDPC)**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `penalty_ceiling:` **Administrative fines up to THB 5M; criminal up to THB 1M and 1 year imprisonment**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- Personal Data Protection Committee (**PDPC**). Penalties (sourced): up to THB 5M civil; up to THB 1M + 1 year imprisonment criminal. Administrative-fine tier `[UNVERIFIED — the Act also carries administrative penalties; suite lists only civil/criminal]`. Private right of action: *not located*.  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- Administrative fines run up to THB 5M, and the Committee has begun using them: eight fines in five cases in August 2025 (about THB 21.5M). This confirms the administrative tier the prose record flagged as unverified.  
  <sub>from 2022-06-01 · [secondary](https://www.complyjet.com/blog/data-privacy-laws-by-country), 2026-11-12</sub>
- `admin_penalties:` **yes**  
  <sub>from 2022-06-01 · [secondary](https://www.complyjet.com/blog/data-privacy-laws-by-country), 2026-11-12</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `default_posture:` **opt-in**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `sensitive_consent:` **opt-in-explicit**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `basis_model:` enumerated-bases — **six lawful bases including consent and legitimate interests** (sourced). Statutory anchor `[UNVERIFIED — s. 24; suite states the count, not the section]`. Sensitive escalation: explicit consent or specific exemption (sourced). Tag: `PROCEDURAL`.  
  <sub>from 2022-06-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A3 - Collection limitation

- `test_type:` **necessity**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `test_type:` necessity (GDPR-modeled, sourced). Minimization hook: **Sec. 22** per the suite quick-select row — collection limited to what is necessary for the informed purpose. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2022-06-01 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A4 - Purpose limitation

- `purpose_binding:` **GDPR-modelled purpose binding**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- GDPR-modeled purpose binding (sourced characterization). Statutory anchor `[UNVERIFIED — s. 21; not in suite sources]`. P2. Tag: `PROCEDURAL`.  
  <sub>from 2022-06-01 · P2 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `categories:` **health, racial-ethnic-origin, religious-beliefs, political-opinions, criminal-data, biometric, genetic, sexual-orientation, disability**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `sensitive_model:` prohibitive-list. Sourced list: health, racial origin, religion, political opinion, criminal records, biometrics, genetic data, sexual orientation, **disability** (a category most regimes omit). Trigger: explicit consent or specific exemption. Statutory anchor `[UNVERIFIED — s. 26; suite gives the list, not the section]`. Tag: `ARCH-DISSOLVES` where provable-not-disclosable; else `PROCEDURAL`.  
  <sub>from 2022-06-01 · `ARCH-DISSOLVES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, portability, objection**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `response_days:` **30** - A PDPC notification on the s. 30 right of access was gazetted 2026-07-16: fulfil a verified request within 30 days, extendable by 30 for large or complex requests with notice. (PDPA s. 30; PDPC notification gazetted 2026-07-16) `[VERIFY - The notification's effective date was not located; it covers access, not the other rights.]`  
  <sub>from 2022-06-01 · [secondary](https://www.tilleke.com/insights/law-over-borders-data-protection-thailand/2/), 2026-11-12</sub>
- Sourced vector: access · rectification · deletion · restriction · portability · objection — the full GDPR-shaped set (the only Tier-2 regime sourced with *restriction*). Section anchors and response clocks `[UNVERIFIED — ss. 30–36 range, 30-day clock commonly cited; none in suite sources]`. ADM: *not located*. Tag: `PROCEDURAL`.  
  <sub>from 2022-06-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A7 - Retention & erasure

- `deletion_duty:` **on-request** - Erasure is a data-subject right. `[VERIFY - Whether the controller also has a self-executing duty to erase at the end of the retention period was not checked.]`  
  <sub>from 2022-06-01 · [secondary](https://ksandk.com/privacy-review/map/thailand/), 2026-11-12</sub>
- Deletion right sourced (see A6). Storage-limitation provision: *not located* `[UNVERIFIED — retention notice duty under s. 23; confirm]`. P4. Tag: `ARCH-SATISFIES`.  
  <sub>from 2022-06-01 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `authority_deadline_hours:` **72**  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `clock_model:` fixed-clock. **72-hour notification to PDPC** (sourced). Individual-notification duty and high-risk threshold `[UNVERIFIED — s. 37(4): individuals notified without delay where high risk; not in suite sources]`. Tag: duty `PROCEDURAL`.  
  <sub>from 2022-06-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A9 - Children

- `age_source:` **statutory** - A minor is under 20 (unless married). Under 10: parental consent always. From 10 to under 20: parental consent unless the minor is competent to do the act alone. (PDPA s. 20)  
  <sub>from 2022-06-01 · [primary](https://pdpathailand.com/pdpa/content_eng/article20_eng.php), 2026-11-13</sub>
- `child_age:` **20** - Section 20 turns on minority, not a stated number: a minor who is not sui juris needs the consent of the holder of parental responsibility as well, unless the act is one a minor may do alone under ss. 22-24 of the Civil and Commercial Code; below 10, consent comes from that person only. Minority ends on completing 20 years (Civil and Commercial Code s. 19) or earlier by marriage (s. 20). Both texts were read in English translations; Thailand publishes no official English version. A 2026 law-journal article confirms the threshold is still 20. (PDPA s. 20; Civil and Commercial Code ss. 19-20)  
  <sub>from 2022-06-01 · [primary](https://pdpathailand.com/pdpa/content_eng/article20_eng.php), 2026-11-14</sub>
- *Not located in suite sources* `[UNVERIFIED — the Act ties child consent to the Civil and Commercial Code's capacity rules (guardian consent below specified ages, incl. under-10 rule); confirm before use — do not assume a single GDPR-style age]`. Tag: `PROCEDURAL`.  
  <sub>from 2022-06-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Transfers need an adequate destination or a mechanism; contractual clauses (including the ASEAN model clauses) are recognised.  
  <sub>from 2022-06-01 · [secondary](https://legal.pwc.de/content/im-fokus/thailand-global-data-protection-law-overview.pdf), 2026-11-12</sub>
- *Not located in suite sources* `[UNVERIFIED — ss. 28–29: adequate-protection destination or safeguards (BCR-like, consent, contract necessity); confirm]`. `transfer_model:` adequacy+mechanisms pending confirmation. Tag: `PROCEDURAL`.  
  <sub>from 2022-06-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A11 - Security safeguards

- `standard:` **principles** `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2022-06-01</sub>
- GDPR-modeled security duty `[UNVERIFIED — s. 37(1) appropriate security measures per PDPC minimum standards; not in suite sources]`. **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2022-06-01 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2022-06-01</sub>
- `dpia_model:` *not located* — no Thai DPIA regime in suite sources `[UNVERIFIED — the Act itself mandates no general DPIA; PDPC sub-regulations address risk assessment for some contexts; confirm]`.  
  <sub>from 2022-06-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
