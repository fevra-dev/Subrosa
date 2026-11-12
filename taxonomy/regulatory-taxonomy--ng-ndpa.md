# Record: Nigeria - NDPA

> **GENERATED** from `taxonomy/data/ng-ndpa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `ng-ndpa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `ng-ndpa` | Nigeria Data Protection Act 2023 (signed June 2023; replaces NDPR 2019) | in force 2023-06-13 | 2026-11-12 ([source](https://nhimg.org/global-privacy-regulatory-map)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| NDPC implementing directives and enforcement | The NDPC issued the General Application and Implementation Directive (GAID) on 2025-03-20, reported as taking effect in September 2025. The exact effective date was not confirmed. | 2026-11-12 ([source](https://ndpc.gov.ng/wp-content/uploads/2025/07/NDP-ACT-GAID-2025-MARCH-20TH.pdf)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-04. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - Applies where the controller or processor is not domiciled, resident or operating in Nigeria but processes personal data of a data subject in Nigeria. (NDPA s. 2)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-12</sub>
- `scope:` **Processing of personal data of persons in Nigeria, regardless of where the controller is**  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- Extraterritorial: applies to processing of PI of persons in Nigeria regardless of controller location (sourced). Context note (sourced): 220M+ population, Africa's largest economy.  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - The Act has a civil-remedies section. (NDPA s. 51) `[VERIFY - Only the section heading was read; the conditions of the claim were not.]`  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-12</sub>
- `authority:` **Nigeria Data Protection Commission (NDPC)**  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `penalty_ceiling:` **NGN 10M or 2% of annual gross revenue, whichever is higher**  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- Nigeria Data Protection Commission (**NDPC**). Penalties: up to NGN 10M (~USD 13K) **or 2% of annual gross revenue**, whichever higher (sourced). Private right of action: *not located*.  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases**  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `default_posture:` **opt-in**  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `sensitive_consent:` **opt-in-explicit** - The GAID lists processing of sensitive personal data among the cases where consent is required. (NDPA s. 30; GAID 2025) `[VERIFY - s. 30 itself may allow grounds other than consent; not read.]`  
  <sub>from 2023-06-13 · [secondary](https://www.mondaq.com/nigeria/data-protection/1624030/highlights-of-the-nigeria-data-protection-act-general-application-and-implementation-directive-2025), 2026-11-12</sub>
- `basis_model:` enumerated-bases — GDPR-aligned six bases (sourced). Sensitive escalation: *not located* `[UNVERIFIED — s. 30 sensitive-data conditions; confirm]`. Tag: `PROCEDURAL`.  
  <sub>from 2023-06-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A3 - Collection limitation

- `test_type:` **necessity** `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-06-13</sub>
- `test_type:` necessity (GDPR-aligned, sourced). Minimization hook: **Sec. 24** per the quick-select row `[UNVERIFIED — the brief entry gives no article text; s. 24 is the data-protection-principles section in the canonical Act; confirm]`. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2023-06-13 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Within the GDPR-aligned processing principles; no dedicated anchor located**  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- Within the GDPR-aligned principles (sourced characterization); dedicated anchor *not located* `[UNVERIFIED]`. P2. Tag: `PROCEDURAL`.  
  <sub>from 2023-06-13 · P2 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Sensitive personal data has its own section and a higher standard; the GAID lists it among the cases needing consent. (NDPA s. 30) `[VERIFY - Classified as prohibitive-list by analogy with the GDPR model; s. 30's wording was not read.]`  
  <sub>from 2023-06-13 · [secondary](https://www.mondaq.com/nigeria/data-protection/1624030/highlights-of-the-nigeria-data-protection-act-general-application-and-implementation-directive-2025), 2026-11-12</sub>
- `categories:` **genetic, biometric, racial-ethnic-origin, religious-beliefs, health, political-opinions, trade-union-membership** - Also covers sex life, which has no slug in the vocabulary. (NDPA s. 30)  
  <sub>from 2023-06-13 · [secondary](https://www.mondaq.com/nigeria/data-protection/1624030/highlights-of-the-nigeria-data-protection-act-general-application-and-implementation-directive-2025), 2026-11-12</sub>
- *Not located in suite sources* `[UNVERIFIED — s. 30: health, race/ethnicity, religious/similar beliefs, sex life, political opinions/affiliations, criminal records, genetic/biometric; confirm]`. `sensitive_model:` pending confirmation.  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, objection, adm, portability** - Part VI: access, rectification and erasure (s. 34), withdrawal of consent (s. 35), objection (s. 36), automated decision making (s. 37), portability (s. 38). (NDPA ss. 34-38)  
  <sub>from 2023-06-13 · [secondary](https://tnp.com.ng/?p=5129), 2026-11-12</sub>
- `response_days:` **30** - The Act sets no period. The GAID 2025 is reported to expect a response within 30 days of a valid, complete request. (GAID 2025) `[VERIFY - The GAID article was not read; one other secondary source says 'one month'.]`  
  <sub>from 2023-06-13 · [secondary](https://globallawexperts.com/news/how-to-make-a-data-subject-access-request-in-nigeria-online), 2026-11-12</sub>
- "Data subject rights" (sourced characterization only); anchors and clocks *not located* `[UNVERIFIED — ss. 34–38 range; confirm]`. Tag: `PROCEDURAL`.  
  <sub>from 2023-06-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A7 - Retention & erasure

- `deletion_duty:` **on-request** - Erasure is a data-subject right and is not absolute; the controller can refuse on grounds such as a legal obligation. (NDPA s. 34) `[VERIFY - Whether the storage-limitation principle in s. 24 amounts to a self-executing duty was not checked.]`  
  <sub>from 2023-06-13 · [secondary](https://www.techhiveadvisory.africa/insights/data-subject-rights-under-the-nigeria-data-protection-act-building-an-effective-data-subject-rights-request-procedure), 2026-11-12</sub>
- *Not located* `[UNVERIFIED]`. P4.  
  <sub>from 2023-06-13 · P4 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock**  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- `authority_deadline_hours:` **72** - Notify the Commission within 72 hours of becoming aware, where the breach is likely to result in a risk to individuals' rights. (NDPA s. 40)  
  <sub>from 2023-06-13 · [secondary](https://www.mondaq.com/nigeria/data-protection/1366934/the-nigerias-data-protection-act-2023-a-look-at-key-provisions), 2026-11-12</sub>
- `clock_model:` fixed-clock — **72-hour breach notification** (sourced) `[UNVERIFIED anchor — s. 40 to NDPC within 72h; confirm]`. Tag: duty `PROCEDURAL`.  
  <sub>from 2023-06-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A9 - Children

- `age_source:` **statutory** - Consent of a parent or guardian is required for a child or a person lacking capacity. (NDPA s. 31) `[VERIFY - The age that defines a child was not located this pass.]`  
  <sub>from 2023-06-13 · [secondary](https://www.mondaq.com/nigeria/privacy-protection/1700306/gaid-2025-unpacked-series-ii-data-protection-officers-mandatory-consents-and-emerging-technologies), 2026-11-12</sub>
- `child_age:` **18** - A child is a person under 18, in line with the Child Rights Act. (NDPA ss. 31, 65) `[VERIFY - Single low-authority source; the s. 65 definition was not read.]`  
  <sub>from 2023-06-13 · [secondary](https://recording-law.vercel.app/world-data-privacy-laws/nigeria-data-privacy-laws), 2026-11-12</sub>
- *Not located in suite sources* `[UNVERIFIED — s. 31: child = under 18 per the Child Rights Act; verifiable parental consent; confirm]`.  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Part VIII: adequacy of protection plus other bases; the Commission determines whether countries, binding corporate rules, contractual clauses, codes or certifications are adequate. (NDPA ss. 41-43)  
  <sub>from 2023-06-13 · [primary](https://www.dataguidance.com/sites/default/files/data_protection_act_2023.pdf), 2026-11-12</sub>
- *Not located in suite sources* `[UNVERIFIED — ss. 41–43 adequacy-or-safeguards model; confirm]`.  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- Nigeria joined the Global CBPR Forum as an Associate in 2025 - a signal on its transfer posture, not a transfer mechanism in the Act.  
  <sub>from 2023-06-13 · [secondary](https://nhimg.org/global-privacy-regulatory-map), 2026-11-12</sub>

## A11 - Security safeguards

- `standard:` **principles** - The Act has a general security, integrity and confidentiality section. (NDPA s. 39) `[VERIFY - Only the section heading was read; the GAID may add prescriptive measures.]`  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-12</sub>
- Implicit in GDPR-aligned principles; anchor *not located* `[UNVERIFIED]`. **P7**. Tag: `ARCH-SATISFIES` pending anchor.  
  <sub>from 2023-06-13 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** - A data privacy impact assessment is required where processing is likely to result in high risk to rights and freedoms. (NDPA s. 28)  
  <sub>from 2023-06-13 · [secondary](https://www.mondaq.com/nigeria/data-protection/1366934/the-nigerias-data-protection-act-2023-a-look-at-key-provisions), 2026-11-12</sub>
- **DPO required for large-scale or sensitive processing** (sourced — a governance-roles fact; parked for the v1.1 A1 field). DPIA duty: *not located* `[UNVERIFIED — s. 28 DPIA for high-risk processing; confirm]`.  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
