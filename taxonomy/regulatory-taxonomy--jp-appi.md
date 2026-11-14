# Record: Japan - APPI

> **GENERATED** from `taxonomy/data/jp-appi.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `jp-appi` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `appi` | Act on the Protection of Personal Information (個人情報の保護に関する法律), Act No. 57 of 2003 - major amendments 2015 (eff. 2017), 2020 (eff. April 2022), 2021 (renumbering; fully eff. April 2023) | in force 2005-04-01 | 2026-11-12 ([source](https://nhimg.org/japan-appi-guide)) |
| `act-56-2026` | Act No. 56 of 2026, Act Partially Amending the APPI and Other Laws - Cabinet approval 2026-04-07; passed 2026-07-10; staged commencement | enacted 2026-07-17 · in force by 2028-07-17 | 2026-11-12 ([source](https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Cabinet Order fixing the commencement date for the main body of Act No. 56 of 2026 | None reported: source dated late Oct 2026 still gives 'by 17 July 2028 at the latest' | 2026-11-12 ([source](https://nhimg.org/japan-appi-guide)) |
| Cabinet Order / PPC rules under Act No. 56: surcharge calculation, 'reasonable care', low-risk breach designation, statistical-creation rules | Not yet issued per source; calculation method and care standard deferred to Cabinet Order and PPC guidelines | 2026-11-12 ([source](https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated)) |

**Distinctive:** statutory intermediate data categories - pseudonymously processed (仮名加工情報) and anonymously processed (匿名加工情報) information - the clearest statutory recognition of the ARCH-SATISFIES tier among modeled regimes.

**Migration note (2026-11-12):** the prose record cited pre-2022 article numbers for several anchors (17(2), 19, 20, "24-bis") alongside post-2022 ones (26, 33-35). The 2021 amendment renumbered the Act with effect from April 2022. Anchors below use current numbering; each one not confirmed against a source read this session carries a `[VERIFY]` naming the old number. Confirm against the e-Gov text before advisory use.

**Numbering evidence (2026-11-12):** the PPC's own English translation of the 2020 amendment was read and uses the *old* numbers throughout (15 purpose, 16 restriction, 17 acquisition, 19 accuracy/deletion, 20 security, 22-2 leakage report, 23 third-party provision, 24 foreign transfer, 28-30 disclosure/correction/cessation, 35-2 pseudonymized, 36 anonymized). That confirms where the suite's numbers came from. The current numbers are confirmed only by 2026 secondary sources (20, 27, 28, 35, 41, 43, 171) or inferred; a post-2022 primary text was not reachable in that pass.

**Resolved (2026-11-12, later pass):** the current numbers were confirmed against the Japanese Law Translation database (the version reflecting Act No. 37 of 2021): 17(1) purpose, 18(1) restriction, 19 inappropriate use, 20(2) sensitive acquisition, 22 accuracy/deletion, 23 security, 26(1) leakage report, 27(1)-(2) third-party provision and opt-out, 28 foreign transfer, 29 records, 31 personally referable information, 33-35 disclosure/correction/cessation, 39(1) lawsuit after a two-week demand, 41-42 pseudonymized, 43-46 anonymized. Art. 171 (scope of application) is confirmed from the table of contents only; the article carrying the corporate fine lay beyond the text retrieved.

## A0 - Scope & applicability

- `scope:` **Business operators handling personal information (personal information databases)**  
  <sub>from 2005-04-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `extraterritorial:` **yes** - Applies directly to operators outside Japan that handle personal information in connection with supplying goods or services to persons in Japan. Corrects the prose record, which described contractual 'obligation-follows-the-data' only and cited a non-existent 'Art. 24-bis'. (Art. 171)  
  <sub>from 2005-04-01 · [secondary](https://www.globallegalpost.com/lawoverborders/data-protection-1072382791/japan-13618770), 2026-11-12</sub>

## A1 - Enforcement

- `authority:` **Personal Information Protection Commission (PPC)**  
  <sub>from 2005-04-01 · [secondary](https://nhimg.org/japan-appi-guide), 2026-11-12</sub>
- `penalty_ceiling:` **Criminal fines: corporations up to JPY 100M; individuals up to JPY 1M; JPY 500,000 for reporting violations**  
  <sub>from 2005-04-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `admin_penalties:` **no** - No administrative fine exists until the 2026 surcharge commences; sanctions are criminal, mainly for breaching a PPC order.  
  <sub>from 2005-04-01 · [secondary](https://nhimg.org/japan-appi-guide), 2026-11-12</sub>
- `admin_penalties:` **yes** - Administrative surcharge. All five conditions must hold: listed violation (improper acquisition, improper use/provision, statistical-creation breaches); consideration received; failure of reasonable care; significant harm; more than 1,000 individuals affected. Amount tracks the consideration received. (new Art. 148-3)  
  <sub>**enacted, in force by 2028-07-17** (date not yet fixed) · [secondary](https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated), 2026-11-12</sub>
- Heavier criminal penalties for unlawful provision of personal information databases (now also covering provision intended to cause harm) and a new improper-acquisition offence. Amounts not stated in the source read.  
  <sub>from 2027-01-17 · [secondary](https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated), 2026-11-12</sub>
- `private_right_of_action:` **yes** - The disclosure, correction and cessation claims are judicially enforceable: the principal may sue once two weeks have passed after making the demand to the operator. (Art. 39(1))  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-12</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric** - Hybrid: acquisition is purpose-specification-based; consent governs sensitive acquisition and third-party provision.  
  <sub>from 2005-04-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `default_posture:` **mixed** - Third-party provision is ordinarily consent-or-opt-out. (Art. 27(1)-(2))  
  <sub>from 2005-04-01 · [secondary](https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated), 2026-11-12</sub>
- `sensitive_consent:` **opt-in-explicit** - Prior consent to acquire special care-required personal information; the opt-out route for third-party provision is barred for it. (Art. 20(2))  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-12</sub>
- Consent exceptions broadened: processing clearly necessary for contract performance or not contrary to the individual's intentions; and a new third-party-provision exception for 'statistical creation' including AI training data, subject to PPC rules, publication duties, use limited to the disclosed scope and a ban on onward disclosure (new Arts. 30-2, 31-3). Opt-out provision now requires verifying the recipient's identity and purpose (Art. 27(7)).  
  <sub>**enacted, in force by 2028-07-17** (date not yet fixed) · [secondary](https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated), 2026-11-12</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Purpose-bounded: specify the purpose of use and do not handle personal information beyond the scope necessary to achieve it. (Arts. 17(1), 18(1))  
  <sub>from 2005-04-01 · P1 · `ARCH-DISSOLVES` · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-12</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Purpose specification bounds acquisition and use** (Art. 17)  
  <sub>from 2005-04-01 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` when purpose-binding is enforced by separation · [secondary](https://dcmpx.remotevs.com/jp/go/ppc/www/SL/files/pdf/Supplementary_Rules_en.pdf), 2026-11-12</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Consent-escalation form (要配慮個人情報). (Art. 2(3))  
  <sub>from 2005-04-01 · `ARCH-DISSOLVES` when provable-not-disclosable · `PROCEDURAL` · [secondary](https://dcmpx.remotevs.com/jp/go/ppc/www/SL/files/pdf/Supplementary_Rules_en.pdf), 2026-11-12</sub>
- `categories:` **racial-ethnic-origin, creed, social-status, medical-history, criminal-data, crime-victim-status, disability, health-examination-results** - The Act lists race, creed, social status, medical history, criminal record and the fact of having suffered damage by a crime. The Cabinet Order adds disabilities, the results of medical check-ups, medical guidance or treatment given on that basis, and having been subject to criminal or juvenile-protection procedures. Read in the government's English translations (Act as last amended by Act No. 37 of 2021; Order as amended by Cabinet Order No. 19 of 2025). (APPI Art. 2(3); Cabinet Order Art. 2)  
  <sub>from 2005-04-01 · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-14</sub>
- New category 'specified biometric personal information' (identifiers from physical characteristics obtainable without special technology, where collection may go unnoticed) - a distinct regime, not an addition to 要配慮個人情報: advance notice of purpose and characteristic (Art. 21-2(1)), suspension-of-use on request without unlawful processing (Art. 35(7)), opt-out provision prohibited (Art. 27(2)). (new Art. 16(5))  
  <sub>**enacted, in force by 2028-07-17** (date not yet fixed) · `ARCH-DISSOLVES` when matching is on-device and no template leaves it · `PROCEDURAL` · [secondary](https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated), 2026-11-12</sub>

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

- `clock_model:` **fixed-clock** - Fixed clock for PPC reports; promptness for individuals. (Art. 26)  
  <sub>from 2022-04-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `authority_deadline_hours:` **720** - Confirmed report within 30 days (60 for improper-purpose incidents). A preliminary report is due 'promptly' - PPC guidance reads that as roughly 3-5 days, so design for the preliminary report, not the 720h figure. (Art. 26)  
  <sub>from 2022-04-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `threshold:` **Four classes: sensitive-data breaches; risk of property/financial harm; likely improper purpose (e.g. cyberattack); 1,000+ data subjects** (Art. 26)  
  <sub>from 2022-04-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `threshold_kind:` **risk-or-scale** - A harm or risk test with a headcount limb among the alternatives, so the clock reaches serious breaches whatever their size. (Art. 26)  
  <sub>from 2005-04-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- Possible exemption from direct individual notification where PPC rules designate the breach low-risk and alternative protective measures are taken. Article number not given in the source read.  
  <sub>**enacted, in force by 2028-07-17** (date not yet fixed) · [secondary](https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated), 2026-11-12</sub>

## A9 - Children

- `age_source:` **none** - No child-specific provisions before the 2026 amendment; PPC guidelines gave only limited guidance.  
  <sub>from 2005-04-01 · [secondary](https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated), 2026-11-12</sub>
- `age_source:` **statutory**  
  <sub>**enacted, in force by 2028-07-17** (date not yet fixed) · [secondary](https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated), 2026-11-12</sub>
- `child_age:` **16** - Under 16: consent or notification goes through the legal representative (Art. 40-2); minors may exercise suspension/erasure/cessation rights without the usual preconditions (Art. 35(9)); best interests of the child are a primary consideration (Art. 58-3). (new Arts. 40-2, 35(9), 58-3)  
  <sub>**enacted, in force by 2028-07-17** (date not yet fixed) · `PROCEDURAL` · `ARCH-SATISFIES` when age is proven as a predicate without collecting a birthdate · [secondary](https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated), 2026-11-12</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Equivalence-confirmation form: confirm an equivalent level of protection at the recipient and give the individual the required information about the transfer. (Art. 28)  
  <sub>from 2005-04-01 · `PROCEDURAL` · `ARCH-DISSOLVES` when data is 匿名加工情報 before export · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-12</sub>

## A11 - Security safeguards

- `standard:` **principles** - Necessary and appropriate action to prevent leakage, loss or damage and otherwise securely manage personal data. (Art. 23)  
  <sub>from 2005-04-01 · P7 · `ARCH-SATISFIES` · [primary](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en), 2026-11-12</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** - No statutory DPIA regime located; PPC is understood to recommend PIAs in guidance. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2005-04-01</sub>
