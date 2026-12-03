# Record: UAE - PDPL (federal)

> **GENERATED** from `taxonomy/data/ae-pdpl.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `ae-pdpl` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-14 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `ae-pdpl` | Federal Decree-Law No. 45 of 2021 on the Protection of Personal Data; in force 2 Jan 2022; Executive Regulations not issued | in force 2022-01-02 | 2026-11-14 ([source](https://uaelegislation.gov.ae/en/legislations/1972/download)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| PDPL Executive Regulations and an operational federal regulator | STILL NOT ISSUED as of 30 October 2026 (practice guide reviewed that day; also Chambers 2026, Morgan Lewis June 2026, and the federal legislation portal, which lists no related legislation). The Federal Authority for Artificial Intelligence and Data, created 2026-06-14 and absorbing the Data Office, is expected to finalise them. Pages claiming issue in 2023, 2024 or 2026 cite contradictory Cabinet Decision numbers. | 2026-11-14 ([source](https://worldwincoder.com/it-compliance/uae-pdpl/)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-04. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - Applies to a controller or processor residing outside the State that processes personal data of data subjects inside the State. (Art. 2(1)(c))  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-12</sub>
- `scope:` **Processing of personal data of data subjects in the UAE, and by controllers or processors in the UAE; DIFC and ADGM free zones have their own laws** - Processing of personal data of data subjects in the State, by controllers or processors in the State, and by those outside it processing data of people in the State. Excluded: government data and entities, security and judicial authorities, personal use, health and banking/credit data covered by their own laws, and free-zone entities with their own data protection laws (DIFC, ADGM). (Art. 2)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- Processing of personal data of individuals in the UAE by entities operating in the UAE (sourced). Free-zone carve-outs: DIFC/ADGM (above).  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A1 - Enforcement

- `private_right_of_action:` **no** - The Decree-Law gives no right to sue for compensation. Data subjects complain to the Data Office (Art. 24); decisions and penalties can be grieved within 30 days (Art. 25). (Arts. 24-25) `[VERIFY - General UAE civil-liability law was not checked.]`  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- `authority:` **UAE Data Office** - The Office is the UAE Data Office established by Federal Decree-Law No. 44 of 2021. A federal authority for artificial intelligence and data, announced on 2026-06-14, is to take over its functions (reported in a secondary source). (PDPL Art. 1 'the Office')  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- `penalty_ceiling:` **Not set: a Council of Ministers decision defines violations and penalties** - The Decree-Law sets no amounts; violations and administrative penalties are to be defined by a Council of Ministers decision on the Office's proposal. (Art. 26) `[VERIFY - That the decision is still unpublished (October 2026) rests on secondary sources.]`  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- UAE Data Office. Penalties: **administrative fines AED 50,000 – 5M** (web check 2026-07-05); Data Office may also suspend/restrict processing; factors: severity, sensitive data, volume, intent, history. *(Correction note: the suite's "up to AED 20M for intentional/systematic" figure was not corroborated by the primary-source check — treat as withdrawn.)* Implementing rules: **Cabinet Decision No. 33 of 2024** (in force 2024).  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- **Correction (2026-11-12).** The prose record said administrative fines of AED 50,000-5M applied under 'Cabinet Decision No. 33 of 2024'. That is not supported: the PDPL's Executive Regulations - which would set penalties, procedures and thresholds - have not been issued, and several contradictory Cabinet Decision numbers circulate. Penalty amounts are **not yet set**. The regulator is in transition to the Federal Authority for Artificial Intelligence and Data (announced 2026-06-14).  
  <sub>from 2022-01-02 · [secondary](https://www.morganlewis.com/pubs/2026/06/uae-establishes-federal-authority-for-artificial-intelligence-and-data), 2026-11-12</sub>
- Controllers and processors have six months from issue of the Executive Regulations to comply, extendable by the Council of Ministers (Art. 29); the Regulations were due within six months of promulgation (Art. 28). Penalties come from a separate Council of Ministers decision (Art. 26). (Arts. 26, 28-29)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric** - Processing without the data subject's consent is prohibited, except in listed cases: public interest, data made public by the subject, legal claims and judicial or security procedures, medical and public-health purposes, archiving and research, protecting the subject, employment and social-security duties, contract, other legal obligations, and cases set by the Executive Regulations. There is no legitimate-interests basis. (Art. 4)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- `default_posture:` **opt-in** - Opt-in: consent must be specific, clear and unambiguous, provable, given in writing or electronically, and easy to withdraw. (Arts. 1, 6)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- `sensitive_consent:` **none** - No heightened consent rule for sensitive data: the general consent rule and its exceptions apply to all personal data. Explicit consent appears only as a transfer ground (Art. 23). (Arts. 4, 23)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- `basis_model:` enumerated-bases — six bases including consent and legitimate interests (sourced). Sensitive escalation: explicit consent (sourced). Tag: `PROCEDURAL`.  
  <sub>from 2022-01-02 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Personal data must be sufficient and limited to what is necessary for the purpose of processing. (Art. 5(3))  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- `test_type:` necessity. Minimization hook: **Art. 4** per the quick-select row `[UNVERIFIED — the brief entry gives no article detail; confirm Art. 4's text against primary]`. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2022-01-02 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Collected for a specific, clear purpose; no later processing incompatible with it (similar or close purposes allowed)** - Collect for a specific and clear purpose and do not process later in a way incompatible with it; processing for a similar or close purpose is permitted. (Art. 5(2))  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- Implicit in the six-bases + consent structure; dedicated anchor *not located* `[UNVERIFIED]`. P2. Tag: `PROCEDURAL`.  
  <sub>from 2022-01-02 · P2 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A5 - Sensitive categories

- `sensitive_model:` **governance-trigger-list** - The Decree-Law defines sensitive personal data but adds no processing prohibition beyond the general consent rule; sensitivity triggers DPO appointment (Art. 10) and impact assessment (Art. 21). (Arts. 1, 10, 21)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- `categories:` **racial-ethnic-origin, political-opinions, religious-beliefs, criminal-data, biometric, health, genetic** - Data revealing family, ethnic origin, political or philosophical opinions, religious beliefs, criminal record, biometric data, or health (physical, psychological, mental, genetic or sexual condition, including information on health services received). 'Family' has no vocabulary term. Financial data and children's data are not in the definition. (Art. 1)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- `sensitive_model:` prohibitive-list (consent-escalation form). Sourced list: health; financial; genetic; biometric; criminal records; **children's data** (a category, not just a threshold). Explicit consent required. Tag: `ARCH-DISSOLVES` where provable-not-disclosable; else `PROCEDURAL`.  
  <sub>from 2022-01-02 · `ARCH-DISSOLVES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, portability, objection, adm** - Information about the processing, free of charge (Art. 13); portability (Art. 14); correction and erasure (Art. 15); restriction (Art. 16); objection to direct marketing, statistical surveys and unlawful processing (Art. 17); objection to automated decisions with legal or serious effects, with human review on request (Art. 18). (Arts. 13-18)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- `response_days:` **none** - The Decree-Law sets no response period for rights requests; only correction is due 'without undue delay' (Art. 15(1)). Periods are left to the unissued Executive Regulations. (Arts. 13-18)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- "Data subject rights similar to GDPR" (sourced characterization only). Individual anchors and clocks *not located* `[UNVERIFIED — Arts. 13–18 range; confirm]`. Tag: `PROCEDURAL`.  
  <sub>from 2022-01-02 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Personal data must not be kept after the purpose of processing is exhausted, unless anonymised; erasure is also a data-subject right (Art. 15) and processors must erase at the end of processing (Art. 8). (Art. 5(7))  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- *Not located* `[UNVERIFIED]`. P4. Tag: `ARCH-SATISFIES` pending anchor.  
  <sub>from 2022-01-02 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A8 - Breach notification

- `clock_model:` **promptness-standard** - Notify the Data Office on becoming aware of a breach that would prejudice the privacy, confidentiality and security of data, within the period and procedure set by the Executive Regulations (not issued). The notice must give the nature, causes and approximate number of records, DPO details, likely effects and corrective measures. (Art. 9)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- `clock_model:` fixed-clock (de facto) — Data Office operates a **72-hour de facto breach-notification standard**; detailed timelines in Cabinet Decision No. 33 of 2024 (web check 2026-07-05) `[UNVERIFIED at article level — confirm the Decision's breach articles before reliance]`. Tag: duty `PROCEDURAL`.  
  <sub>from 2022-01-02 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- **Correction (2026-11-12).** The '72-hour de facto standard' in the prose record rested on the same unsupported Cabinet Decision. The Decree-Law contains a breach-notification duty; its deadline awaits the Executive Regulations. The typed clock cells were withdrawn.  
  <sub>from 2022-01-02 · [secondary](https://www.businessdubai.ae/blogs/uae-pdpl-data-protection), 2026-11-12</sub>
- `threshold:` **Breach that would prejudice privacy, confidentiality and security of data (Office and data subject)** - Office: a breach that would prejudice the privacy, confidentiality and security of personal data. Data subject: where the breach would prejudice the privacy and confidentiality of their data. Processors tell the controller of any breach. (Art. 9(1)-(3))  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- `threshold_kind:` **risk** - The test is harm or risk; no headcount limb decides whether a breach is notifiable. (Art. 9(1)-(3))  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>

## A9 - Children

- `age_source:` **none** - The Decree-Law has no provision on children or minors. (Arts. 1-31)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- Children's data is a sensitive category (see A5); age threshold *not located*.  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- Correction: the Decree-Law does not list children's data as a sensitive category and sets no age threshold. (Art. 1)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Transfer to jurisdictions with data protection legislation and a supervisory authority, or under agreements the State is party to (Art. 22); otherwise under a contract imposing equivalent obligations, the subject's explicit consent, legal claims, contract performance, international judicial cooperation, or public interest (Art. 23). (Arts. 22-23) `[VERIFY - Art. 22's adequacy route involves the Office's approval; the Art. 23 grounds need none on the text. Operational controls await the Executive Regulations. This changes conflict C3's parties.]`  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- `transfer_model:` approval-based/adequacy — transfer requires UAE Data Office approval or adequacy assessment (sourced). Tag: `PROCEDURAL` + `ARCH-DISSOLVES` for non-personal-before-export.  
  <sub>from 2022-01-02 · `PROCEDURAL` · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A11 - Security safeguards

- `standard:` **principles** - Appropriate technical and organisational measures in line with international best practice, reflecting risks and costs, including encryption, pseudonymisation, ongoing confidentiality and resilience, timely restoration after incidents, and regular testing. (Art. 20)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- *Not located* `[UNVERIFIED]`. **P7**. Tag: `ARCH-SATISFIES` pending anchor.  
  <sub>from 2022-01-02 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** - Assess impact before processing that is high-risk because of new technologies; required in particular for systematic profiling with legal or serious effects and for large-volume sensitive data. The Office may list processing that needs no assessment. (Art. 21)  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-14</sub>
- *Not located in suite sources* `[UNVERIFIED — the PDPL contains a DPIA duty for high-risk processing per implementing regs; confirm]`.  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
