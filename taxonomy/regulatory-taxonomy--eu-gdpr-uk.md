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
| `gdpr` | Regulation (EU) 2016/679 (GDPR) | enacted 2016-04-27 · in force 2018-05-25 | 2026-11-12 ([source](https://www.themio.ai/en/blog/gdpr-digital-omnibus-council-position-sme-2026)) |
| `uk-gdpr` | UK GDPR + Data Protection Act 2018, c. 12 | enacted 2018-05-23 · in force 2018-05-25 | 2026-11-12 ([source](https://bratby.law/data-use-and-access-act-2025-commencement/)) |
| `duaa` | Data (Use and Access) Act 2025 (UK) - staged commencement; principal data-protection provisions via SI 2026/82 | enacted 2025-06-19 · in force 2026-02-05 | 2026-11-12 ([source](https://bratby.law/data-use-and-access-act-2025-commencement/)) |
| `digital-omnibus` | Digital Omnibus Regulation proposal, COM(2025) 837 (data track) - would amend the GDPR, ePrivacy Art. 5(3), the Data Act and incident reporting; Council mandate 2026-10-21 (ST 14756/26); Parliament has no position; trilogues not begun | introduced 2025-11-19 | 2026-11-13 ([source](https://www.nicfab.eu/en/posts/digital-omnibus-council/)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| European Parliament position on the Digital Omnibus (data track) and start of trilogues | No position adopted. Joint ITRE-LIBE draft report 2026-06-22; amendments tabled 2026-07-27 (over 1,000); committee vote expected early 2027, not scheduled. Trilogues cannot start until Parliament has a position. Nothing in the data omnibus is in force. | 2026-11-13 ([source](https://www.themio.ai/en/blog/gdpr-digital-omnibus-council-position-sme-2026)) |
| Omnibus IV (record-keeping relief for SMEs and small mid-caps) formal adoption | Provisional agreement 2026-06-09; reported as awaiting formal adoption, application date not set | 2026-11-12 ([source](https://complydog.com/blog/gdpr-changes)) |
| Remaining DUAA commencement stages and ICO / Information Commission guidance | Complaints-procedure duty in force 2026-06-19; regulator reported renamed Information Commission on 2026-09-30 (single secondary source) | 2026-11-12 ([source](https://shifter.io/blog/uk-data-use-and-access-act-web-data)) |

**Related sectoral overlays:** ePrivacy Directive 2002/58/EC (*lex specialis* for terminal-equipment access - cookie consent is ePrivacy, not GDPR) · EU AI Act · NIS2 · DORA.

**Migration note (2026-11-12):** the prose record's design rule was "UK GDPR mirrors EU GDPR - treat identically". That stopped being safe on 2026-02-05, when the Data (Use and Access) Act 2025 amended the UK GDPR: a new lawful basis with no balancing test, a recast automated-decision regime (Arts. 22A-22D replace Art. 22), a stop-the-clock rule for access requests and a new transfer test. The `uk` variant below carries those. The EU text itself is unchanged; the Digital Omnibus GDPR amendments are *proposed* cells and never enter the floor.

## A0 - Scope & applicability

- `scope:` **Controllers and processors** (Art. 3)  
  <sub>from 2018-05-25 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `extraterritorial:` **yes** - Applies regardless of establishment where goods or services are offered to, or behaviour is monitored of, data subjects in the Union. (Art. 3)  
  <sub>from 2018-05-25 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **Proposed, and contested.** The Commission would add that information is not personal data for an entity that cannot identify the person. The Council mandate deletes that and leaves Art. 4(1) unchanged, adding instead an article under which pseudonymised data is not personal for a third party that cannot identify the person but stays personal for processors. Parliament's rapporteurs are split. Design consequence: do not build on the narrower definition.  
  <sub>**proposed** (digital-omnibus, not law) · [secondary](https://www.technology.org/2026/11/10/gdpr-changes-digital-omnibus-council-position/), 2026-11-13</sub>

## A1 - Enforcement

- `authority:` **National supervisory authorities (CNIL, BfDI, Irish DPC, ...); EDPB coordination**  
  <sub>from 2018-05-25 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- [uk] `authority:` **Information Commissioner's Office (ICO)** - Reported to have become the Information Commission on 2026-09-30 under the DUAA. `[VERIFY - the renaming rests on one secondary source read this session]`  
  <sub>from 2018-05-25 · [secondary](https://shifter.io/blog/uk-data-use-and-access-act-web-data), 2026-11-12</sub>
- `penalty_ceiling:` **EUR 20M or 4% of global turnover (Art. 83(5), incl. Art. 5 violations); EUR 10M or 2% (Art. 83(4), incl. Art. 25)** - Minimization failures sit in the upper tier. (Art. 83(4)-(5))  
  <sub>from 2018-05-25 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- [uk] PECR breaches now face the UK GDPR penalty regime (GBP 17.5M or 4% of global annual turnover) and investigation powers. (DUAA s. 115)  
  <sub>from 2026-02-05 · [secondary](https://www.cliffordchance.com/insights/resources/blogs/talking-tech/en/articles/2026/02/key-aspects-of-the-data--use-and-access--act-take-effect.html), 2026-11-12</sub>
- `admin_penalties:` **yes** (Art. 83(4)-(5))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- `private_right_of_action:` **yes** - Right to an effective judicial remedy and to compensation from controller or processor. (Arts. 79(1), 82(1))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases** - Art. 6(1): consent (a), contract (b), legal obligation (c), vital interests (d), public task (e), legitimate interests (f). Consent per Art. 4(11): freely given, specific, informed, unambiguous affirmative action; no pre-ticked boxes (Planet49 C-673/17); withdrawal as easy as giving (Art. 7(3)). Legitimate interests need a documented LIA; objection to direct marketing is absolute (Art. 21(2)). Under ePrivacy Art. 5(3), GDPR bases do not substitute for consent to terminal-equipment access. (Arts. 6(1), 4(11), 7(3))  
  <sub>from 2018-05-25 · `PROCEDURAL` · suite: `skills/consent-language/SKILL.md`, 2026-07-17</sub>
- `default_posture:` **opt-in** - No processing without a basis; consent, where relied on, is affirmative. (Art. 6(1))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- `sensitive_consent:` **opt-in-explicit** - Art. 9(1) prohibition absent explicit consent or an Art. 9(2) ground - opt-in by construction. (Art. 9(2)(a))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- [uk] New lawful basis 'recognised legitimate interests' - five listed interests, no balancing test. (UK GDPR Art. 6(1)(ea), Annex 1 (DUAA s. 70))  
  <sub>from 2026-02-05 · `PROCEDURAL` · [secondary](https://bratby.law/data-use-and-access-act-2025-commencement/), 2026-11-12</sub>
- **Proposed.** The Council mandate allows development of AI systems on the legitimate-interest basis. Not law; Parliament has no position.  
  <sub>**proposed** (digital-omnibus, not law) · [secondary](https://legal247.no/en/insights/digital-omnibus-gdpr/), 2026-11-13</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Three-limb necessity: adequate, relevant and limited to what is necessary (Recitals 39, 78). Art. 25(1) privacy by design is a legal obligation; Art. 25(2) by default - default settings must minimize. Art. 25 is the statute demanding privacy-by-architecture. (Arts. 5(1)(c), 25)  
  <sub>from 2018-05-25 · P1/P3 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/pipeda-gdpr.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Specified, explicit, legitimate purposes; no incompatible further processing** (Art. 5(1)(b))  
  <sub>from 2018-05-25 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` when purpose-binding is enforced by separation and scoped identifiers (P5, P6) · suite: `skills/data-minimization/references/pipeda-gdpr.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Processing prohibited absent explicit consent or an Art. 9(2) ground; criminal data under Art. 10. Any Art. 9 field is CRITICAL tier. Derived data counts: a model inferring an Art. 9 attribute produces special-category data even if none was collected. (Arts. 9(1), 10)  
  <sub>from 2018-05-25 · `ARCH-DISSOLVES` when the attribute is proven, not disclosed (ZKP predicates, anonymous credentials) · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `categories:` **health, biometric, genetic, racial-ethnic-origin, political-opinions, religious-beliefs, trade-union-membership, sexual-orientation, criminal-data** - Data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs or trade union membership; genetic data; biometric data used to identify; health; sex life or sexual orientation (Art. 9(1)). Data on criminal convictions and offences is handled separately: only under official authority or where law authorises it with safeguards (Art. 10). (GDPR Arts. 9(1), 10)  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, portability, objection, adm** - Access Art. 15; rectification 16; erasure 17 (exceptions 17(3)); restriction 18; portability 20; objection 21(1), absolute for direct marketing 21(2); ADM 22 (human review, express a view, contest). Notice duties Arts. 13/14. (Arts. 15-18, 20-22)  
  <sub>from 2018-05-25 · `PROCEDURAL` · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- `response_days:` **30** - Without undue delay and within one month of receipt; extendable by two further months for complex or numerous requests, with notice and reasons inside the first month. (GDPR Art. 12(3))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-14</sub>
- [uk] Art. 22 replaced by Arts. 22A-22D: solely automated significant decisions are allowed with safeguards (information, representations, human intervention, contest), except on special-category data without extra grounds. Access requests: the month runs from the latest of receipt, identity information or fee, and pauses while clarification is awaited (Art. 12A); searches need only be reasonable and proportionate (Art. 15(1A)). Art. 77 omitted; a controller-level complaints procedure applies from 2026-06-19. (UK GDPR Arts. 22A-22D, 12A, 15(1A) (DUAA ss. 80, 76, 78))  
  <sub>from 2026-02-05 · `PROCEDURAL` · [secondary](https://bratby.law/data-use-and-access-act-2025-commencement/), 2026-11-12</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Storage limitation: not kept identifiable longer than necessary. Art. 17 erasure grounds with 17(3) exceptions. Immutability conflict: Art. 17 vs blockchain - EDPB Guidelines 05/2019 acknowledge without resolving; mitigations are encrypt-before-write with key deletion, content-addressed hashes on-chain, or personal data fully off-chain. Consult the DPA before relying on encryption-as-erasure. (Art. 5(1)(e))  
  <sub>from 2018-05-25 · P4/P6 · `ARCH-SATISFIES` · `ARCH-DISSOLVES` when the design is commitment-only or off-chain · `PROCEDURAL` when handling an erasure request · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - Art. 34: individuals without undue delay where high risk; exempt where data is rendered unintelligible to unauthorised persons, such as by encryption (Art. 34(3)(a)). (Art. 33(1))  
  <sub>from 2018-05-25 · `PROCEDURAL` · `ARCH-SATISFIES` when strong encryption defeats the individual-notice trigger · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- `authority_deadline_hours:` **72** - From awareness (awareness is not certainty - notify, then update); late notification must carry reasons; phased disclosure allowed (Art. 33(4)). (Art. 33(1))  
  <sub>from 2018-05-25 · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- `threshold:` **All breaches to the regulator unless unlikely to result in a risk to the rights and freedoms of natural persons** (Art. 33(1))  
  <sub>from 2018-05-25 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `authority_deadline_hours:` **96** - Commission proposal and Council mandate (2026-10-21) agree on two changes: notify the authority only where a breach is likely to result in high risk, and within 96 hours instead of 72. They differ on routing: a single EU entry point (Commission) or national entry points (Council). Would move the suite's A8 floor if adopted. Parliament has no position.  
  <sub>**proposed** (digital-omnibus, not law) · [secondary](https://legal247.no/en/insights/digital-omnibus-gdpr/), 2026-11-13</sub>

## A9 - Children

- `age_source:` **statutory** (Art. 8(1))  
  <sub>from 2018-05-25 · `PROCEDURAL` · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
- `child_age:` **16** - Consent-based processing lawful from 16; member states may lower to 13 (13: Nordics/Baltics et al.; 14: AT/HU/IT/ES; 15: FR; 16: DE/IE/NL et al.). Reasonable efforts to verify parental consent (Art. 8(2)). (Art. 8)  
  <sub>from 2018-05-25 · suite: `skills/consent-language/references/childrens-consent.md`, 2026-07-17</sub>
- [uk] `child_age:` **13** - Plus the Age Appropriate Design Code for all under-18-likely services: 15 standards incl. high-privacy defaults, geolocation off, profiling off, no nudges; DPIA expected.  
  <sub>from 2018-05-25 · `PROCEDURAL` · `ARCH-SATISFIES` when AADC defaults are implemented in the product · suite: `skills/consent-language/references/childrens-consent.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Chapter V: adequacy decisions (Art. 45), SCCs (Art. 46(2)(c)), BCRs (Arts. 46(2)(b)/47), derogations (Art. 49); disclosure duty Art. 13(1)(f). Switzerland and Argentina hold adequacy. Enforcement signal: GA4 without safeguards ruled non-compliant by CNIL/DSK/Austrian DSB. (Arts. 44-50)  
  <sub>from 2018-05-25 · `PROCEDURAL` · `ARCH-DISSOLVES` when data is non-personal before export or never leaves (local processing, PSI/MPC) · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- [uk] Approval by regulations and a 'data protection test' replace adequacy; safeguards need a reasonable and proportionate assessment. A lower bar than essential equivalence. (UK GDPR Art. 45B (DUAA s. 85))  
  <sub>from 2026-02-05 · [secondary](https://sted.digital/docs/standards/gdpr/data-use-and-access-act-changes), 2026-11-12</sub>

## A11 - Security safeguards

- `standard:` **principles** - Integrity and confidentiality; risk-appropriate technical and organisational measures. (Arts. 5(1)(f), 32)  
  <sub>from 2018-05-25 · P7 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** - Art. 35(3) automatic triggers: systematic extensive automated evaluation with significant effects; large-scale Art. 9/10 processing; large-scale systematic monitoring of public areas. EDPB Guidelines 09/2022: nine criteria, two or more make a DPIA mandatory; national lists under Art. 35(4). Prior consultation (Art. 36) where high residual risk remains. (Art. 35(1))  
  <sub>from 2018-05-25 · `PROCEDURAL` · [primary](https://www.efta.int/sites/default/files/uploads/2026-04/32016R0679-consolidated.pdf), 2026-11-13</sub>
