# Record: United States - state comprehensive privacy laws (Virginia model)

> **GENERATED** from `taxonomy/data/us-states.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `us-states` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |
| **Variants** | `md` Maryland Online Data Privacy Act (2025-10-01) · `ut` Utah Consumer Privacy Act (2023-12-31) · `ia` Iowa Consumer Data Protection Act (2025-01-01) · `ct` Connecticut Data Privacy Act (2023-07-01; amended 2026-07-01) · `co` Colorado Privacy Act (2023-07-01) · `fl` Florida Digital Bill of Rights (2024-07-01) · `mn` Minnesota Consumer Data Privacy Act (2025-07-31) · `nj` New Jersey Data Privacy Act (2025-01-15) · `tx` Texas Data Privacy and Security Act (2024-07-01) · `or` Oregon Consumer Privacy Act (2024-07-01) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `va-model` | Virginia Consumer Data Protection Act and the state laws modelled on it (19 in effect besides California) | in force 2023-01-01 | 2026-11-13 ([source](https://law.lis.virginia.gov/vacode/title59.1/chapter53/)) |
| `ok-la-2026` | Oklahoma and Louisiana comprehensive privacy laws (enacted 2026) | enacted 2026-06-30 · in force 2027-01-01 | 2026-11-12 ([source](https://captaincompliance.com/solutions/new-privacy-laws)) |
| `al-2026` | Alabama comprehensive privacy law (enacted 2026) | enacted 2026-06-30 · in force 2027-05-01 | 2026-11-12 ([source](https://captaincompliance.com/solutions/new-privacy-laws)) |
| `vt-2026` | Vermont comprehensive privacy law (enacted 2026) | enacted 2026-06-30 · in force 2028-01-01 | 2026-11-12 ([source](https://captaincompliance.com/solutions/new-privacy-laws)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Content of the four laws enacted in 2026 (OK, LA, AL, VT), and of Kentucky and Rhode Island | NOT DONE: effective dates only. The enacted-date fields on the 2026 instruments are a placeholder (all four were enacted by mid-2026); exact signing dates were not read | 2026-11-12 ([source](https://captaincompliance.com/solutions/new-privacy-laws)) |

One record for the state omnibus laws other than California (which has its own record, `us-ca-ccpa`). The **base cells are the Virginia model** that most states copied; each **variant** carries only where that state departs from it. A state with no variant below follows the base closely on the typed fields.

**Roster (in effect, with effective date and whether a universal opt-out signal must be honoured):** Virginia 2023-01-01 (no) · Colorado 2023-07-01 (yes) · Connecticut 2023-07-01 (yes; major amendments 2026-07-01) · Utah 2023-12-31 (no) · Texas 2024-07-01 (yes) · Oregon 2024-07-01 (yes) · Florida 2024-07-01 (no) · Montana 2024-10-01 (yes) · Delaware 2025-01-01 (yes) · Iowa 2025-01-01 (no) · Nebraska 2025-01-01 (yes) · New Hampshire 2025-01-01 (yes) · New Jersey 2025-01-15 (yes) · Tennessee 2025-07-01 (no) · Minnesota 2025-07-31 (yes) · Maryland 2025-10-01 (yes) · Indiana, Kentucky, Rhode Island 2026-01-01. **Enacted in 2026, not yet in effect:** Oklahoma and Louisiana 2027-01-01, Alabama 2027-05-01, Vermont 2028-01-01.

**Limits of this record (2026-11-12):** built from one secondary comparison table plus general knowledge of the Virginia model, not from the statutes. Kentucky, Rhode Island and the four 2026 laws are listed but not characterized. Thresholds, exemptions and cure periods are in notes, not typed cells. Treat every base cell marked unverified as a prompt to read the statute.

## A0 - Scope & applicability

- `scope:` **Controllers doing business in the state or targeting its residents, above a volume threshold (Virginia: 100,000 consumers, or 25,000 with over 50% of revenue from data sales)** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Persons that conduct business in the Commonwealth or target its residents, above a consumer-count threshold (100,000 consumers a year is the first limb). (Va. Code § 59.1-576(A))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/title59.1/chapter53/section59.1-576/), 2026-11-13</sub>
- `extraterritorial:` **yes** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. The targeting limb reaches businesses outside the state. (Va. Code § 59.1-576(A))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/title59.1/chapter53/section59.1-576/), 2026-11-13</sub>
- [tx] `scope:` **Any business serving Texas residents that is not an SBA small business; no numeric threshold** - No consumer-count or revenue threshold. Applies to a person that conducts business in Texas or produces a product or service consumed by Texas residents, processes or sells personal data, and is not a small business as defined by the US Small Business Administration. (Tex. Bus. & Com. Code § 541.002)  
  <sub>from 2023-01-01 · [primary](https://tcss.legis.texas.gov/resources/BC/pdf/BC.541.pdf), 2026-11-13</sub>
- [tx] Read against the official chapter text. Matches the base on every other typed field: Attorney General exclusive (§ 541.151), 30-day cure (§ 541.154), up to USD 7,500 per violation (§ 541.155), no private right of action (§ 541.156); 45 days plus one 45-day extension (§ 541.052); minimisation, security, sensitive-data consent and COPPA for a known child (§ 541.101); five assessment triggers (§ 541.105); child under 13 (§ 541.001). (Tex. Bus. & Com. Code ch. 541)  
  <sub>from 2023-01-01 · [primary](https://tcss.legis.texas.gov/resources/BC/pdf/BC.541.pdf), 2026-11-13</sub>
- [ct] `scope:` **35,000 consumers, or any processing of sensitive data, or offering personal data for sale** - Thresholds lowered on 2026-07-01: 35,000 consumers (payment-only data excluded) replaces 100,000, and the 25,000-plus-revenue limb is gone. Two groups are covered regardless of volume: persons that control or process sensitive data, and persons that offer personal data for sale. (Conn. Gen. Stat. § 42-516 (as amended effective 2026-07-01))  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>
- [co] Controller duties read against a reproduction of the 2023 code: purpose specification (2), minimisation to what is adequate, relevant and reasonably necessary (3), no secondary use without consent (4), duty of care (5), consent for sensitive data and a parent's consent for a known child (7). Matches the base on those fields. (C.R.S. § 6-1-1308) `[VERIFY - Not the official publication and not the current year's code; the minors' amendments in force since 2025 were not on the page.]`  
  <sub>from 2023-01-01 · [secondary](https://colorado.public.law/statutes/crs_6-1-1308), 2026-11-13</sub>

## A1 - Enforcement

- `authority:` **State attorney general (exclusively, in most states)** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. The Attorney General has exclusive enforcement authority. (Va. Code § 59.1-584(A))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-584/), 2026-11-13</sub>
- `penalty_ceiling:` **Civil penalties per violation set by each state (Virginia: up to USD 7,500)** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Up to USD 7,500 per violation, after a 30-day cure period. (Va. Code § 59.1-584(B)-(C))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-584/), 2026-11-13</sub>
- `private_right_of_action:` **no** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. The chapter creates no private right of action and cannot ground one under another law. (Va. Code § 59.1-584(E))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-584/), 2026-11-13</sub>
- [ct] Attorney General only. A violation is an unfair trade practice under the state consumer-protection statute. The mandatory 60-day cure ended 2024-12-31; since then the Attorney General decides whether to offer one. No private right of action. (Conn. Gen. Stat. § 42-525) `[VERIFY - Read in the version before the 2026-07-01 amendments; the amended § 42-525 was not reached.]`  
  <sub>from 2023-01-01 · [primary](https://prdext2.cga.ct.gov/current/pub/chap_743jj.htm), 2026-11-13</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **notice-and-optout**  
  <sub>from 2023-01-01 · `PROCEDURAL` · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- `default_posture:` **opt-out** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Opt out of targeted advertising, sale, and profiling with legal or similarly significant effects. (Va. Code § 59.1-577(A)(5))  
  <sub>from 2023-01-01 · `ARCH-SATISFIES` when the opt-out signal is honoured by a technical control · [primary](https://law.lis.virginia.gov/vacode/59.1-577), 2026-11-13</sub>
- `sensitive_consent:` **opt-in-explicit** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. No processing of sensitive data without consent; a known child's data follows COPPA. (Va. Code § 59.1-578(A)(5))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-578), 2026-11-13</sub>
- [ut] `sensitive_consent:` **opt-out** - Notice and opt-out only; also no assessments, no profiling opt-out, no appeal right.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [ia] `sensitive_consent:` **opt-out** - Notice and opt-out only; no assessments; no correction right.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [md] Sensitive data may be collected, processed or shared only where strictly necessary for the requested product or service; consent does not widen that. Selling sensitive data is prohibited with no exception. Consent must be as easy to revoke as to give, and processing stops within 30 days of revocation. (Md. Code, Com. Law § 14-4707(a)(1)-(2), (b)(1)(iii), (b)(2))  
  <sub>from 2023-01-01 · [primary](https://mgaleg.maryland.gov/2026RS/Statute_Web/gcl/14-4707.pdf), 2026-11-13</sub>
- [tx] A small business exempt from the chapter still may not sell sensitive personal data without the consumer's prior consent; the chapter's civil penalty applies. A controller that sells sensitive or biometric data must post a specific notice saying so. (Tex. Bus. & Com. Code §§ 541.107, 541.102(b)-(c))  
  <sub>from 2023-01-01 · [primary](https://tcss.legis.texas.gov/resources/BC/pdf/BC.541.pdf), 2026-11-13</sub>
- [ct] Selling sensitive data without consent is prohibited from 2026-07-01. Privacy notices must disclose use of personal data to train large language models. (Conn. Gen. Stat. § 42-520 (as amended effective 2026-07-01)) `[VERIFY - The amended wording on processing sensitive data ties it to reasonable necessity as well as consent; the exact consent rule was not resolved from the text read.]`  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Collection limited to what is adequate, relevant and reasonably necessary for the disclosed purposes. (Va. Code § 59.1-578(A)(1))  
  <sub>from 2023-01-01 · P1 · `ARCH-DISSOLVES` · [primary](https://law.lis.virginia.gov/vacode/59.1-578), 2026-11-13</sub>
- [md] `test_type:` **proportionality+necessity** - Collection limited to what is reasonably necessary and proportionate to provide or maintain a specific product or service the consumer requested. Sensitive data has the stricter rule: only where strictly necessary for that product or service. (Md. Code, Com. Law § 14-4707(b)(1)(i), (a)(1))  
  <sub>from 2023-01-01 · [primary](https://mgaleg.maryland.gov/2026RS/Statute_Web/gcl/14-4707.pdf), 2026-11-13</sub>
- [ct] `test_type:` **proportionality+necessity** - The standard changed on 2026-07-01 from 'adequate, relevant and reasonably necessary' to 'reasonably necessary and proportionate'. (Conn. Gen. Stat. § 42-520(a)(1) (as amended effective 2026-07-01))  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>

## A4 - Purpose limitation

- `purpose_binding:` **No processing for purposes incompatible with those disclosed without consent** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. No processing for purposes neither reasonably necessary to nor compatible with the disclosed purposes without consent. (Va. Code § 59.1-578(A)(2))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-578), 2026-11-13</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Consent-escalation form.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- `categories:` **racial-ethnic-origin, religious-beliefs, health, sexual-orientation, genetic, biometric, precise-geolocation** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Also covers citizenship or immigration status and personal data collected from a known child; neither has a slug in the controlled vocabulary. (Va. Code § 59.1-575)  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-575), 2026-11-13</sub>
- [nj] `categories:` **racial-ethnic-origin, religious-beliefs, health, sexual-orientation, genetic, biometric, precise-geolocation, financial-account-credentials** - Financial information is sensitive data.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [ct] `categories:` **racial-ethnic-origin, religious-beliefs, health, disability, sexual-orientation, gender-identity, genetic, biometric, precise-geolocation, crime-victim-status, financial-account-credentials, government-id-numbers** - Amended list. Also covers sex life, citizenship or immigration status, consumer health data, a known child's data, and neural data; none has a vocabulary slug. (Conn. Gen. Stat. § 42-515 (as amended effective 2026-07-01))  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, portability, opt-out-of-sale, adm** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Access, correction, deletion, portability, and opt-out of targeted advertising, sale and significant-effect profiling. `adm` stands for the profiling opt-out; the targeted-advertising opt-out has no slug. (Va. Code § 59.1-577(A))  
  <sub>from 2023-01-01 · `PROCEDURAL` · [primary](https://law.lis.virginia.gov/vacode/59.1-577), 2026-11-13</sub>
- [ia] `rights:` **access, erasure, portability, opt-out-of-sale**  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [ut] `rights:` **access, erasure, portability, opt-out-of-sale** `[VERIFY - the source lists what Utah lacks (profiling opt-out, appeal); absence of a correction right is from general knowledge]`  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [mn] Adds a right to question the result of profiling and receive an explanation; requires a documented privacy program the attorney general can inspect.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [or] Consumers may obtain the specific third parties their data went to. From 2026: no selling of under-16s' data.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- `response_days:` **45** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. 45 days, extendable once by 45 with notice and reasons. Appeals answered within 60 days. (Va. Code § 59.1-577(B)(1))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-577), 2026-11-13</sub>
- [tx] A consumer may opt out of targeted advertising and sale through an authorised agent, including a browser setting, extension or global device setting, which the controller must honour if it can verify identity and authority. (Tex. Bus. & Com. Code § 541.055(e))  
  <sub>from 2023-01-01 · [primary](https://tcss.legis.texas.gov/resources/BC/pdf/BC.541.pdf), 2026-11-13</sub>
- [ct] Two rights added on 2026-07-01: to question the result of profiling and learn the reasons (with correction and re-evaluation for housing decisions), and to obtain the list of third parties to which the controller sold personal data. An opt-out preference signal must be honoured since 2025-01-01. (Conn. Gen. Stat. §§ 42-518, 42-520(e) (as amended effective 2026-07-01))  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>
- [md] Adds a right to the categories of third parties that received the consumer's data. Response within 45 days, one 45-day extension; appeals answered within 60 days. Same as the base otherwise. (Md. Code, Com. Law § 14-4705(b), (e), (f))  
  <sub>from 2023-01-01 · [primary](https://mgaleg.maryland.gov/2026RS/Statute_Web/gcl/14-4705.pdf), 2026-11-13</sub>

## A7 - Retention & erasure

- `deletion_duty:` **on-request** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Deletion is a consumer right exercised on request. (Va. Code § 59.1-577(A)(3))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-577), 2026-11-13</sub>

## A8 - Breach notification

- `clock_model:` **none** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. The chapter has no breach-notification duty; the controller duties in § 59.1-578 were read and the section list checked. Breach notice lives in each state's separate breach statute, which this record does not model. (Va. Code Title 59.1 ch. 53 (sections 575-585))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/title59.1/chapter53/), 2026-11-13</sub>

## A9 - Children

- `age_source:` **statutory** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. A child is a person under 13; processing follows COPPA. A 2026 section adds duties for social media platforms toward minors (§ 59.1-577.1), not folded here. (Va. Code §§ 59.1-575, 59.1-578(A)(5))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-575), 2026-11-13</sub>
- `child_age:` **13** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Child: under 13. (Va. Code § 59.1-575)  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-575), 2026-11-13</sub>
- [md] `child_age:` **18** - No targeted advertising to, and no sale of the data of, a consumer the controller knew or should have known is under 18. (Md. Code, Com. Law § 14-4707(a)(4)-(5))  
  <sub>from 2023-01-01 · [primary](https://mgaleg.maryland.gov/2026RS/Statute_Web/gcl/14-4707.pdf), 2026-11-13</sub>
- [ct] `child_age:` **18** - A minor is a consumer under 18. Controllers that know or wilfully disregard that a user is a minor may not process the minor's data for targeted advertising, sale or certain automated decisions, and owe a duty of reasonable care. From 2026-07-01 the consent rule for targeted advertising and sale also runs to under 18 (was under 16). (Conn. Gen. Stat. §§ 42-529(7), 42-529a, 42-520(a)(7)) `[VERIFY - § 42-529a was read in its pre-July-2026 version; the amended text was beyond the part of the supplement fetched.]`  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>
- [fl] `child_age:` **18** - Children are defined as under 18.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [co] Biometric and minors' rules apply to controllers of any size; a 60-day cure for the minors' rules runs through 2026-12-31.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>

## A10 - Cross-border transfer

- `transfer_model:` **none** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. No cross-border transfer rule appears in the chapter's section list or in the controller duties read. (Va. Code Title 59.1 ch. 53 (sections 575-585))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/title59.1/chapter53/), 2026-11-13</sub>

## A11 - Security safeguards

- `standard:` **principles** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Reasonable administrative, technical and physical security practices appropriate to the volume and nature of the data. (Va. Code § 59.1-578(A)(3))  
  <sub>from 2023-01-01 · P7 · `ARCH-SATISFIES` · [primary](https://law.lis.virginia.gov/vacode/59.1-578), 2026-11-13</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Assessment required for targeted advertising, sale, risky profiling, sensitive data, and other heightened-risk processing. (Va. Code § 59.1-580(A))  
  <sub>from 2023-01-01 · `PROCEDURAL` · [primary](https://law.lis.virginia.gov/vacode/59.1-580), 2026-11-13</sub>
- [ut] `dpia_model:` **none**  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [ia] `dpia_model:` **none**  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
