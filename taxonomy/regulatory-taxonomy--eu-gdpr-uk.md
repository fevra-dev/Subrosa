# Record: EU/EEA - GDPR + UK GDPR

> **GENERATED** from `taxonomy/data/eu-gdpr-uk.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `eu-gdpr-uk` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |
| **Variants** | `uk` UK GDPR + Data Protection Act 2018, as amended by the Data (Use and Access) Act 2025 |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `gdpr` | Regulation (EU) 2016/679 (GDPR) | enacted 2016-04-27 · in force 2018-05-25 | 2026-11-14 ([source](https://bip.uodo.gov.pl/en/file/750)) |
| `uk-gdpr` | UK GDPR + Data Protection Act 2018, c. 12 | enacted 2018-05-23 · in force 2018-05-25 | 2026-11-12 ([source](https://bratby.law/data-use-and-access-act-2025-commencement/)) |
| `duaa` | Data (Use and Access) Act 2025 (UK) - staged commencement; principal data-protection provisions via SI 2026/82 | enacted 2025-06-19 · in force 2026-02-05 | 2026-11-12 ([source](https://bratby.law/data-use-and-access-act-2025-commencement/)) |
| `digital-omnibus` | Digital Omnibus Regulation proposal, COM(2025) 837 (data track) - would amend the GDPR, ePrivacy Art. 5(3), the Data Act and incident reporting; Council mandate 2026-10-21 (ST 14756/26); Parliament has no position; trilogues not begun | introduced 2025-11-19 | 2026-11-13 ([source](https://www.nicfab.eu/en/posts/digital-omnibus-council/)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| European Parliament position on the Digital Omnibus (data track) and start of trilogues | No position adopted. Joint ITRE-LIBE draft report 2026-06-22; amendments tabled 2026-07-27 (over 1,000); committee vote expected early 2027, not scheduled. Trilogues cannot start until Parliament has a position. Nothing in the data omnibus is in force. | 2026-11-13 ([source](https://www.themio.ai/en/blog/gdpr-digital-omnibus-council-position-sme-2026)) |
| Omnibus IV (record-keeping relief for SMEs and small mid-caps) formal adoption | Provisional agreement 2026-06-09; reported as awaiting formal adoption, application date not set | 2026-11-12 ([source](https://complydog.com/blog/gdpr-changes)) |
| Remaining DUAA commencement stages and ICO / Information Commission guidance | Complaints-procedure duty in force 2026-06-19; regulator reported renamed Information Commission on 2026-09-30 (single secondary source) | 2026-11-12 ([source](https://shifter.io/blog/uk-data-use-and-access-act-web-data)) |
| Has the UK used the Art. 8(2A) power to change the digital age of consent (13), or made Art. 8ZA age-verification regulations? | No regulations found. The Government's further consultation response (July 2026) said it will not raise the age of digital consent at this stage; first regulations for the under-16 social media measures are promised by end of 2026. | 2026-11-14 ([source](https://www.iabuk.com/news-article/government-confirms-further-online-safety-measures-young-people-key-takeaways)) |

**Related sectoral overlays:** ePrivacy Directive 2002/58/EC (*lex specialis* for terminal-equipment access - cookie consent is ePrivacy, not GDPR) · EU AI Act · NIS2 · DORA.

**Migration note (2026-11-12):** the prose record's design rule was "UK GDPR mirrors EU GDPR - treat identically". That stopped being safe on 2026-02-05, when the Data (Use and Access) Act 2025 amended the UK GDPR: a new lawful basis with no balancing test, a recast automated-decision regime (Arts. 22A-22D replace Art. 22), a stop-the-clock rule for access requests and a new transfer test. The `uk` variant below carries those. The EU text itself is unchanged; the Digital Omnibus GDPR amendments are *proposed* cells and never enter the floor.

## A0 - Scope & applicability

- `scope:` **Controllers and processors** - Processing in the context of an EU establishment of a controller or processor, wherever the processing takes place. (Art. 3(1))  
  <sub>from 2018-05-25 · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>
- `extraterritorial:` **yes** - Applies regardless of establishment where goods or services are offered to, or behaviour is monitored of, data subjects in the Union. (Art. 3(2))  
  <sub>from 2018-05-25 · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>
- **Proposed, and contested.** The Commission would add that information is not personal data for an entity that cannot identify the person. The Council mandate deletes that and leaves Art. 4(1) unchanged, adding instead an article under which pseudonymised data is not personal for a third party that cannot identify the person but stays personal for processors. Parliament's rapporteurs are split. Design consequence: do not build on the narrower definition.  
  <sub>**proposed** (digital-omnibus, not law) · [secondary](https://www.technology.org/2026/11/10/gdpr-changes-digital-omnibus-council-position/), 2026-11-13</sub>

## A1 - Enforcement

- `authority:` **National supervisory authorities (CNIL, BfDI, Irish DPC, ...); EDPB coordination** - One or more independent authorities per Member State, each competent on its own territory; for cross-border processing the authority of the main establishment leads and is the sole interlocutor (one-stop shop); the EDPB is a Union body with legal personality. Procedural rules for cross-border cases are now in Regulation (EU) 2025/2518. (Arts. 51, 55, 56, 68)  
  <sub>from 2018-05-25 · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>
- [uk] `authority:` **Information Commission (successor to the Information Commissioner's Office from 2026-09-30)** - The office of the Information Commissioner was abolished and its functions transferred to the Information Commission, a body corporate with a board, on 2026-09-30 (DUAA ss. 117-119, commenced by SI 2026/1015); references to the Commissioner are read as references to the Commission. (DUAA ss. 117-119; SI 2026/1015)  
  <sub>from 2018-05-25 · [primary](https://www.gov.uk/government/news/information-commission-succeeds-the-ico-as-uks-data-protection-regulator), 2026-11-14</sub>
- `penalty_ceiling:` **EUR 20M or 4% of global turnover (Art. 83(5), incl. Art. 5 violations); EUR 10M or 2% (Art. 83(4), incl. Art. 25)** - Upper tier (EUR 20M or 4% of total worldwide annual turnover of the preceding financial year, whichever is higher): principles, lawful basis, consent and special categories (Arts. 5-7, 9), data-subject rights (Arts. 12-22), transfers (Arts. 44-49) and non-compliance with orders. Lower tier (EUR 10M or 2%): controller and processor duties including Art. 8 and Arts. 25-39, certification and monitoring bodies. Minimisation failures sit in the upper tier. (Art. 83(4)-(6))  
  <sub>from 2018-05-25 · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>
- [uk] PECR breaches now face the UK GDPR penalty regime (GBP 17.5M or 4% of global annual turnover) and investigation powers. (DUAA s. 115)  
  <sub>from 2026-02-05 · [secondary](https://www.cliffordchance.com/insights/resources/blogs/talking-tech/en/articles/2026/02/key-aspects-of-the-data--use-and-access--act-take-effect.html), 2026-11-12</sub>
- `admin_penalties:` **yes** (Art. 83(4)-(5))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- `private_right_of_action:` **yes** - Right to an effective judicial remedy and to compensation from controller or processor. (Arts. 79(1), 82(1))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- [uk] UK maxima: the higher amount is GBP 17.5M or 4% of total annual worldwide turnover in the preceding financial year, whichever is higher, for undertakings; the standard amount (GBP 8.7M or 2%) applies otherwise. (DPA 2018 s. 157; UK GDPR Art. 83)  
  <sub>from 2018-05-25 · [primary](https://www.legislation.gov.uk/ukpga/2018/12/section/157/data.htm), 2026-11-14</sub>
- Regulation (EU) 2025/2518 adds procedural rules for cross-border enforcement (complaint handling, cooperation between the lead and concerned authorities, procedural rights of complainants and parties). The GDPR itself has never been amended: the only consolidation is the 2016 text with the 2018 corrigendum. (Reg. (EU) 2025/2518; EUR-Lex summary)  
  <sub>from 2018-05-25 · [secondary](https://eur-lex.europa.eu/en/legal-content/summary/general-data-protection-regulation-gdpr.html), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases** - Art. 6(1): consent (a), contract (b), legal obligation (c), vital interests (d), public task (e), legitimate interests (f). Consent per Art. 4(11): freely given, specific, informed, unambiguous affirmative action; no pre-ticked boxes (Planet49 C-673/17); withdrawal as easy as giving (Art. 7(3)). Legitimate interests need a documented LIA; objection to direct marketing is absolute (Art. 21(2)). Under ePrivacy Art. 5(3), GDPR bases do not substitute for consent to terminal-equipment access. (Arts. 4(11), 6(1), 7(3), 21(2))  
  <sub>from 2018-05-25 · `PROCEDURAL` · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>
- `default_posture:` **opt-in** - No processing without a basis; consent, where relied on, is affirmative. (Art. 6(1))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- `sensitive_consent:` **opt-in-explicit** - Art. 9(1) prohibition absent explicit consent or an Art. 9(2) ground - opt-in by construction. (Art. 9(2)(a))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- [uk] New lawful basis Art. 6(1)(ea), 'recognised legitimate interests': processing qualifies only if it meets a condition in Annex 1 (five conditions, among them disclosure for a public task, security and safeguarding vulnerable people), with no balancing test; not available to public authorities in their tasks; the Secretary of State may add conditions by affirmative regulations only to safeguard Art. 23(1)(c)-(j) objectives. The right to object applies. (UK GDPR Art. 6(1)(ea), (5)-(11), Annex 1 (DUAA s. 70, Sch. 4))  
  <sub>from 2026-02-05 · `PROCEDURAL` · [primary](https://www.legislation.gov.uk/ukpga/2025/18/section/70), 2026-11-14</sub>
- **Proposed.** The Council mandate allows development of AI systems on the legitimate-interest basis. Not law; Parliament has no position.  
  <sub>**proposed** (digital-omnibus, not law) · [secondary](https://legal247.no/en/insights/digital-omnibus-gdpr/), 2026-11-13</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Adequate, relevant and limited to what is necessary (Art. 5(1)(c)); by design, measures such as pseudonymisation that put minimisation into effect, and by default only data necessary for each specific purpose, as to amount, extent, storage period and accessibility (Art. 25(1)-(2)). Art. 25 is the statute demanding privacy-by-architecture. (Arts. 5(1)(c), 25)  
  <sub>from 2018-05-25 · P1/P3 · `ARCH-DISSOLVES` · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Specified, explicit, legitimate purposes; no incompatible further processing** (Art. 5(1)(b))  
  <sub>from 2018-05-25 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` when purpose-binding is enforced by separation and scoped identifiers (P5, P6) · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Processing prohibited unless one of ten Art. 9(2) grounds applies, the first being explicit consent; criminal data under Art. 10. Any Art. 9 field is CRITICAL tier. Derived data counts: a model inferring an Art. 9 attribute produces special-category data even if none was collected (suite reading). (Arts. 9(1)-(2), 10)  
  <sub>from 2018-05-25 · `ARCH-DISSOLVES` when the attribute is proven, not disclosed (ZKP predicates, anonymous credentials) · `PROCEDURAL` · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>
- `categories:` **health, biometric, genetic, racial-ethnic-origin, political-opinions, religious-beliefs, trade-union-membership, sexual-orientation, criminal-data** - Data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs or trade union membership; genetic data; biometric data used to identify; health; sex life or sexual orientation (Art. 9(1)). Data on criminal convictions and offences is handled separately: only under official authority or where law authorises it with safeguards (Art. 10). (GDPR Arts. 9(1), 10)  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, portability, objection, adm** - Access Art. 15; rectification 16; erasure 17 (exceptions 17(3)); restriction 18; portability 20; objection 21(1), absolute for direct marketing 21(2); ADM 22 (human review, express a view, contest). Notice duties Arts. 13/14. (Arts. 15-18, 20-22)  
  <sub>from 2018-05-25 · `PROCEDURAL` · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- `response_days:` **30** - Without undue delay and within one month of receipt; extendable by two further months for complex or numerous requests, with notice and reasons inside the first month. (GDPR Art. 12(3))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-14</sub>
- [uk] Responses within one month of the 'relevant time', extendable by two months for complex or numerous requests with notice inside the first month, the clock pausing while information needed to identify the request is awaited (Art. 12A); access limited to a reasonable and proportionate search, treated as in force from 2024-01-01 (Art. 15(1A)). Art. 22 replaced by Arts. 22A-22D: solely automated significant decisions are allowed with information, representations, human intervention and contest, but not on special-category data without explicit consent or a contract or legal basis plus Art. 9(2)(g), and never on recognised legitimate interests. Controllers must facilitate complaints and acknowledge them within 30 days (DPA 2018 s. 164A). (UK GDPR Arts. 12A, 15(1A), 22A-22D; DPA 2018 s. 164A (DUAA ss. 76, 78, 80, 103))  
  <sub>from 2026-02-05 · `PROCEDURAL` · [primary](https://www.legislation.gov.uk/ukpga/2025/18/part/5), 2026-11-14</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Storage limitation: not kept identifiable longer than necessary. Art. 17 erasure grounds with 17(3) exceptions. Immutability conflict: Art. 17 vs blockchain - EDPB Guidelines 05/2019 acknowledge without resolving; mitigations are encrypt-before-write with key deletion, content-addressed hashes on-chain, or personal data fully off-chain. Consult the DPA before relying on encryption-as-erasure. (Art. 5(1)(e))  
  <sub>from 2018-05-25 · P4/P6 · `ARCH-SATISFIES` · `ARCH-DISSOLVES` when the design is commitment-only or off-chain · `PROCEDURAL` when handling an erasure request · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - Art. 34: individuals without undue delay where high risk; exempt where data is rendered unintelligible to unauthorised persons, such as by encryption (Art. 34(3)(a)). (Art. 33(1))  
  <sub>from 2018-05-25 · `PROCEDURAL` · `ARCH-SATISFIES` when strong encryption defeats the individual-notice trigger · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- `authority_deadline_hours:` **72** - From awareness (awareness is not certainty - notify, then update); late notification must carry reasons; phased disclosure allowed (Art. 33(4)). (Art. 33(1))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- `threshold:` **All breaches to the regulator unless unlikely to result in a risk to the rights and freedoms of natural persons** - Notify the authority without undue delay and, where feasible, within 72 hours of becoming aware, unless the breach is unlikely to result in a risk to individuals' rights and freedoms; late notification must give reasons. (Art. 33(1))  
  <sub>from 2018-05-25 · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>
- `threshold_kind:` **risk** - The test is harm or risk; no headcount limb decides whether a breach is notifiable. (Art. 33(1))  
  <sub>from 2018-05-25 · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>
- `authority_deadline_hours:` **96** - Commission proposal and Council mandate (2026-10-21) agree on two changes: notify the authority only where a breach is likely to result in high risk, and within 96 hours instead of 72. They differ on routing: a single EU entry point (Commission) or national entry points (Council). Would move the suite's A8 floor if adopted. Parliament has no position.  
  <sub>**proposed** (digital-omnibus, not law) · [secondary](https://legal247.no/en/insights/digital-omnibus-gdpr/), 2026-11-13</sub>
- `clock_start:` **awareness** - 72 hours from becoming aware of the breach; awareness is not certainty. (Art. 33(1))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>

## A9 - Children

- `age_source:` **statutory** (Art. 8(1))  
  <sub>from 2018-05-25 · `PROCEDURAL` · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- `child_age:` **16** - Where consent is relied on for an information society service offered directly to a child: lawful from 16; below that, a parent must give or authorise consent; Member States may set a lower age, not below 13. Reasonable efforts to verify, taking account of available technology. National ages (13 to 16) were not read. (Art. 8(1)-(2))  
  <sub>from 2018-05-25 · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>
- [uk] `child_age:` **13** - UK GDPR Art. 8(1): consent-based processing for an information society service offered directly to a child is lawful from 13; below 13 a holder of parental responsibility must give or authorise consent, with reasonable verification efforts (Art. 8(2)). Since 29 April 2026 the Secretary of State may change the age, or set service-specific ages, within 13 to 16 by affirmative regulations (Art. 8(2A)-(2B)), and may impose age-verification requirements (Art. 8ZA). Since DUAA s. 81, Art. 25(1A)-(1B) also require services likely to be accessed by children to weigh the 'children's higher protection matters'. (UK GDPR Arts. 8(1)-(2B), 8ZA, 25(1A)-(1B); Children's Wellbeing and Schools Act 2026 s. 72)  
  <sub>from 2018-05-25 · `PROCEDURAL` · `ARCH-SATISFIES` when AADC defaults are implemented in the product · [primary](https://www.legislation.gov.uk/eur/2016/679/article/8), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Chapter V: adequacy decisions, reviewed at least every four years (Art. 45); without one, appropriate safeguards with enforceable rights: public-body instruments, BCRs (Art. 47), Commission or authority standard clauses, approved codes or certifications (Art. 46(2)); third-country orders enforceable only under an international agreement (Art. 48); derogations, including explicit consent, contract and a narrow compelling-legitimate-interests ground (Art. 49). (Arts. 44-49)  
  <sub>from 2018-05-25 · `PROCEDURAL` · `ARCH-DISSOLVES` when data is non-personal before export or never leaves (local processing, PSI/MPC) · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>
- [uk] The Secretary of State approves transfers by regulations only if the 'data protection test' is met: the standard of protection is not materially lower than under the UK GDPR and Part 2 of the 2018 Act (Arts. 45A-45B). Exporters relying on safeguards must apply the same test reasonably and proportionately (Art. 46). In force 2026-02-05 (SI 2026/82). A lower bar than essential equivalence. (UK GDPR Arts. 44A, 45A-45C, 46 (DUAA s. 85, Sch. 7))  
  <sub>from 2026-02-05 · [primary](https://www.legislation.gov.uk/ukpga/2025/18/schedule/7), 2026-11-14</sub>

## A11 - Security safeguards

- `standard:` **principles** - Appropriate security (Art. 5(1)(f)); risk-appropriate measures including pseudonymisation and encryption, ongoing confidentiality, integrity, availability and resilience, timely restoration after an incident, and regular testing (Art. 32(1)). (Arts. 5(1)(f), 32(1))  
  <sub>from 2018-05-25 · P7 · `ARCH-SATISFIES` · [primary](https://bip.uodo.gov.pl/en/file/750), 2026-11-14</sub>
- [uk] Storage and access in terminal equipment (PECR reg. 6) is now prohibited subject to the exceptions in new Schedule A1, and covers collecting information automatically emitted by the device; the Secretary of State may vary the exceptions by affirmative regulations after consulting the regulator. (PECR regs. 6, 6A, Sch. A1 (DUAA s. 112))  
  <sub>from 2026-02-05 · [primary](https://www.legislation.gov.uk/ukpga/2025/18/part/5), 2026-11-14</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** - Art. 35(3) automatic triggers: systematic extensive automated evaluation with significant effects; large-scale Art. 9/10 processing; large-scale systematic monitoring of public areas. EDPB Guidelines 09/2022: nine criteria, two or more make a DPIA mandatory; national lists under Art. 35(4). Prior consultation (Art. 36) where high residual risk remains. (Art. 35(1))  
  <sub>from 2018-05-25 · `PROCEDURAL` · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
