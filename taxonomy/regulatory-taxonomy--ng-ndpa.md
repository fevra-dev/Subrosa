# Record: Nigeria - NDPA

> **GENERATED** from `taxonomy/data/ng-ndpa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `ng-ndpa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `ng-ndpa` | Nigeria Data Protection Act 2023 (signed June 2023; replaces NDPR 2019) - Read in the Official Gazette: Federal Republic of Nigeria Official Gazette No. 119, Vol. 110, 1 July 2023, Act No. 37, pp. A717-758, as hosted by the Nigerian Communications Commission. The NDPC's General Application and Implementation Directive (GAID) 2025 read on the Commission's site. | in force 2023-06-13 | 2026-11-14 ([source](https://ncc.gov.ng/media/801/view)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| NDPC implementing directives and enforcement | The NDPC issued the General Application and Implementation Directive (GAID) on 2025-03-20, reported as taking effect in September 2025. The exact effective date was not confirmed. | 2026-11-12 ([source](https://ndpc.gov.ng/wp-content/uploads/2025/07/NDP-ACT-GAID-2025-MARCH-20TH.pdf)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-04. On 2026-11-14 the Act was read in the Official Gazette and every axis note rewritten from it; the migrated prose and its `[UNVERIFIED]` markers are in git history.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - Applies where the controller or processor is not domiciled, resident or operating in Nigeria but processes personal data of a data subject in Nigeria. (NDPA s. 2)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-12</sub>
- `scope:` **Processing of personal data of persons in Nigeria, regardless of where the controller is** - Automated or manual processing where the controller or processor is domiciled, resident or operating in Nigeria, where processing occurs in Nigeria, or where a controller or processor outside Nigeria processes personal data of a data subject in Nigeria. (NDPA s. 2)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- Applies where the controller or processor is domiciled, resident or operating in Nigeria, where processing occurs in Nigeria, or where a controller or processor outside Nigeria processes personal data of a data subject in Nigeria (s. 2(2)). Purely personal or household processing is exempt; processing for crime, a national public health emergency, national security, journalism, education, art or literature, and legal claims is exempt from most of Part V except ss. 24, 25, 32 and 40 (s. 3). (NDPA ss. 2-3)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - A data subject who suffers injury, loss or harm from a violation may recover damages in civil proceedings; the section sets no further condition. (NDPA s. 51)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- `authority:` **Nigeria Data Protection Commission (NDPC)** - Data subjects may complain to the Commission, which investigates complaints that are not frivolous and may act on its own initiative; it issues compliance orders and then enforcement orders (remedy, compensation, disgorgement of profits or a penalty). Judicial review within 30 days of an order. (NDPA ss. 46-48, 50)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- `penalty_ceiling:` **Data controllers or processors of major importance: the greater of NGN 10M or 2% of annual gross revenue; others: the greater of NGN 2M or 2%. Failing to obey a compliance order is also an offence: the same fine, up to one year in prison, or both** - Weighed on nature, gravity, duration, number of data subjects, damage and mitigation, intent or negligence, cooperation and data types. Corrects the suite, which carried only the higher tier. (NDPA ss. 48(4)-(6), 49(1))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- The Commission takes complaints and may investigate on its own initiative (s. 46), issues compliance orders (s. 47) and enforcement orders requiring a remedy, compensation, an account of profits or a penalty (s. 48), with judicial review within 30 days (s. 50). Failing to obey an order is an offence (s. 49). Data subjects may sue for damages (s. 51). (NDPA ss. 46-51)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases** - Consent for a specific purpose not withdrawn, or necessity for a contract, legal obligation, vital interests, public task or legitimate interests. Legitimate interests fail where they override the data subject's rights or the processing would not reasonably be expected. (NDPA s. 25)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- `default_posture:` **opt-in** - Consent must be affirmative: silence, inactivity and pre-ticked boxes are not consent; the controller proves it; it cannot be a condition of a contract for unnecessary data; the right to withdraw is stated first and withdrawal must be as easy as giving it. (NDPA ss. 26, 35)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- `sensitive_consent:` **opt-in-explicit** - Prohibited unless one of nine grounds applies, the first being the data subject's consent for the specific purpose or purposes; the Act does not say 'explicit' here, but consent must be affirmative (s. 26). Other grounds: employment and social-security law, vital interests, non-profit members, legal claims, substantial public interest under law, medical care, public health, and archiving or research under law. (NDPA s. 30(1))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- Six lawful bases, consent being one (s. 25(1)); legitimate interests fail where they override the data subject's rights or the processing would not reasonably be expected (s. 25(2)). The controller proves consent; silence, inactivity and pre-selected confirmations are not consent; the right to withdraw is stated before consent is given (s. 26). Sensitive data: s. 30. (NDPA ss. 25-26, 30)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Adequate, relevant and limited to the minimum necessary for the purposes. (NDPA s. 24(1)(c))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- Personal data must be adequate, relevant and limited to the minimum necessary for the purposes. (NDPA s. 24(1)(c))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Specified, explicit and legitimate purposes; no further processing incompatible with them** (NDPA s. 24(1)(b))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- Collected for specified, explicit and legitimate purposes and not further processed in a way incompatible with them. (NDPA s. 24(1)(b))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Processing is prohibited unless a listed ground applies; the Commission may prescribe further categories and grounds. (NDPA ss. 30, 65)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- `categories:` **genetic, biometric, racial-ethnic-origin, religious-beliefs, health, political-opinions, trade-union-membership** - Genetic and biometric data used to identify, race or ethnic origin, religious or similar beliefs, health status, sex life (no slug), political opinions or affiliations, trade union membership, and categories the Commission prescribes. (NDPA s. 65)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- Genetic and biometric data used to uniquely identify a person, race or ethnic origin, religious or similar beliefs including conscience or philosophy, health status, sex life, political opinions or affiliations, trade union membership, and other information the Commission prescribes (s. 65). Criminal records are not in the list. Processing is prohibited unless one of nine grounds in s. 30(1) applies. (NDPA ss. 30, 65)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, objection, adm, portability** - Access to information and a copy in a commonly used electronic format; correction; erasure without undue delay; restriction pending a request, objection or legal claim; withdrawal of consent; objection, absolute for direct marketing; no solely automated decisions with significant effects, with human intervention. Portability: s. 38 lets the Commission establish it, and GAID 2025 art. 37 does, for data given on consent or under a contract. (NDPA ss. 34-38; GAID 2025 art. 37)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- `response_days:` **none** - No fixed period. The Act asks for responses without constraint or unreasonable delay; the GAID sets none for rights requests, says untimed obligations are discharged timeously, and expects inaccuracy complaints resolved in practice within 21 days. The 30-day figure in secondary sources was not found. (NDPA s. 34(1); GAID 2025 art. 49(2), Sch. 2)  
  <sub>from 2023-06-13 · [primary](https://ndpc.gov.ng/wp-content/uploads/2025/07/NDP-ACT-GAID-2025-MARCH-20TH.pdf), 2026-11-14</sub>
- Access and a copy in a commonly used electronic format, rectification, erasure and restriction (s. 34); withdrawal of consent at any time, as easy as giving it (s. 35); objection, absolute for direct marketing and related profiling (s. 36); no solely automated decisions with significant effects, with human intervention (s. 37). Portability exists where the Commission's regulations establish it (s. 38); GAID 2025 art. 37 does so for data given on consent or under a contract. (NDPA ss. 34-38; GAID 2025 art. 37)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Erase without undue delay where the data is no longer needed or no other lawful basis remains, and on request; storage limited to what the lawful basis needs. The GAID sets an outer limit of six months after the purpose is accomplished where no law sets a period. (NDPA ss. 24(1)(d), 34(1)(d), 34(2); GAID 2025 art. 49(3))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- Kept no longer than necessary for the lawful basis (s. 24(1)(d)); erasure without undue delay on request, and mandatory where the data is no longer necessary or no lawful basis remains (s. 34(1)(d), (2)). Where no law sets a period, storage lapses within six months of the purpose being accomplished, save for legal claims and due diligence (GAID 2025 art. 49(3)-(4)). (NDPA ss. 24(1)(d), 34; GAID 2025 art. 49(3)-(4))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - Processor tells the controller on becoming aware. Controller tells the Commission within 72 hours of becoming aware where the breach is likely to risk individuals' rights, and data subjects immediately where the risk is high; information may follow in phases; every breach is recorded. The GAID treats a breach as high-risk where it may enable fraud, identity theft or exposure of sensitive data. (NDPA s. 40(1)-(3), (8)-(9); GAID 2025 art. 33)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- `authority_deadline_hours:` **72** - Within 72 hours of becoming aware of a breach likely to result in a risk to individuals' rights and freedoms. (NDPA s. 40(2))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- `clock_start:` **awareness** - From becoming aware of the breach. (NDPA s. 40(2))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- Processors tell the controller on becoming aware (s. 40(1)); controllers tell the Commission within 72 hours of becoming aware of a breach likely to risk individuals' rights and freedoms (s. 40(2)), and data subjects immediately where the risk is high (s. 40(3)); information may follow in phases (s. 40(9)); every breach is recorded (s. 40(8)). High risk includes possible fraud, identity theft or exposure of sensitive data (GAID 2025 art. 33(2)). (NDPA s. 40; GAID 2025 art. 33(2))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>

## A9 - Children

- `age_source:` **statutory** - A parent's or legal guardian's consent for a child or a person lacking legal capacity, checked by age and consent verification (a government-approved ID is appropriate), with exceptions for vital interests, care by a bound professional and court proceedings. The Commission is to regulate children aged 13 and above using services at their own request. (NDPA s. 31)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- `child_age:` **18** - 'Child' takes its meaning from the Child's Rights Act 2003 (NDPA s. 65), which defines a child as a person under the age of eighteen years and the age of majority as eighteen (CRA s. 277); the CRA prevails over inconsistent enactments on children (s. 274). States apply it through their own Child's Rights Laws, and a few set a different age; the NDPA's reference is to the federal Act. NDPA s. 31(5) contemplates regulations for children 13 and over. (NDPA ss. 31, 65; Child's Rights Act 2003 (Act No. 26) ss. 274, 277)  
  <sub>from 2023-06-13 · [primary](https://www.refworld.org/sites/default/files/attachments/556820554.pdf), 2026-11-14</sub>
- A parent's or legal guardian's consent, with appropriate age and consent verification; government-approved identification is an appropriate mechanism (s. 31(1)-(3)). The Commission is to make regulations for children 13 and over using electronic services at their own request (s. 31(5)). 'Child' takes its meaning from the Child's Rights Act 2003 (s. 65). (NDPA ss. 31, 65)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Part VIII: adequacy of protection plus other bases; the Commission determines whether countries, binding corporate rules, contractual clauses, codes or certifications are adequate. (NDPA ss. 41-43)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- No transfer abroad unless the recipient is subject to adequate protection (a law, binding corporate rules, contractual clauses, a code of conduct or certification) or a s. 43 condition applies; the basis is recorded (s. 41). The Commission decides adequacy and approves instruments, may rely on other jurisdictions' adequacy decisions, and the absence of a decision does not imply adequacy (s. 42). Without adequacy: informed consent, contract, the data subject's sole benefit, important public interest, legal claims or vital interests (s. 43). (NDPA ss. 41-43)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- Nigeria joined the Global CBPR Forum as an Associate in 2025 - a signal on its transfer posture, not a transfer mechanism in the Act.  
  <sub>from 2023-06-13 · [secondary](https://nhimg.org/global-privacy-regulatory-map), 2026-11-12</sub>

## A11 - Security safeguards

- `standard:` **principles** - Appropriate measures weighed on sensitivity, potential harm, extent, retention and cost relative to size, including pseudonymisation, encryption, resilience, timely restoration, periodic risk assessment, regular testing and updates. (NDPA ss. 24(1)(f), 39)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- Appropriate technical and organisational measures weighed on the amount and sensitivity of data, the likely harm, the extent of processing, retention and cost relative to size, including pseudonymisation, encryption, resilience, timely restoration and regular testing. (NDPA s. 39)  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** - Before processing that may result in high risk; consult the Commission if high risk remains. The GAID lists fifteen triggers, among them profiling, systematic monitoring, sensitive data, vulnerable subjects, health care, digital financial services, e-commerce, education records, surveillance cameras and cross-border transfers. (NDPA s. 28; GAID 2025 art. 28(3))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- A data privacy impact assessment before processing likely to result in high risk, consulting the Commission first if high risk remains (s. 28). Controllers of major importance designate a DPO (s. 32) and, with processors of major importance, register with the Commission (s. 44). GAID 2025 art. 28(3) makes an assessment mandatory, and filed with the Commission, in fifteen listed cases. (NDPA ss. 28, 32, 44; GAID 2025 art. 28(3))  
  <sub>from 2023-06-13 · [primary](https://ncc.gov.ng/media/801/view), 2026-11-14</sub>
- Controllers and processors of major importance register with the Commission (NDPA s. 44). The GAID sets three tiers by data subjects processed in six months: over 5,000 (Ultra-High), over 1,000 (Extra-High) and over 200 (Ordinary-High). Compliance audits within 15 months of starting business and annually after; Ultra- and Extra-High file returns by 31 March each year. (NDPA s. 44; GAID 2025 arts. 7-10, Sch. 7)  
  <sub>from 2023-06-13 · `PROCEDURAL` · [primary](https://ndpc.gov.ng/wp-content/uploads/2025/07/NDP-ACT-GAID-2025-MARCH-20TH.pdf), 2026-11-14</sub>
