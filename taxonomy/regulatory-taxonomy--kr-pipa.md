# Record: South Korea - PIPA

> **GENERATED** from `taxonomy/data/kr-pipa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `kr-pipa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-14 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `kr-pipa` | Personal Information Protection Act (개인정보 보호법), Act No. 11990 (2011); substantially amended 2023 (Act No. 19234) | in force 2011-09-30 | 2026-11-14 ([source](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740)) |
| `kr-act-21910` | PIPA amendment, Act No. 21910 (AI-development special provisions, Arts. 28-12 to 28-14) - Promulgation date and number from the Ministry of Government Legislation bill record (plenary 2026-08-20, unamended). Commencement six months after promulgation per a law-firm briefing; the date is derived, not read in the text. | enacted 2026-09-08 · in force 2027-03-08 | 2026-11-14 ([source](https://opinion.lawmaking.go.kr/gcom/nsmLmSts/out/2220246/detailRP)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| PIPA amendments of 2026: Act No. 21445 (surcharges, in force 2026-09-11) and Act No. 21910 (AI-development special provisions) | Act No. 21445 folded into A1.penalty_ceiling (10% tier, flagged pending the official text). Act No. 21910, promulgated 2026-09-08, added as instrument kr-act-21910 with an A2 note. Further bills pending in November 2026 (investigation obstruction; a victims' fund) are not law. law.go.kr was under maintenance 2026-11-13 21:00 to 11-14 21:00 KST; retry for the official text of both Acts. | 2026-11-14 ([source](https://opinion.lawmaking.go.kr/gcom/nsmLmSts/out/2220246/detailRP)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - No express territorial clause; the Act reaches foreign controllers serving people in Korea through the domestic-agent duty for controllers without an address or place of business in Korea that meet Decree thresholds, and the transfer rules. (Arts. 28-8, 31-2)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- `scope:` **Personal information controllers, public and private, processing personal information of living individuals; foreign controllers above Decree thresholds appoint a domestic agent** (Arts. 2, 31-2)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- Applies to all personal information controllers; pseudonymised information may be used without consent for statistics, research and public-interest archiving, with re-identification prohibited. (Arts. 2, 28-2 to 28-7, 31-2)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - Damages claim with the burden on the controller to prove no intent or negligence; a court may award up to five times the damage for loss, theft or leakage; statutory damages up to KRW 3 million without proof of actual loss. (PIPA Arts. 39, 39-2)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=75275), 2026-11-14</sub>
- `authority:` **Personal Information Protection Commission (PIPC)** (Arts. 7-7-9)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- `penalty_ceiling:` **Surcharge up to 3% of total sales (KRW 2bn where none); from 2026-09-11 up to 10% (KRW 5bn where none) for serious or repeated violations; criminal up to 10 years or KRW 100M; administrative fines up to KRW 50M** - Base surcharge on total sales minus sales unrelated to the violation (Art. 64-2(1)); criminal penalties up to 10 years or KRW 100M (Art. 70) and administrative fines up to KRW 50M (Art. 75). The 10% tier (Art. 64-2(2), Act No. 21445) covers intentional or grossly negligent repeat violations within three years, incidents harming 10 million or more people, and renewed leaks after an ignored corrective order; reductions of up to 40% each for prevention investment and swift response. (Arts. 64-2, 70, 75) `[VERIFY - The 3% tier and criminal and administrative maxima are read in the KLRI translation (Act No. 20897). The 10% tier (Art. 64-2(2), KRW 5bn where there are no sales; in force 2026-09-11) is read in a wiki reproduction of Act No. 21445, two law-firm briefings and a Law Times article that agree. On 2026-11-15 law.go.kr was back up, but its page loads the article text by script, so the official wording could not be read here; KLRI has not yet published the amended text.]`  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- PIPC enforces (Art. 7). Penalties: see the typed A1 cells. Private right of action: yes, damages with a reversed burden, up to five times actual loss for leaks, and statutory damages up to KRW 3 million (Arts. 39, 39-2); collective mediation and NGO injunction suits (Arts. 49, 51). (Arts. 7, 39, 39-2, 49, 51)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- A 2026 amendment, mostly effective 2026-09-11, is reported to allow surcharges of up to 10% of total revenue in serious or repeated cases. The 3% figure in this record predates it.  
  <sub>from 2011-09-30 · [secondary](https://www.complyjet.com/blog/data-privacy-laws-by-country), 2026-11-12</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases** - Seven bases (Art. 15(1)): consent; statute or legal obligation; public-institution duties; contract with, or steps requested by, the data subject; urgent protection of life, body or property; legitimate interests that clearly outweigh the data subject's rights, within reasonable limits; urgent public safety or health. Corrects 'consent-centric'. (Art. 15(1))  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- `default_posture:` **opt-in** - Consent requests must make each item distinctly recognisable; non-consent processing must be disclosed separately; services may not be refused for declining optional consents. (Arts. 15(1), 22)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- `sensitive_consent:` **opt-in-explicit** - Separate consent, or a statute that requires or permits the processing; Art. 29 safety measures apply, and the controller must warn of disclosure risks before providing goods or services. (Art. 23(1)-(3))  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- Enumerated bases including legitimate interests that clearly outweigh the data subject's rights (Art. 15(1)(6)); compatible further use without consent within a reasonably related scope (Arts. 15(3), 17(4)); separate consent for sensitive data (Art. 23). (Arts. 15, 17, 23)  
  <sub>from 2011-09-30 · P6 · `PROCEDURAL` · `ARCH-SATISFIES` · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- From 2027-03-08: lawfully collected personal information may be used beyond its original purpose to develop AI where anonymisation or pseudonymisation cannot do the job, safeguards meet the Presidential Decree standard, the purpose serves public, data-subject, third-party or social interests, the risk of undue harm is remarkably low, and the PIPC has deliberated and approved, possibly with conditions. A risk-factor assessment may be required first for cases involving sensitive data or unique identifiers; the PIPC publishes approvals and assessment summaries; the use must appear in the privacy policy. The PIPC supervises periodically and may restrict all processing where approval was obtained by fraud or conditions are breached. (PIPA Arts. 28-12 to 28-14 (Act No. 21910))  
  <sub>from 2027-03-08 · [secondary](https://www.lawtimes.co.kr/news/articleView.html?idxno=225424), 2026-11-14</sub>

## A3 - Collection limitation

- `test_type:` **minimum-necessary** - Collect only the minimum necessary for the purpose, with the controller bearing the burden of proving it; no refusal of service for declining excess collection; process anonymously or pseudonymously where the purpose allows. (Arts. 3(1), (7), 16(1), (3))  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- Minimum-necessary with a reversed burden of proof (Art. 16(1)) and an anonymity-first principle (Art. 3(7)). (Arts. 3, 16)  
  <sub>from 2011-09-30 · P1/P5 · `ARCH-DISSOLVES` · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Clear purpose specification; collection bound to it** - Explicit purposes, collection limited to them (Art. 3(1)-(2)); use or provision within a scope reasonably related to the original purpose is allowed without consent under Decree factors such as foreseeability and safeguards (Arts. 15(3), 17(4)). (Arts. 3(1)-(2), 15(3), 17(4))  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- Purpose specification with a compatible-use valve (Art. 15(3)). (Arts. 3, 15(3))  
  <sub>from 2011-09-30 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** (Art. 23(1))  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- `categories:` **creed, religious-beliefs, trade-union-membership, political-opinions, health, genetic, criminal-data, biometric** - Ideology and belief, trade union or political party membership, political views, health and sex life, and other information the Decree specifies (genetic data, criminal records, biometric data for identification, race or ethnicity). (Art. 23(1); Enforcement Decree Art. 18) `[VERIFY - The Decree-specified categories (genetic, criminal, biometric, race or ethnicity) were not read in the Decree itself.]`  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- Prohibitive list unless separate consent or statute (Art. 23); unique identifiers and resident registration numbers restricted and encrypted (Arts. 24, 24-2). (Arts. 23-24-2)  
  <sub>from 2011-09-30 · `ARCH-DISSOLVES` · `ARCH-SATISFIES` · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- Sensitive information, including ideology, belief, and trade union or political party membership, may not be processed without separate consent or a statutory basis; unique identifiers are restricted in the same way. (PIPA Arts. 23(1), 24(1))  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, portability, adm** - Access (Art. 35); transmission of one's data to oneself or to a designated institution or controller (Art. 35-2); correction or erasure (Art. 36); suspension of processing and withdrawal of consent (Art. 37); refusal of, and explanation for, fully automated decisions (Art. 37-2). A legal representative acts for a child under 14 (Art. 38). Read in the KLRI translation of the version that includes the 2026-03-10 amendment; these articles carry no 2026 changes. (PIPA Arts. 4, 35-38)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=75275), 2026-11-14</sub>
- `response_days:` **10** - Access, suspension of processing and automated-decision requests: within 10 days. The Act itself only says 'within the period prescribed by Presidential Decree' (Art. 35) and 'without delay' (Art. 36); the number sits in the Enforcement Decree. (PIPA Art. 35(3); Enforcement Decree Arts. 41, 43, 44) `[VERIFY - The 10-day period (Enforcement Decree Art. 41(4): the period is 10 days) is read in a wiki reproduction of the Decree and a legal wiki; the Ministry of Government Legislation interpretation of 2026-05-26 quotes Art. 41(1)-(2) but not (4). law.go.kr was under maintenance on 2026-11-13/14.]`  
  <sub>from 2011-09-30 · [primary](https://www.nepla.ai/wiki/it-정보-방송통신/개인정보-위치정보-신용정보/-일문일답-정보주체가-자기-정보에-대한-열람-요청을-하면-반드시-열람시켜줘야-할까-0o4866l5q8el), 2026-11-14</sub>
- Access (Art. 35), portability of data provided by consent or contract and computer-processed, not controller-derived (Art. 35-2), correction and unrecoverable erasure (Art. 36), suspension and withdrawal of consent (Art. 37), objection to and explanation of fully automated decisions with significant effects, with human re-review (Art. 37-2). Responses within 10 days under the Decree. (Arts. 35-37-2)  
  <sub>from 2011-09-30 · `PROCEDURAL` · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Destroy without delay once the retention period expires or the purpose is achieved, unless another statute requires retention; destruction must prevent recovery, and retained data is stored separately. (Arts. 21(1)-(3), 36)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- Self-executing destruction with an anti-recovery requirement (Art. 21(2)) - the strongest statutory fit for crypto-erasure among the regimes covered. (Art. 21)  
  <sub>from 2011-09-30 · P4 · `ARCH-SATISFIES` · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - Notify data subjects in writing within 72 hours of learning of a leak, staged if details are unconfirmed, with deferral only for urgent containment or force majeure; from 2026-09-10, also within 72 hours of learning facts that make a leak reasonably likely (possible-leak notice), followed by confirmation or correction. Report to the PIPC or KISA within 72 hours where a trigger applies. (PIPA Art. 34; Enforcement Decree Arts. 39, 39-3, 40)  
  <sub>from 2011-09-30 · [primary](https://law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=67073), 2026-11-14</sub>
- `authority_deadline_hours:` **72** - Report to the PIPC or KISA within 72 hours of learning of the leak; immediately after force majeure ends; no report needed where the data was retrieved or deleted and the risk became markedly low. (Enforcement Decree Art. 40(1)-(3))  
  <sub>from 2011-09-30 · [primary](https://law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=67073), 2026-11-14</sub>
- `clock_start:` **awareness** - From learning of the leak. (Enforcement Decree Art. 40(1)-(3))  
  <sub>from 2011-09-30 · [primary](https://law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=67073), 2026-11-14</sub>
- `stage notification -> individuals` (trigger + **72 h**) - Affected people, in writing, within 72 hours of learning of a leak, staged if details are unconfirmed; deferral only for urgent containment or force majeure. (PIPA Art. 34; Enforcement Decree Arts. 39, 39-3, 40)  
  <sub>from 2011-09-30 · [primary](https://law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=67073), 2026-11-14</sub>
- 72-hour clocks to individuals and, on triggers, the PIPC or KISA; possible-leak notices since 2026-09-10. The older 'without delay / 5-day guidance' reading in this note is superseded. (Enforcement Decree Arts. 39-40)  
  <sub>from 2011-09-30 · `PROCEDURAL` · [primary](https://law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=67073), 2026-11-14</sub>
- The Act requires notice to data subjects and a report to the Commission 'without delay'; the 72-hour figures are in the Enforcement Decree, which was not read. (PIPA Art. 34(1), (3))  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- `threshold:` **Authority: 1,000+ data subjects, sensitive or unique identifiers, or external unlawful access; individuals: every leak** - Authority report where 1,000 or more data subjects are affected, sensitive or unique identifying information leaked, or the leak came from unlawful external access to systems or staff devices. Individual notice: every leak. From 2026-09-11 forgery, alteration and damage (for example ransomware encryption) are covered too. (Enforcement Decree Art. 40(1); PIPA Art. 34)  
  <sub>from 2011-09-30 · [primary](https://law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=67073), 2026-11-14</sub>
- `threshold_kind:` **risk-or-scale** - A harm or risk test with a headcount limb among the alternatives, so the clock reaches serious breaches whatever their size. (Enforcement Decree Art. 40(1); PIPA Art. 34)  
  <sub>from 2011-09-30 · [primary](https://law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=67073), 2026-11-14</sub>

## A9 - Children

- `age_source:` **statutory** (Art. 22-2)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- `child_age:` **14** - Where consent is needed to process the data of a child under 14, it must come from the legal representative, and the controller must confirm it. (PIPA Art. 22-2(1))  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- Under 14: legal-representative consent, confirmed by the controller; only the minimum needed to obtain that consent may be collected from the child; child-friendly notices. (Art. 22-2)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Transfers abroad need separate consent or another listed exception (treaty, contract necessity with disclosure, certification, or PIPC recognition of equivalent protection); the PIPC may order suspension, with a 7-day objection window; onward transfers bound too. (Arts. 28-8 to 28-11)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- Exception-based regime with suspension orders; see the typed A10 cell. (Arts. 28-8 to 28-11)  
  <sub>from 2011-09-30 · `PROCEDURAL` · `ARCH-DISSOLVES` · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- Cross-border transfers are barred unless an exception applies: separate consent, treaty, contract necessity with disclosure, certification, or recognition of an equivalent level of protection. (PIPA Art. 28-8(1))  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>

## A11 - Security safeguards

- `standard:` **principles** (Arts. 3(6), 29)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- Technical, managerial and physical measures against loss, theft, leakage, forgery, alteration or damage (Art. 29); separate storage and encryption for sensitive data and unique identifiers (Arts. 23-24-2); access limited to the minimum staff (Art. 28). ISMS-P certification becomes mandatory for designated controllers from 2027-07-01. (Arts. 23-24-2, 28, 29, 32-2)  
  <sub>from 2011-09-30 · P6/P7 · `ARCH-SATISFIES` · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** (Art. 33)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- PIAs mandatory for public institutions' risky personal-information files, results sent to the PIPC; private controllers must endeavour to conduct them. (Art. 33)  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
- The Act requires privacy impact assessments of public institutions for risky personal information files, with results sent to the Commission; other controllers need only endeavour to conduct one. The value 'none' describes the private sector. (PIPA Art. 33(1), (11))  
  <sub>from 2011-09-30 · [primary](https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=71740), 2026-11-14</sub>
