# Record: Japan - APPI

> **GENERATED** from `taxonomy/data/jp-appi.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `jp-appi` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `appi` | Act on the Protection of Personal Information (個人情報の保護に関する法律), Act No. 57 of 2003 - major amendments 2015 (eff. 2017), 2020 (eff. April 2022), 2021 (renumbering; fully eff. April 2023). Read 2026-11-14 in the Japanese Law Translation text (last version Act No. 37 of 2021) and the Enforcement Rules (current to PPC Rules No. 5 of 2024) | in force 2005-04-01 | 2026-11-14 ([source](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en)) |
| `act-56-2026` | Act No. 56 of 2026, Act Partially Amending the APPI and Other Laws - Cabinet approval 2026-04-07; passed 2026-07-10; promulgated 2026-07-17. Read in the bill text, outline and old-new comparison published by the PPC (supplied by the operator); secondary sources report passage with supplementary resolutions only, and the enacted article numbers match the bill. Staged: penalties and related provisions from 2027-01-17 (Supplementary Provisions Art. 1(iii)); the rest by Cabinet Order within two years | enacted 2026-07-17 · in force by 2028-07-17 | 2026-11-14 ([source](https://www.ppc.go.jp/news/press/2026/260407/)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Cabinet Order fixing the commencement date for the main body of Act No. 56 of 2026 | Supplementary Provisions Art. 1: main body on a date set by Cabinet Order within two years of promulgation (so by 2028-07-17); penalties, public-notice service and related provisions six months after promulgation (2027-01-17). No commencement Cabinet Order reported as of late October 2026 (weak check). | 2026-11-14 ([source](https://nhimg.org/japan-appi-guide)) |
| Cabinet Order / PPC rules under Act No. 56: surcharge calculation, 'reasonable care', low-risk breach designation, statistical-creation rules | Not yet issued per source; calculation method and care standard deferred to Cabinet Order and PPC guidelines | 2026-11-12 ([source](https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated)) |

**Distinctive:** statutory intermediate data categories - pseudonymously processed (仮名加工情報) and anonymously processed (匿名加工情報) information - the clearest statutory recognition of the ARCH-SATISFIES tier among modeled regimes.

**Migration note (2026-11-12):** the prose record cited pre-2022 article numbers for several anchors (17(2), 19, 20, "24-bis") alongside post-2022 ones (26, 33-35). The 2021 amendment renumbered the Act with effect from April 2022. Anchors below use current numbering; each one not confirmed against a source read this session carries a `[VERIFY]` naming the old number. Confirm against the e-Gov text before advisory use.

**Numbering evidence (2026-11-12):** the PPC's own English translation of the 2020 amendment was read and uses the *old* numbers throughout (15 purpose, 16 restriction, 17 acquisition, 19 accuracy/deletion, 20 security, 22-2 leakage report, 23 third-party provision, 24 foreign transfer, 28-30 disclosure/correction/cessation, 35-2 pseudonymized, 36 anonymized). That confirms where the suite's numbers came from. The current numbers are confirmed only by 2026 secondary sources (20, 27, 28, 35, 41, 43, 171) or inferred; a post-2022 primary text was not reachable in that pass.

**Resolved (2026-11-12, later pass):** the current numbers were confirmed against the Japanese Law Translation database (the version reflecting Act No. 37 of 2021): 17(1) purpose, 18(1) restriction, 19 inappropriate use, 20(2) sensitive acquisition, 22 accuracy/deletion, 23 security, 26(1) leakage report, 27(1)-(2) third-party provision and opt-out, 28 foreign transfer, 29 records, 31 personally referable information, 33-35 disclosure/correction/cessation, 39(1) lawsuit after a two-week demand, 41-42 pseudonymized, 43-46 anonymized. Art. 171 (scope of application) is confirmed from the table of contents only; the article carrying the corporate fine lay beyond the text retrieved.

## A0 - Scope & applicability

- `scope:` **Business operators handling personal information (personal information databases)** - A business handling personal information is a person using a personal information database for business; national and local government bodies and incorporated administrative agencies are excluded (they have their own chapter). (APPI Art. 16(2))  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-14</sub>
- `extraterritorial:` **yes** - The Act applies where a business handles, in a foreign country, the personal information of a person in Japan in connection with supplying goods or services to that person. (APPI Art. 171)  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-14</sub>

## A1 - Enforcement

- `authority:` **Personal Information Protection Commission (PPC)** - The Personal Information Protection Commission, established under the Act for Establishment of the Cabinet Office, under the Prime Minister's jurisdiction. (APPI Art. 130)  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-14</sub>
- `penalty_ceiling:` **Criminal: corporations up to JPY 100M (order violations, database misappropriation); individuals up to 1 year or JPY 1M** - Violating a Commission order: up to 1 year or JPY 1M (Art. 178). Providing or misappropriating a database for illegal profit: up to 1 year or JPY 500,000 (Art. 179). Corporations: up to JPY 100M for either (Art. 184). Failing to report or obstructing inspection: JPY 500,000 (Art. 182). (APPI Arts. 178-179, 182, 184) `[VERIFY - Read in the translation current to Act No. 37 of 2021; the later penal-code alignment (imprisonment terms renamed) was not checked.]`  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-14</sub>
- `admin_penalties:` **no** - No administrative fines. The Commission may require reports and inspect (Art. 146), give guidance (Art. 147), recommend, order, and publish a breach of an order (Art. 148); breach of an order is a crime (Art. 178). Surcharges come only with Act No. 56 of 2026, not yet in force. (APPI Arts. 146-148)  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-14</sub>
- `admin_penalties:` **yes** - Surcharge equal to the money or other benefit received for a listed act or for stopping it, calculated by Cabinet Order. Listed acts: providing personal information to a third party expected to use it for illegal acts or unjust discrimination; using it at such a third party's request; third-party provision without the required consent (Art. 27(1)); breaching the statistics-creation limits (Arts. 30-2, 31-3); and acquiring by improper means and then using it (Art. 20(1)). No order where the business took due care throughout, or where 1,000 people or fewer are affected or other low-harm cases set by Cabinet Order. 1.5 times for a repeat within 10 years (Art. 148-5); halved for self-reporting before an investigation (Art. 148-6). (new Arts. 148-3 to 148-17)  
  <sub>**enacted, in force by 2028-07-17** (date not yet fixed) · [primary](https://www.ppc.go.jp/news/press/2026/260407/), 2026-11-14</sub>
- From six months after promulgation: providing or stealing a personal information database for illegal profit or to cause harm, up to 2 years or JPY 1M (Art. 178, was 1 year / JPY 500,000); acquiring personal information by deception, violence, threats, theft, intrusion, wiretapping or unauthorised access, up to 2 years or JPY 1M (new Art. 180); violating a Commission order, up to 1 year or JPY 1M (Art. 181). Corporations: up to JPY 100M for Arts. 178 and 181 (Art. 185). Public officials' file disclosure rises to 3 years / JPY 1.5M (Art. 176). (Arts. 176, 178-181, 185 as amended; Supplementary Provisions Art. 1(iii))  
  <sub>from 2027-01-17 · [primary](https://www.ppc.go.jp/news/press/2026/260407/), 2026-11-14</sub>
- `private_right_of_action:` **yes** - The disclosure, correction and cessation claims are judicially enforceable: the principal may sue once two weeks have passed after making the demand to the operator. (Art. 39(1))  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-12</sub>
- The Commission may also order notice to affected people or publication, may order without a prior recommendation where serious harm is imminent (Art. 148), and may ask the businesses' service providers, and platforms carrying the data, to stop the processing or the flow when an order is ignored, with immunity for complying (Art. 148-2). Processors are barred from handling entrusted data beyond the contracted work (Art. 30-3), and some duties do not apply to processing within a contract in the prescribed form (Art. 58-2). New 'contactable personal-related information' (addresses, phone numbers, e-mail, device identifiers) may not be acquired improperly or used in ways that encourage illegal acts (Arts. 2(8), 31-2). (Arts. 2(8), 30-3, 31-2, 58-2, 148, 148-2 as amended)  
  <sub>**enacted, commencement not fixed** · [primary](https://www.ppc.go.jp/news/press/2026/260407/), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric** - Acquisition needs no consent except for sensitive data (Art. 20(2)); use is bound to the specified purpose, and use beyond it (Art. 18(1)) or provision to a third party (Art. 27(1)) needs prior consent, subject to listed exceptions. (APPI Arts. 18, 20, 27)  
  <sub>from 2005-04-01 · `PROCEDURAL` · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-14</sub>
- `default_posture:` **mixed** - Third-party provision needs prior consent, but a business may instead provide on an opt-out basis after advance notice and a filing with the Commission; sensitive data, wrongfully acquired data and data itself received by opt-out are excluded. (APPI Art. 27(1)-(2))  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-14</sub>
- `sensitive_consent:` **opt-in-explicit** - Prior consent to acquire special care-required personal information; the opt-out route for third-party provision is barred for it. (Art. 20(2))  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-12</sub>
- Consent exceptions widened: for life and public-health purposes where there is good reason not to seek consent (not only where it is difficult), and for cases set by PPC rules where processing is clearly necessary for a contract or clearly not against the person's will. A statistics-creation exception lets publicly available sensitive data be acquired, and personal or related information be provided, without consent, under a published description, a written agreement, use limited to that description and a ban on onward provision. Opt-out provision now requires checking the recipient's purpose in advance, with a record; the recipient must not lie. (Arts. 18(3)(ii),(iii),(vii), 20(2), 27(1),(7)-(8), 29(1), 30-2, 31-3 as amended)  
  <sub>**enacted, in force by 2028-07-17** (date not yet fixed) · [primary](https://www.ppc.go.jp/news/press/2026/260407/), 2026-11-14</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Purpose-bounded: specify the purpose of use and do not handle personal information beyond the scope necessary to achieve it. (Arts. 17(1), 18(1))  
  <sub>from 2005-04-01 · P1 · `ARCH-DISSOLVES` · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-12</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Specify the purpose as far as possible; handle only within it unless the person consents; changes must stay reasonably related** - Specify the utilization purpose as far as possible; a change must stay within what is reasonably related; handling beyond the purpose needs prior consent; the purpose must be notified or published on acquisition. (APPI Arts. 17, 18(1), 21)  
  <sub>from 2005-04-01 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` when purpose-binding is enforced by separation · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-14</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Sensitive (special care-required) personal information may not be acquired without prior consent, subject to listed exceptions, and may not be provided to third parties by opt-out. (APPI Arts. 2(3), 20(2), 27(2))  
  <sub>from 2005-04-01 · `ARCH-DISSOLVES` when provable-not-disclosable · `PROCEDURAL` · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-14</sub>
- `categories:` **racial-ethnic-origin, creed, social-status, medical-history, criminal-data, crime-victim-status, disability, health-examination-results** - The Act lists race, creed, social status, medical history, criminal record and the fact of having suffered damage by a crime. The Cabinet Order adds disabilities, the results of medical check-ups, medical guidance or treatment given on that basis, and having been subject to criminal or juvenile-protection procedures. Read in the government's English translations (Act as last amended by Act No. 37 of 2021; Order as amended by Cabinet Order No. 19 of 2025). (APPI Art. 2(3); Cabinet Order Art. 2)  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-14</sub>
- New category 'specified biometric personal information' (identifiers from physical characteristics obtainable without special technology, where collection may go unnoticed) - a distinct regime, not an addition to 要配慮個人情報: advance notice of purpose and characteristic (Art. 21-2(1)), suspension-of-use on request without unlawful processing (Art. 35(7)), opt-out provision prohibited (Art. 27(2)). (Arts. 16(5), 21-2, 27(2), 35(7)-(8) as amended)  
  <sub>**enacted, in force by 2028-07-17** (date not yet fixed) · `ARCH-DISSOLVES` when matching is on-device and no template leaves it · `PROCEDURAL` · [primary](https://www.ppc.go.jp/news/press/2026/260407/), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure** - Disclosure, correction, and cessation of use / erasure / cessation of third-party provision; the last group is conditional (e.g. a prior APPI violation). (Arts. 33-35)  
  <sub>from 2005-04-01 · `PROCEDURAL` · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-12</sub>
- `response_days:` **none** - No fixed period: the operator must respond 'without delay'. The only fixed period is the two-week wait before the principal may sue. (Art. 33(2))  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-12</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Keep personal data accurate within the scope necessary for the purpose and delete it without delay when no longer required. (Art. 22)  
  <sub>from 2005-04-01 · P4 · `ARCH-SATISFIES` · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-12</sub>
- Statutory intermediate categories: pseudonymously processed information (仮名加工情報, Art. 41) - internal use under lighter obligations; anonymously processed information (匿名加工情報, Art. 43) - outside core obligations. A statutory reward ladder for the suite's remediation vocabulary (TOKENIZE -> 仮名加工; AGGREGATE/anonymize -> 匿名加工). (Arts. 2(5), 2(6), 41, 43)  
  <sub>from 2022-04-01 · P6/P7 · `ARCH-SATISFIES` · [secondary](https://dcmpx.remotevs.com/jp/go/ppc/www/SL/files/pdf/Supplementary_Rules_en.pdf), 2026-11-12</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - Report leaks, losses or damage in the four prescribed classes to the Commission promptly on becoming aware (preliminary report), and complete the report within 30 days, or 60 days for leaks from acts possibly done for wrongful purposes. Notify affected persons promptly. (APPI Art. 26; Enforcement Rules Arts. 7, 8, 10)  
  <sub>from 2022-04-01 · `PROCEDURAL` · [primary](https://www.japaneselawtranslation.go.jp/ja/laws/view/5226/en), 2026-11-14</sub>
- `authority_deadline_hours:` **720** - The complete report is due within 30 days of becoming aware (720 hours); 60 days where the leak may have come from an act done for wrongful purposes. A preliminary report is due promptly, with no fixed number of hours. (Enforcement Rules Art. 8(1)-(2))  
  <sub>from 2022-04-01 · [primary](https://www.japaneselawtranslation.go.jp/ja/laws/view/5226/en), 2026-11-14</sub>
- `threshold:` **Four classes: sensitive data (unless strongly encrypted); possible property damage; possible wrongful-purpose act; more than 1,000 people** - Sensitive personal information leaked, lost or damaged (unless advanced encryption or similar measures were taken); leaks that could cause property damage if misused; leaks from an act possibly done for wrongful purposes against the business; leaks involving more than 1,000 identifiable people. Actual or possible. (Enforcement Rules Art. 7)  
  <sub>from 2022-04-01 · [primary](https://www.japaneselawtranslation.go.jp/ja/laws/view/5226/en), 2026-11-14</sub>
- `threshold_kind:` **risk-or-scale** - Three harm or risk classes plus a headcount limb (more than 1,000 people) as an alternative, so the clock reaches serious breaches whatever their size. (Enforcement Rules Art. 7)  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/ja/laws/view/5226/en), 2026-11-14</sub>
- Individual notice may be replaced by alternative protective measures not only where notice is difficult but also where PPC rules designate cases in which skipping it is unlikely to harm the person's rights. (Art. 26(2) as amended)  
  <sub>**enacted, in force by 2028-07-17** (date not yet fixed) · [primary](https://www.ppc.go.jp/news/press/2026/260407/), 2026-11-14</sub>
- `clock_start:` **awareness** - Both reports count from when the business becomes aware of the situation; for a company, from when any of its departments knows (PPC guideline 3-5-3-3). (Enforcement Rules Art. 8(1)-(2); PPC Guidelines (General Rules) 3-5-3-3)  
  <sub>from 2022-04-01 · [primary](https://www.ppc.go.jp/personalinfo/legal/guidelines_tsusoku/), 2026-12-13</sub>
- `stage preliminary -> authority` (trigger + **72 h**) - Preliminary report (sokuho) 'promptly'. The statute sets no number; the PPC's guideline gives roughly 3 to 5 days from becoming aware as the yardstick, case by case. 72 hours is the early end of that range: guidance, not statute. (Enforcement Rules Art. 8(1); PPC Guidelines (General Rules) 3-5-3-3)  
  <sub>from 2022-04-01 · [primary](https://www.ppc.go.jp/personalinfo/legal/guidelines_tsusoku/), 2026-12-13</sub>
- `stage notification -> authority` (trigger + **720 h**) - Complete report (kakuho) within 30 days of becoming aware; 60 days where the leak may have come from an act done for wrongful purposes. (Enforcement Rules Art. 8(2))  
  <sub>from 2022-04-01 · [primary](https://www.japaneselawtranslation.go.jp/ja/laws/view/5226/en), 2026-11-14</sub>

## A9 - Children

- `age_source:` **none** - The Act as in force has no age rule; the 2026 amendment inserts the first ones. (Act No. 56 of 2026, Art. 1 (inserting Arts. 35(9), 40-2, 58-3))  
  <sub>from 2005-04-01 · [primary](https://www.ppc.go.jp/news/press/2026/260407/), 2026-11-14</sub>
- `age_source:` **statutory** - The age rule is in the statute. (new Art. 40-2)  
  <sub>**enacted, in force by 2028-07-17** (date not yet fixed) · [primary](https://www.ppc.go.jp/news/press/2026/260407/), 2026-11-14</sub>
- `child_age:` **16** - Under 16: the legal representative takes the person's place for consent and notices (Art. 40-2); the child may demand suspension of use or of third-party provision without the usual preconditions, subject to exceptions (Art. 35(9)-(10)); businesses must strive to put the best interests of minors first, and legal representatives must do so when consenting or making requests (Art. 58-3). (new Arts. 35(9)-(10), 40-2, 58-3)  
  <sub>**enacted, in force by 2028-07-17** (date not yet fixed) · `PROCEDURAL` · `ARCH-SATISFIES` when age is proven as a predicate without collecting a birthdate · [primary](https://www.ppc.go.jp/news/press/2026/260407/), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Transfer abroad needs consent with prescribed information, a recipient in a country the Commission recognises, or a recipient with a system for equivalent measures: ensured by an appropriate and reasonable method, or certified under an international framework. The exporter must monitor that system and give the person information about it on request. (APPI Art. 28; Enforcement Rules Arts. 16, 18)  
  <sub>from 2005-04-01 · `PROCEDURAL` · `ARCH-DISSOLVES` when data is 匿名加工情報 before export · [primary](https://www.japaneselawtranslation.go.jp/ja/laws/view/5226/en), 2026-11-14</sub>

## A11 - Security safeguards

- `standard:` **principles** - Necessary and appropriate action to prevent leakage, loss or damage and otherwise securely manage personal data. (Art. 23)  
  <sub>from 2005-04-01 · P7 · `ARCH-SATISFIES` · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-12</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** - The Act sets no impact-assessment duty for businesses; the only assessment it mentions is the My Number Act's specific personal information protection assessment. (APPI Art. 132(v)) `[VERIFY - Absence checked in the table of contents and the second half of the translation, not article by article.]`  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-14</sub>
