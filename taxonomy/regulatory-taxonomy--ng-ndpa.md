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
- `scope:` **Processing of personal data of persons in Nigeria, regardless of where the controller is** - Automated or manual processing where the controller or processor is domiciled, resident or operating in Nigeria, where processing occurs in Nigeria, or where a controller or processor outside Nigeria processes personal data of a data subject in Nigeria. (NDPA s. 2) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- Extraterritorial: applies to processing of PI of persons in Nigeria regardless of controller location (sourced). Context note (sourced): 220M+ population, Africa's largest economy.  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - A data subject who suffers injury, loss or harm from a violation may recover damages in civil proceedings; the section sets no further condition. (NDPA s. 51) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- `authority:` **Nigeria Data Protection Commission (NDPC)** - Data subjects may complain to the Commission, which investigates complaints that are not frivolous and may act on its own initiative; it issues compliance orders and then enforcement orders (remedy, compensation, disgorgement of profits or a penalty). Judicial review within 30 days of an order. (NDPA ss. 46-48, 50) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- `penalty_ceiling:` **Data controllers or processors of major importance: the greater of NGN 10M or 2% of annual gross revenue; others: the greater of NGN 2M or 2%. Failing to obey a compliance order is also an offence: the same fine, up to one year in prison, or both** - Weighed on nature, gravity, duration, number of data subjects, damage and mitigation, intent or negligence, cooperation and data types. Corrects the suite, which carried only the higher tier. (NDPA ss. 48(4)-(6), 49(1)) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- Nigeria Data Protection Commission (**NDPC**). Penalties: up to NGN 10M (~USD 13K) **or 2% of annual gross revenue**, whichever higher (sourced). Private right of action: *not located*.  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases** - Consent for a specific purpose not withdrawn, or necessity for a contract, legal obligation, vital interests, public task or legitimate interests. Legitimate interests fail where they override the data subject's rights or the processing would not reasonably be expected. (NDPA s. 25) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- `default_posture:` **opt-in** - Consent must be affirmative: silence, inactivity and pre-ticked boxes are not consent; the controller proves it; it cannot be a condition of a contract for unnecessary data; the right to withdraw is stated first and withdrawal must be as easy as giving it. (NDPA ss. 26, 35) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- `sensitive_consent:` **opt-in-explicit** - Prohibited unless one of nine grounds applies, the first being explicit consent; others include employment and social-security law, vital interests, non-profit members, legal claims, substantial public interest under law, medical care, public health and archiving or research under law. (NDPA s. 30(1)) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- `basis_model:` enumerated-bases — GDPR-aligned six bases (sourced). Sensitive escalation: *not located* `[UNVERIFIED — s. 30 sensitive-data conditions; confirm]`. Tag: `PROCEDURAL`.  
  <sub>from 2023-06-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Adequate, relevant and limited to the minimum necessary for the purposes. (NDPA s. 24(1)(c)) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- `test_type:` necessity (GDPR-aligned, sourced). Minimization hook: **Sec. 24** per the quick-select row `[UNVERIFIED — the brief entry gives no article text; s. 24 is the data-protection-principles section in the canonical Act; confirm]`. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2023-06-13 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Specified, explicit and legitimate purposes; no further processing incompatible with them** (NDPA s. 24(1)(b)) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- Within the GDPR-aligned principles (sourced characterization); dedicated anchor *not located* `[UNVERIFIED]`. P2. Tag: `PROCEDURAL`.  
  <sub>from 2023-06-13 · P2 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Processing is prohibited unless a listed ground applies; the Commission may prescribe further categories and grounds. (NDPA ss. 30, 65) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- `categories:` **genetic, biometric, racial-ethnic-origin, religious-beliefs, health, political-opinions, trade-union-membership** - Genetic and biometric data used to identify, race or ethnic origin, religious or similar beliefs, health status, sex life (no slug), political opinions or affiliations, trade union membership, and categories the Commission prescribes. (NDPA s. 65) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- *Not located in suite sources* `[UNVERIFIED — s. 30: health, race/ethnicity, religious/similar beliefs, sex life, political opinions/affiliations, criminal records, genetic/biometric; confirm]`. `sensitive_model:` pending confirmation.  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, objection, adm, portability** - Access to information and a copy in a common electronic format; correction; erasure without undue delay; restriction pending a request, objection or legal claim; withdrawal of consent; objection, absolute for direct marketing; no solely automated decisions with significant effects, with human review; portability. (NDPA ss. 34-38) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- `response_days:` **none** - No fixed period. The Act asks for responses without constraint or unreasonable delay; the GAID sets none for rights requests, says untimed obligations are discharged timeously, and expects inaccuracy complaints resolved in practice within 21 days. The 30-day figure in secondary sources was not found. (NDPA s. 34(1); GAID 2025 art. 49(2), Sch. 2)  
  <sub>from 2023-06-13 · [primary](https://ndpc.gov.ng/wp-content/uploads/2025/07/NDP-ACT-GAID-2025-MARCH-20TH.pdf), 2026-11-14</sub>
- "Data subject rights" (sourced characterization only); anchors and clocks *not located* `[UNVERIFIED — ss. 34–38 range; confirm]`. Tag: `PROCEDURAL`.  
  <sub>from 2023-06-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Erase without undue delay where the data is no longer needed or no other lawful basis remains, and on request; storage limited to what the lawful basis needs. The GAID sets an outer limit of six months after the purpose is accomplished where no law sets a period. (NDPA ss. 24(1)(d), 34(1)(d), 34(2); GAID 2025 art. 49(3)) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- *Not located* `[UNVERIFIED]`. P4.  
  <sub>from 2023-06-13 · P4 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - Processor tells the controller on becoming aware. Controller tells the Commission within 72 hours of becoming aware where the breach is likely to risk individuals' rights, and data subjects immediately where the risk is high; information may follow in phases; every breach is recorded. The GAID treats a breach as high-risk where it may enable fraud, identity theft or exposure of sensitive data. (NDPA s. 40(1)-(3), (8)-(9); GAID 2025 art. 33) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- `authority_deadline_hours:` **72** - Within 72 hours of becoming aware of a breach likely to result in a risk to individuals' rights and freedoms. (NDPA s. 40(2)) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- `clock_model:` fixed-clock — **72-hour breach notification** (sourced) `[UNVERIFIED anchor — s. 40 to NDPC within 72h; confirm]`. Tag: duty `PROCEDURAL`.  
  <sub>from 2023-06-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A9 - Children

- `age_source:` **statutory** - A parent's or legal guardian's consent for a child or a person lacking legal capacity, checked by age and consent verification (a government-approved ID is appropriate), with exceptions for vital interests, care by a bound professional and court proceedings. The Commission is to regulate children aged 13 and above using services at their own request. (NDPA s. 31) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- `child_age:` **18** - 'Child' takes its meaning from the Child's Rights Act 2003, which sets the age at 18; s. 31(5) contemplates regulations for children 13 and over. (NDPA ss. 31, 65) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online. The age itself was taken from the Child's Rights Act, which was not read.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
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

- `standard:` **principles** - Appropriate measures weighed on sensitivity, potential harm, extent, retention and cost relative to size, including pseudonymisation, encryption, resilience, timely restoration, periodic risk assessment, regular testing and updates. (NDPA ss. 24(1)(f), 39) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- Implicit in GDPR-aligned principles; anchor *not located* `[UNVERIFIED]`. **P7**. Tag: `ARCH-SATISFIES` pending anchor.  
  <sub>from 2023-06-13 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** - Before processing that may result in high risk; consult the Commission if high risk remains. The GAID lists fifteen triggers, among them profiling, systematic monitoring, sensitive data, vulnerable subjects, health care, digital financial services, e-commerce, education records, surveillance cameras and cross-border transfers. (NDPA s. 28; GAID 2025 art. 28(3)) `[VERIFY - Read from a reproduction of the Act on KPMG's site; the Official Gazette copy was not located online.]`  
  <sub>from 2023-06-13 · [primary](https://assets.kpmg.com/content/dam/kpmg/ng/pdf/nigeria-data-protection-act2023.pdf), 2026-11-14</sub>
- **DPO required for large-scale or sensitive processing** (sourced — a governance-roles fact; parked for the v1.1 A1 field). DPIA duty: *not located* `[UNVERIFIED — s. 28 DPIA for high-risk processing; confirm]`.  
  <sub>from 2023-06-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-04</sub>
- Controllers and processors of major importance register with the Commission (NDPA s. 44). The GAID sets three tiers by data subjects processed in six months: over 5,000 (Ultra-High), over 1,000 (Extra-High) and over 200 (Ordinary-High). Compliance audits within 15 months of starting business and annually after; Ultra- and Extra-High file returns by 31 March each year. (NDPA s. 44; GAID 2025 arts. 7-10, Sch. 7)  
  <sub>from 2023-06-13 · `PROCEDURAL` · [primary](https://ndpc.gov.ng/wp-content/uploads/2025/07/NDP-ACT-GAID-2025-MARCH-20TH.pdf), 2026-11-14</sub>
