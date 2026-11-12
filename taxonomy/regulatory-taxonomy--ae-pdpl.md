# Record: UAE - PDPL (federal)

> **GENERATED** from `taxonomy/data/ae-pdpl.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `ae-pdpl` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `ae-pdpl` | Federal Decree-Law No. 45 of 2021; effective Jan 2 2022 (implementing regulations in force 2023 per source) | in force 2022-01-02 | 2026-11-12 ([source](https://www.morganlewis.com/pubs/2026/06/uae-establishes-federal-authority-for-artificial-intelligence-and-data)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| PDPL Executive Regulations and an operational federal regulator | STILL NOT ISSUED as of mid/late 2026 per Chambers 2026, Morgan Lewis (June 2026) and a September 2026 search of the official portal. A Federal Authority for Artificial Intelligence and Data was announced 2026-06-14, absorbing the Data Office; it is expected to finalise the regulations | 2026-11-12 ([source](https://www.morganlewis.com/pubs/2026/06/uae-establishes-federal-authority-for-artificial-intelligence-and-data)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-04. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - Applies to a controller or processor residing outside the State that processes personal data of data subjects inside the State. (Art. 2(1)(c))  
  <sub>from 2022-01-02 · [primary](https://uaelegislation.gov.ae/en/legislations/1972/download), 2026-11-12</sub>
- `scope:` **Processing of personal data of data subjects in the UAE, and by controllers or processors in the UAE; DIFC and ADGM free zones have their own laws**  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- Processing of personal data of individuals in the UAE by entities operating in the UAE (sourced). Free-zone carve-outs: DIFC/ADGM (above).  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A1 - Enforcement

- `private_right_of_action:` *not located*  
  <sub>from 2022-01-02</sub>
- `authority:` **UAE Data Office (in transition to a federal AI and data authority announced 2026-06-14)**  
  <sub>from 2022-01-02 · [secondary](https://www.morganlewis.com/pubs/2026/06/uae-establishes-federal-authority-for-artificial-intelligence-and-data), 2026-11-12</sub>
- `penalty_ceiling:` **Not set: amounts await the Executive Regulations**  
  <sub>from 2022-01-02 · [secondary](https://www.morganlewis.com/pubs/2026/06/uae-establishes-federal-authority-for-artificial-intelligence-and-data), 2026-11-12</sub>
- UAE Data Office. Penalties: **administrative fines AED 50,000 – 5M** (web check 2026-07-05); Data Office may also suspend/restrict processing; factors: severity, sensitive data, volume, intent, history. *(Correction note: the suite's "up to AED 20M for intentional/systematic" figure was not corroborated by the primary-source check — treat as withdrawn.)* Implementing rules: **Cabinet Decision No. 33 of 2024** (in force 2024).  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- **Correction (2026-11-12).** The prose record said administrative fines of AED 50,000-5M applied under 'Cabinet Decision No. 33 of 2024'. That is not supported: the PDPL's Executive Regulations - which would set penalties, procedures and thresholds - have not been issued, and several contradictory Cabinet Decision numbers circulate. Penalty amounts are **not yet set**. The regulator is in transition to the Federal Authority for Artificial Intelligence and Data (announced 2026-06-14).  
  <sub>from 2022-01-02 · [secondary](https://www.morganlewis.com/pubs/2026/06/uae-establishes-federal-authority-for-artificial-intelligence-and-data), 2026-11-12</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases**  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `default_posture:` **opt-in**  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `sensitive_consent:` **opt-in-explicit**  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `basis_model:` enumerated-bases — six bases including consent and legitimate interests (sourced). Sensitive escalation: explicit consent (sourced). Tag: `PROCEDURAL`.  
  <sub>from 2022-01-02 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A3 - Collection limitation

- `test_type:` **necessity** `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2022-01-02</sub>
- `test_type:` necessity. Minimization hook: **Art. 4** per the quick-select row `[UNVERIFIED — the brief entry gives no article detail; confirm Art. 4's text against primary]`. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2022-01-02 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Implicit in the lawful-basis and consent structure; no dedicated anchor located**  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- Implicit in the six-bases + consent structure; dedicated anchor *not located* `[UNVERIFIED]`. P2. Tag: `PROCEDURAL`.  
  <sub>from 2022-01-02 · P2 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list**  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `categories:` **health, financial-account-credentials, genetic, biometric, criminal-data**  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `sensitive_model:` prohibitive-list (consent-escalation form). Sourced list: health; financial; genetic; biometric; criminal records; **children's data** (a category, not just a threshold). Explicit consent required. Tag: `ARCH-DISSOLVES` where provable-not-disclosable; else `PROCEDURAL`.  
  <sub>from 2022-01-02 · `ARCH-DISSOLVES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, portability, objection, adm** - Information, portability, correction and erasure, restriction, objection including to automated processing. (Arts. 13-18)  
  <sub>from 2022-01-02 · [secondary](https://cybersigmacs.com/knowledge-center/uae-pdpl/), 2026-11-12</sub>
- `response_days:` *not located*  
  <sub>from 2022-01-02</sub>
- "Data subject rights similar to GDPR" (sourced characterization only). Individual anchors and clocks *not located* `[UNVERIFIED — Arts. 13–18 range; confirm]`. Tag: `PROCEDURAL`.  
  <sub>from 2022-01-02 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A7 - Retention & erasure

- `deletion_duty:` **on-request** - Erasure is a data-subject right. (Art. 15) `[VERIFY - Article number inferred from the Arts. 13-18 range; a self-executing duty was not checked.]`  
  <sub>from 2022-01-02 · [secondary](https://cybersigmacs.com/knowledge-center/uae-pdpl/), 2026-11-12</sub>
- *Not located* `[UNVERIFIED]`. P4. Tag: `ARCH-SATISFIES` pending anchor.  
  <sub>from 2022-01-02 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A8 - Breach notification

- `clock_model:` **promptness-standard** - A breach-notification duty exists but the Decree-Law gives no number of days; the period is left to Executive Regulations that have not been issued. (Art. 9) `[VERIFY - Strictly the period is undefined, not 'prompt'; this is the nearest enum value.]`  
  <sub>from 2022-01-02 · [secondary](https://docs.modulos.ai/frameworks/uae-pdpl/faq), 2026-11-12</sub>
- `clock_model:` fixed-clock (de facto) — Data Office operates a **72-hour de facto breach-notification standard**; detailed timelines in Cabinet Decision No. 33 of 2024 (web check 2026-07-05) `[UNVERIFIED at article level — confirm the Decision's breach articles before reliance]`. Tag: duty `PROCEDURAL`.  
  <sub>from 2022-01-02 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- **Correction (2026-11-12).** The '72-hour de facto standard' in the prose record rested on the same unsupported Cabinet Decision. The Decree-Law contains a breach-notification duty; its deadline awaits the Executive Regulations. The typed clock cells were withdrawn.  
  <sub>from 2022-01-02 · [secondary](https://www.businessdubai.ae/blogs/uae-pdpl-data-protection), 2026-11-12</sub>

## A9 - Children

- `age_source:` *not located*  
  <sub>from 2022-01-02</sub>
- Children's data is a sensitive category (see A5); age threshold *not located*.  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A10 - Cross-border transfer

- `transfer_model:` **approval-based**  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `transfer_model:` approval-based/adequacy — transfer requires UAE Data Office approval or adequacy assessment (sourced). Tag: `PROCEDURAL` + `ARCH-DISSOLVES` for non-personal-before-export.  
  <sub>from 2022-01-02 · `PROCEDURAL` · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A11 - Security safeguards

- `standard:` **principles** - General personal-data security article. (Art. 20) `[VERIFY - The article text was not read.]`  
  <sub>from 2022-01-02 · [secondary](https://cybersigmacs.com/knowledge-center/uae-pdpl/), 2026-11-12</sub>
- *Not located* `[UNVERIFIED]`. **P7**. Tag: `ARCH-SATISFIES` pending anchor.  
  <sub>from 2022-01-02 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** - Impact assessment required before processing that poses a high risk to privacy and confidentiality. (Art. 21)  
  <sub>from 2022-01-02 · [secondary](https://cm.twobirds.com/en/insights/2021/uae/how-does-the-new-uae-federal-decree-law-on-personal-data-protection-compare-against-the-gdpr), 2026-11-12</sub>
- *Not located in suite sources* `[UNVERIFIED — the PDPL contains a DPIA duty for high-risk processing per implementing regs; confirm]`.  
  <sub>from 2022-01-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
