# Record: South Africa - POPIA

> **GENERATED** from `taxonomy/data/za-popia.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `za-popia` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-14 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `za-popia` | Protection of Personal Information Act, Act 4 of 2013 (Government Gazette No. 37067, 26 November 2013); enforcement operative July 1 2021 - Read in the Gazette text on gov.za; earlier readings in the Laws.Africa copy of the Act as enacted, which lists no amending Act. | in force 2021-07-01 | 2026-11-14 ([source](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf)) |
| `za-regs-2018` | Regulations relating to the Protection of Personal Information, 2018 (GN R. 1383, Government Gazette No. 42110, 14 December 2018) - Regulation 4 in force 1 May 2021 and the rest 1 July 2021 by the Regulator's commencement notice, read in a law-firm summary; the notice itself was not read. Text read in the Gazette copy hosted by National Treasury. | in force 2021-05-01 | 2026-11-14 ([source](https://archive.treasury.gov.za/POPIA/Final_Regulations_2018.pdf)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| POPIA amendments and Information Regulator rules | The Regulator's POPIA page lists no amendment to the 2018 Regulations; its direct-marketing guidance note is dated 2024-12-03. | 2026-11-14 ([source](https://inforegulator.org.za/popia/)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. On 2026-11-14 the Act was read in the Government Gazette text and every axis note rewritten from it; the migrated prose and its `[UNVERIFIED]` markers are in git history.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - The Act reaches a responsible party not domiciled in South Africa where it makes use of means in the Republic, other than merely forwarding information through it. Recorded as true on that limb; previously recorded as false. (POPIA s. 3(1)(b)(ii))  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- `scope:` **Responsible parties processing personal information** - Processing by a responsible party domiciled in South Africa, or by one not domiciled there that uses automated or non-automated means in the Republic, unless those means only forward information through it. Read in the Act as enacted (text as at 26 November 2013) on the Laws.Africa collection. (POPIA s. 3(1))  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- Applies to a responsible party domiciled in South Africa, and to one domiciled elsewhere that uses automated or non-automated means in the Republic for more than forwarding information through it. (POPIA s. 3(1))  
  <sub>from 2021-07-01 · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - A data subject, or the Regulator at the data subject's request, may bring a civil action for damages whether or not there was intent or negligence; a court may award patrimonial, non-patrimonial and aggravated damages. (POPIA s. 99)  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- `admin_penalties:` **yes** - The Regulator may serve an infringement notice carrying an administrative fine. (POPIA s. 109)  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- `authority:` **Information Regulator** - Established as an independent juristic person with jurisdiction throughout the Republic, accountable to the National Assembly. (POPIA s. 39)  
  <sub>from 2021-07-01 · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>
- `penalty_ceiling:` **ZAR 10M administrative fine; imprisonment up to 10 years for listed offences** - Administrative fine of up to ZAR 10 million by infringement notice; on conviction, a fine or imprisonment of up to 10 years for the listed serious offences and up to 12 months for others. (POPIA ss. 107, 109(2)(c))  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- The Regulator handles complaints (s. 74) and may serve infringement notices with administrative fines up to ZAR 10 million (s. 109(2)(c)); offences carry imprisonment up to 10 years or 12 months depending on the offence (s. 107); data subjects may sue for damages (s. 99). (POPIA ss. 74, 99, 107, 109(2)(c))  
  <sub>from 2021-07-01 · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases** - Six grounds: consent, contract, legal obligation, the data subject's legitimate interest, a public-law duty, and the legitimate interests of the responsible party or a third party. (POPIA s. 11(1))  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- `default_posture:` **opt-in** - Processing needs one of the s. 11(1) grounds. Direct marketing by electronic communication needs consent, unless the person is an existing customer whose details came from a sale and the marketing is for the party's own similar products, with a chance to object. (POPIA ss. 11(1), 69(1)-(3))  
  <sub>from 2021-07-01 · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>
- `sensitive_consent:` **opt-in-explicit** - Processing special personal information is prohibited unless the data subject consents or another listed authorisation applies. (POPIA ss. 26-27)  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- A data subject may object at any time, on reasonable grounds about their situation, to processing on the s. 11(1)(d)-(f) grounds unless legislation provides for it, and to direct marketing; after an objection the party may no longer process the information. (POPIA s. 11(3)-(4))  
  <sub>from 2021-07-01 · `PROCEDURAL` · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Personal information may be processed only if, given its purpose, it is adequate, relevant and not excessive. (POPIA s. 10)  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- Minimality: personal information may be processed only if, given its purpose, it is adequate, relevant and not excessive. (POPIA s. 10)  
  <sub>from 2021-07-01 · P1 · `ARCH-DISSOLVES` · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Collect for a specific, explicitly defined, lawful purpose; further processing must be compatible** - Collection for a specific, explicitly defined and lawful purpose related to a function or activity of the responsible party; further processing must be compatible with that purpose. (POPIA ss. 13, 15)  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- Collection for a specific, explicitly defined and lawful purpose; further processing must be compatible with it. (POPIA ss. 13, 15)  
  <sub>from 2021-07-01 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Processing special personal information is prohibited unless a s. 27 authorisation, such as consent, applies. (POPIA ss. 26-27)  
  <sub>from 2021-07-01 · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>
- `categories:` **religious-beliefs, creed, racial-ethnic-origin, trade-union-membership, political-opinions, health, sexual-orientation, biometric, criminal-data** - Religious or philosophical beliefs, race or ethnic origin, trade union membership, political persuasion, health or sex life, biometric information, and criminal behaviour relating to alleged offences or proceedings. 'Sex life' is recorded under the sexual-orientation slug, as for other regimes. (POPIA s. 26)  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- Some processing also needs the Regulator's prior authorisation: unique identifiers linked across responsible parties, criminal-behaviour information processed for third parties, credit reporting, and certain transfers of special or children's information abroad. (POPIA s. 57(1))  
  <sub>from 2021-07-01 · `ARCH-DISSOLVES` · `PROCEDURAL` · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, objection, adm** - Access (s. 23); correction or deletion (s. 24); restriction of processing in listed cases (s. 14(6)); objection to processing on the interest-based grounds and to direct marketing (s. 11(3)); not to be subject to solely automated decisions with substantial effect, with a chance to make representations (s. 71). (POPIA ss. 11(3), 14(6), 23, 24, 71)  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- `response_days:` **none** - No fixed period: the responsible party must provide the record or a description of it within a reasonable time. Requests are made on the PAIA forms, which s. 25 applies; it does not apply PAIA's time limits. Previously recorded as 30 days from a secondary source. (POPIA ss. 23(1), 25) `[VERIFY - Some guidance applies PAIA's 30-day clock to POPIA access requests; s. 25 names only PAIA ss. 18 and 53. This reading is mine.]`  
  <sub>from 2021-07-01 · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>
- Access: confirmation free of charge, then the record within a reasonable time, with a written fee estimate where a fee applies (s. 23). Correction or deletion (s. 24). Requests on the PAIA forms (s. 25). (POPIA ss. 23-25)  
  <sub>from 2021-07-01 · `PROCEDURAL` · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Records may not be kept longer than necessary for the purpose and must be destroyed, deleted or de-identified as soon as reasonably practicable once retention is no longer authorised. (POPIA s. 14)  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- Records may not be kept longer than the purpose needs, and are destroyed, deleted or de-identified as soon as reasonably practicable once retention is no longer authorised. (POPIA s. 14)  
  <sub>from 2021-07-01 · P4 · `ARCH-SATISFIES` · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>

## A8 - Breach notification

- `clock_model:` **promptness-standard** - The Regulator and the data subject must be notified as soon as reasonably possible after discovery of a security compromise. No hour count. (POPIA s. 22)  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- Notify the Regulator and the data subject as soon as reasonably possible after discovering that personal information has been accessed or acquired by an unauthorised person. (POPIA s. 22)  
  <sub>from 2021-07-01 · `PROCEDURAL` · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>

## A9 - Children

- `age_source:` **statutory** - The Act defines a child and prohibits processing a child's personal information without the prior consent of a competent person or another listed authorisation. (POPIA ss. 1, 34-35)  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- `child_age:` **18** - A child is a natural person under 18 who is not legally competent to act without the assistance of a competent person. (POPIA s. 1 'child')  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- A child is under 18. Processing a child's personal information is prohibited unless a competent person consents in advance or another s. 35 authorisation applies; some transfers of children's information abroad need the Regulator's prior authorisation. (POPIA ss. 1, 34-35, 57(1))  
  <sub>from 2021-07-01 · `PROCEDURAL` · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Transfer to a third party abroad requires adequate protection through law, binding corporate rules or agreement, or consent, contract necessity or the data subject's benefit. (POPIA s. 72)  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- Transfer abroad needs a recipient bound by law, binding corporate rules or an agreement giving adequate protection, or consent, contract necessity or the data subject's benefit. Certain transfers of special or children's information need prior authorisation. (POPIA ss. 57(1), 72)  
  <sub>from 2021-07-01 · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>

## A11 - Security safeguards

- `standard:` **principles** - Appropriate, reasonable technical and organisational measures to secure integrity and confidentiality, with risks identified and safeguards maintained, verified and updated. (POPIA s. 19)  
  <sub>from 2021-07-01 · [primary](https://lawlibrary.org.za/akn/za/act/2013/4/eng@2013-11-26/source), 2026-11-14</sub>
- Appropriate, reasonable technical and organisational measures, with risks identified and safeguards maintained, verified and updated. (POPIA s. 19)  
  <sub>from 2021-07-01 · P7 · `ARCH-SATISFIES` · [primary](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf), 2026-11-14</sub>

## A12 - DPIA / PIA

- `dpia_model:` **risk-analysis-equivalent** - The information officer must ensure a personal information impact assessment is done, so that adequate measures and standards exist to comply with the conditions for lawful processing. It is a standing duty, not tied to a risky project. Previously recorded as none. (POPIA Regulations 2018 reg. 4(1)(b))  
  <sub>from 2021-05-01 · [primary](https://archive.treasury.gov.za/POPIA/Final_Regulations_2018.pdf), 2026-11-14</sub>
- Regulation 4 also requires a compliance framework, a PAIA manual, systems for access requests and internal awareness sessions. Separately, s. 57 requires the Regulator's prior authorisation before listed high-risk processing. (POPIA Regulations 2018 reg. 4(1); POPIA s. 57)  
  <sub>from 2021-05-01 · [primary](https://archive.treasury.gov.za/POPIA/Final_Regulations_2018.pdf), 2026-11-14</sub>
