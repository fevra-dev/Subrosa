# Record: Australia - Privacy Act 1988 + APPs

> **GENERATED** from `taxonomy/data/au-apps.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `au-apps` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `au-apps` | Privacy Act 1988 (Cth), Compilation No. 104 (4 June 2026), with the Australian Privacy Principles (Sch. 1) and the statutory tort (Sch. 2) - Read on the Federal Register of Legislation. The Privacy and Other Legislation Amendment Act 2024 (No. 128, 2024; assented 10 December 2024) is in the compilation except Sch. 1 Pt 15 (APP 1.7-1.9, from 2026-12-10), read in the Act as made. | in force 2014-03-12 | 2026-11-14 ([source](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Children's Online Privacy Code | Must be developed and registered within 24 months of the 2024 amendment's assent on 10 December 2024 (s. 26GC(10)). An exposure draft was published 2026-03-31 (reported in a secondary source); not yet registered as of the compilation read. | 2026-11-14 ([source](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html)) |
| Second tranche of Privacy Act reforms (small-business exemption, fair-and-reasonable test) | Not checked in this pass | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |

**Distinctive:** the only modeled regime that statutorily mandates *offering* anonymity (APP 2) — see A2 and the arch roll-up.

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. On 2026-11-14 the Act was read on the Federal Register of Legislation (Compilation No. 104) and every axis note rewritten from it; the migrated prose and its `[UNVERIFIED]` markers are in git history.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - The Act extends to acts and practices outside Australia by an organisation or small business operator with an Australian link, which includes any entity that carries on business in Australia. (Privacy Act 1988 s. 5B(1A)-(3))  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `scope:` **APP entities: agencies and organisations; small businesses (annual turnover AUD 3M or less) generally exempt** - APP entities are agencies and organisations; a small business operator, with annual turnover of AUD 3,000,000 or less in the previous financial year, is not an organisation. Read in Compilation No. 104 (4 June 2026). (Privacy Act 1988 ss. 6C, 6D)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- Applies to APP entities, meaning agencies and organisations; a small business operator (annual turnover AUD 3M or less) is not an organisation unless an exception brings it back in. Reaches acts and practices abroad by an entity with an Australian link, which includes any that carries on business in Australia. (Privacy Act 1988 ss. 5B, 6C, 6D)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - A statutory tort: an individual may sue for an intentional or reckless serious invasion of privacy, by intrusion on seclusion or misuse of information, without proof of damage. Non-economic and exemplary damages are capped at the greater of AUD 478,550 or the defamation cap. It is not a general right to sue for APP breaches. (Privacy Act 1988 Sch. 2)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `authority:` **Office of the Australian Information Commissioner (OAIC)** - The Commissioner is the Information Commissioner under the Australian Information Commissioner Act 2010, who heads the OAIC. (Privacy Act 1988 s. 6(1) 'Commissioner')  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `penalty_ceiling:` **AUD 50M, or 3x the benefit obtained, or 30% of adjusted turnover, for serious or repeated interferences** - Serious interference with privacy: for a body corporate the greatest of AUD 50 million, three times the benefit obtained, or 30% of adjusted turnover; up to AUD 2.5 million for an individual. Lower tiers of 2,000 and 200 penalty units apply to other interferences and to listed APP breaches. (Privacy Act 1988 ss. 13G, 13H, 13K)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- The Commissioner investigates and makes determinations (Part V) and has monitoring, investigation, civil penalty, infringement notice, compliance notice and enforceable undertaking powers (Part VIB). Penalty tiers sit at ss. 13G, 13H and 13K; the statutory tort for serious invasions of privacy is in Schedule 2. (Privacy Act 1988 Pts V, VIB; ss. 13G-13K; Sch. 2)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **principles-based** - No list of legal bases and no general consent requirement: an organisation may collect personal information that is reasonably necessary for its functions or activities, by lawful and fair means, and may use it for that primary purpose. Another purpose needs consent or an exception; sensitive information needs consent. Previously recorded as consent-centric. (APP 3.2, 3.3, 3.5, 6.1)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `default_posture:` **mixed** - Ordinary collection needs no consent; sensitive information does; direct marketing is allowed with an opt-out the organisation must offer. (APP 3.2-3.3, 7)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `sensitive_consent:` **opt-in-explicit** - An APP entity may collect sensitive information only if the individual consents and the collection is reasonably necessary, subject to listed exceptions such as collection required or authorised by law. (APP 3.3-3.4)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- Individuals must have the option of not identifying themselves, or of using a pseudonym, unless the law or a court requires identification or dealing with unidentified individuals is impracticable. Consent may be express or implied. (APP 2.1-2.2; Privacy Act 1988 s. 6(1) 'consent')  
  <sub>from 2014-03-12 · P1/P2/P5 · `PROCEDURAL` · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - An organisation may collect personal information only where it is reasonably necessary for one or more of its functions or activities, and only by lawful and fair means. (APP 3.2, 3.5)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- Collect only what is reasonably necessary for the entity's functions or activities, by lawful and fair means. (APP 3.2, 3.5)  
  <sub>from 2014-03-12 · P1 · `ARCH-DISSOLVES` · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Use or disclose only for the primary purpose of collection, or a secondary purpose with consent or an exception** - Information collected for a primary purpose may not be used or disclosed for another purpose unless the individual consents or a listed exception applies, such as a related purpose the individual would reasonably expect. (APP 6.1-6.2)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- Primary-purpose rule: use or disclosure for a secondary purpose needs consent or an APP 6.2 exception, such as a related purpose the individual would reasonably expect. (APP 6.1-6.2)  
  <sub>from 2014-03-12 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Sensitive information may be collected only with consent and where reasonably necessary, unless a listed exception applies. (APP 3.3-3.4)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `categories:` **racial-ethnic-origin, political-opinions, religious-beliefs, creed, trade-union-membership, sexual-orientation, criminal-data, health, genetic, biometric** - Racial or ethnic origin; political opinions; membership of a political association; religious beliefs or affiliations; philosophical beliefs; membership of a professional or trade association or trade union; sexual orientation or practices; criminal record; health information; genetic information; biometric information used for automated verification or identification, and biometric templates. (Privacy Act 1988 s. 6(1) 'sensitive information')  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- The s. 6(1) list goes beyond the GDPR's in places: philosophical beliefs, membership of a professional or trade association, criminal record and biometric templates. Consent is required on top of the necessity test. (Privacy Act 1988 s. 6(1); APP 3.3)  
  <sub>from 2014-03-12 · `ARCH-DISSOLVES` · `PROCEDURAL` · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification** - Access to one's personal information (APP 12) and correction of it (APP 13). There is no erasure, portability or objection right; an individual may opt out of direct marketing (APP 7). (APP 7, 12, 13)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- `response_days:` **30** - An agency must respond to an access request within 30 days; an organisation must respond within a reasonable period. (APP 12.4) `[VERIFY - The 30-day figure binds agencies. For organisations the principle says only 'a reasonable period'; 30 days is the regulator's guidance.]`  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- Access (APP 12) and correction (APP 13); no erasure, portability or objection right. Agencies answer access requests within 30 days, organisations within a reasonable period. (APP 12, 13)  
  <sub>from 2014-03-12 · `PROCEDURAL` · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- From 10 December 2026, an entity that arranges for a computer program to make, or to do something substantially and directly related to making, a decision that could reasonably be expected to significantly affect an individual's rights or interests, using their personal information, must say in its privacy policy what kinds of personal information and decisions are involved. Applies to decisions made after that date, whenever the program was set up. (APP 1.7-1.9, inserted by Privacy and Other Legislation Amendment Act 2024 Sch. 1 Pt 15 (application: item 89))  
  <sub>from 2026-12-10 · [primary](https://legislation.gov.au/C2024A00128/asmade/2024-12-10/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - An entity must take reasonable steps to destroy or de-identify personal information it no longer needs for a permitted purpose. (APP 11.2)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- Take reasonable steps to destroy or de-identify personal information no longer needed for any permitted purpose. (APP 11.2)  
  <sub>from 2014-03-12 · P4 · `ARCH-SATISFIES` · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>

## A8 - Breach notification

- `clock_model:` **promptness-standard** - An entity that suspects an eligible data breach must take reasonable steps to finish assessing it within 30 days; once it believes one has occurred, it gives the Commissioner a statement as soon as practicable, then notifies individuals as soon as practicable. No hour count. (Privacy Act 1988 ss. 26WH(2), 26WK(2), 26WL(3))  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- An eligible data breach is unauthorised access, disclosure or loss that a reasonable person would conclude is likely to result in serious harm. Notice goes to every affected individual, or to those at risk, or, where neither is practicable, by publishing the statement on the entity's website. Part IIIC binds APP entities that must comply with APP 11.1, credit reporting bodies, credit providers and file number recipients. (Privacy Act 1988 ss. 26WE, 26WL(2))  
  <sub>from 2014-03-12 · `PROCEDURAL` · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>

## A9 - Children

- `age_source:` **guidance** - The Act sets no age of consent; the age comes from the regulator's guidance. (OAIC, Children and young people (guidance))  
  <sub>from 2014-03-12 · [primary](https://www.oaic.gov.au/privacy/your-privacy-rights/children-and-young-people), 2026-11-14</sub>
- `child_age:` **15** - Capacity is decided case by case; where that is not practical, an entity may assume an individual over the age of 15 has capacity, unless unsure. The Act defines a child as under 18 but sets no consent age. (OAIC, Children and young people (guidance); Privacy Act 1988 s. 6(1) 'child') `[VERIFY - The guidance says 'over the age of 15'; whether 15 itself counts is not settled on that page. A registered Children's Online Privacy Code would set the rule for the services it binds.]`  
  <sub>from 2014-03-12 · [primary](https://www.oaic.gov.au/privacy/your-privacy-rights/children-and-young-people), 2026-11-14</sub>
- The Commissioner must develop and register a Children's Online Privacy Code within 24 months of the 2024 amendment's Royal Assent (10 December 2024). It binds social media, relevant electronic and designated internet services likely to be accessed by children, and any entities the code names. Section 26GC sets no age of consent itself. (Privacy Act 1988 s. 26GC(5), (10))  
  <sub>from 2014-03-12 · `PROCEDURAL` · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **accountability** - Before disclosing to an overseas recipient an entity must take reasonable steps to ensure the recipient does not breach the APPs, and the recipient's acts are treated as the entity's own. (APP 8.1; Privacy Act 1988 s. 16C)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- Before disclosing overseas, take reasonable steps so the recipient does not breach the APPs; the entity stays accountable for the recipient's acts. Not required where the entity reasonably believes the recipient is bound by a substantially similar law or binding scheme the individual can enforce, or where the individual consents after being told APP 8.1 will not apply. (APP 8.1-8.2(b); Privacy Act 1988 s. 16C)  
  <sub>from 2014-03-12 · `PROCEDURAL` · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>

## A11 - Security safeguards

- `standard:` **principles** - Reasonable steps to protect information from misuse, interference, loss and unauthorised access, modification or disclosure; such steps include technical and organisational measures. (APP 11.1, 11.3)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- Reasonable steps to protect personal information from misuse, interference and loss, and from unauthorised access, modification or disclosure, including technical and organisational measures. (APP 11.1, 11.3)  
  <sub>from 2014-03-12 · P7 · `ARCH-SATISFIES` · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** - No assessment duty for organisations. The Commissioner may direct an agency to give a privacy impact assessment, and the Act calls for a review of whether that power should extend to organisations. (Privacy Act 1988 s. 33D(1), (7))  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
- Agencies only: the Commissioner's s. 33D direction. Organisations carry no statutory privacy impact assessment. (Privacy Act 1988 s. 33D)  
  <sub>from 2014-03-12 · [primary](https://www.legislation.gov.au/C2004A03712/2026-06-04/2026-06-04/text/original/epub/OEBPS/document_1/document_1.html), 2026-11-14</sub>
