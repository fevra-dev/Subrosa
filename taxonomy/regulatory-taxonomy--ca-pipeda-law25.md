# Record: Canada - PIPEDA + Quebec Law 25

> **GENERATED** from `taxonomy/data/ca-pipeda-law25.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `ca-pipeda-law25` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-14 (derived: oldest instrument/watch check) |
| **Variants** | `qc` Quebec Law 25 (PPIPS as amended) - overlay for Quebec data subjects |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `pipeda` | Personal Information Protection and Electronic Documents Act, S.C. 2000, c. 5 - Schedule 1 principles; breach ss. 10.1-10.3 | enacted 2000-04-13 · in force 2001-01-01 | 2026-11-14 ([source](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html)) |
| `law25` | Quebec Law 25, S.Q. 2021, c. 25 (amending PPIPS) - substantive obligations in force 2023-09-22 | enacted 2021-09-22 · in force 2023-09-22 | 2026-11-14 ([source](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf)) |
| `c-15` | Budget 2025 Implementation Act, No. 1 (Bill C-15), S.C. 2026, c. 3 - Div. 23 of Part 5 adds a data-mobility framework to PIPEDA (ss. 10.4-10.6); assented 2026-03-26; not in force, and operative only once regulations prescribe a framework | introduced 2025-11-18 · enacted 2026-03-26 | 2026-11-14 ([source](https://www.parl.ca/LegisInfo/en/bill/45-1/C-15)) |
| `c-27` | Bill C-27 (Consumer Privacy Protection Act / AIDA) | died 2025-01-06 | - |
| `c-36` | Bill C-36, Protecting Privacy and Consumer Data Act (PPCDA) - would repeal PIPEDA Part 1; first reading 2026-06-15, at second reading; commencement by Order in Council, not before Part 3, which depends on Bill C-34 | introduced 2026-06-15 | 2026-12-05 ([source](https://www.parl.ca/DocumentViewer/en/45-1/bill/C-36/first-reading)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Bill C-36 stage in Parliament | At second reading in the House of Commons; last debated 2026-11-30 (sitting 175), no committee stage, no recorded votes. PIPEDA remains the law in force | 2026-12-05 ([source](https://www.parl.ca/LegisInfo/en/bill/45-1/C-36)) |
| Regulations prescribing a data-mobility framework under PIPEDA s. 10.4 (C-15) | Statute enacted 2026-03-26; the right applies only between organizations subject to a prescribed framework. No data-mobility regulation in the Canada Gazette Part II consolidated index to 2026-06-30 (the PIPEDA entry lists only SOR/2018-64 and older orders) nor among proposed regulations in the Part I indexes through 2026-09-26; later issues are not yet indexed and were not read | 2026-12-05 ([source](https://gazette.gc.ca/rp-pr/p2/2026/2026-06-30-c2/p-eng.html)) |

**Design rule (sourced):** design to Law 25 standard for any Quebec data subjects - stricter than PIPEDA on all counts and materially aligned with GDPR.

**Provincial layer:** `--ca-ab-bc-pipa.md` (AB/BC private-sector statutes: intra-provincial and employee-PI scope PIPEDA doesn't reach) · `--ca-on-phipa.md` (Ontario health custodians). Design to the strictest applicable layer.

**Migration note (2026-11-12):** the prose record (stamped 2026-07-17) said no PIPEDA replacement had been tabled and that Bill C-15 was at third reading. Both were already out of date: C-15 received royal assent on 2026-03-26 and Bill C-36 was introduced on 2026-06-15. Bill C-36 cells below are *proposed* - they never enter the floor.

## A0 - Scope & applicability

- `scope:` **Private-sector organizations (federal statute); enforcement under s. 11** - Organisations that collect, use or disclose personal information in the course of commercial activities, and employee information of federal works, undertakings and businesses. (PIPEDA s. 4(1))  
  <sub>from 2001-01-01 · [primary](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), 2026-11-14</sub>
- [qc] `scope:` **Every enterprise that collects, holds, uses or communicates personal information about others in carrying on an enterprise in Quebec, in any medium, whether it keeps the information itself or through a third party; CAI-enforced** - Excludes journalistic, historical and genealogical material; Divisions II and III do not reach information public by law or work-role contact information. (PPIPS s. 1)  
  <sub>from 2023-09-22 · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- `extraterritorial:` **yes** - The Act is silent on territorial reach, so the Federal Court reads it to apply wherever there is a real and substantial connection to Canada. Connecting factors: where the target audience is, where the content comes from, where the operator is and where the host server is; physical location is not decisive for an organisation that operates through a website. (A.T. v. Globe24h.com, 2017 FC 114, paras. 50-55)  
  <sub>from 2001-01-01 · [primary](https://decision.tcc-cci.gc.ca/fc-cf/decisions/en/218338/1/document.do), 2026-11-14</sub>

## A1 - Enforcement

- `authority:` **Office of the Privacy Commissioner of Canada (OPC)** - Individuals complain to the Privacy Commissioner, who may also open a complaint on reasonable grounds; the Commissioner reports and the complainant may then go to the Federal Court. (PIPEDA ss. 11, 14)  
  <sub>from 2001-01-01 · [primary](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), 2026-11-14</sub>
- [qc] `authority:` **Commission d'accès à l'information (CAI)** - Inquires on its own initiative or on a complaint, which may be anonymous; may demand information from any person; may order protective measures after a confidentiality incident and remedial measures after an inquiry. (PPIPS ss. 81, 81.3, 81.4, 83)  
  <sub>from 2023-09-22 · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- `penalty_ceiling:` **Offence fines only: maximum CAD 10,000 or CAD 100,000 depending on the offence - e.g. for failing to report a breach or notify individuals. The OPC cannot fine** - No administrative penalties. Knowingly failing to retain requested information, to report or record a breach, or obstructing the Commissioner is an offence: fine of up to CAD 10,000 on summary conviction or CAD 100,000 on indictment. (PIPEDA s. 28)  
  <sub>from 2001-01-01 · [primary](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), 2026-11-14</sub>
- `admin_penalties:` **no** - The Act gives the Commissioner no power to impose monetary penalties. (PIPEDA Part 1, Division 2)  
  <sub>from 2001-01-01 · [primary](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), 2026-11-14</sub>
- [qc] `admin_penalties:` **yes** - Imposed by a person the Commission designates, outside its adjudicative divisions, for six kinds of failure: transparency (ss. 7-8), unlawful collection, use, communication, retention or destruction, failure to report an incident, security (s. 10), automated-decision notice (s. 12.1), and personal-information-agent duties. Up to CAD 50,000 for a natural person; otherwise CAD 10 million or 2% of worldwide turnover, whichever is greater. The person may instead give an undertaking to remedy. (PPIPS ss. 90.1, 90.12)  
  <sub>from 2023-09-22 · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- [qc] `penalty_ceiling:` **Penal: CAD 15,000 to 25M or 4% of worldwide turnover (natural persons CAD 5,000 to 100,000), doubled for a subsequent offence. Administrative: CAD 10M or 2% (natural persons CAD 50,000)** - Two tiers: administrative penalties under ss. 90.1-90.12, penal fines under s. 91, doubled on a subsequent offence (s. 92.1). (PPIPS ss. 90.12, 91, 92.1)  
  <sub>from 2023-09-22 · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- `private_right_of_action:` **yes** - After the Commissioner's report, the complainant may apply to the Federal Court (s. 14), which may order compliance and award damages, including for humiliation (s. 16). The bar for damages is high in practice. (ss. 14, 16)  
  <sub>from 2001-01-01 · [primary](https://priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/pipeda-complaints-and-enforcement-process/federal-court-applications-under-pipeda), 2026-11-12</sub>
- [qc] `private_right_of_action:` **yes** - Statutory punitive damages of at least CAD 1,000 where an infringement of a right under the Act (or arts. 35-40 of the Civil Code) is intentional or results from gross fault and causes injury. (PPIPS s. 93.1)  
  <sub>from 2023-09-22 · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- `authority:` **Digital Safety and Data Protection Commission of Canada (Privacy and Consumer Data Commissioner)** - The Digital Safety and Data Protection Commission of Canada, through a Privacy and Consumer Data Commissioner and division; the Commissioner issues notices of contravention with proposed penalties, which the Commission may confirm, vary or cancel. Part 3 depends on Bill C-34 (Safe Social Media Act) receiving assent. (Bill C-36 (first reading), Sch. ss. 2(1), 85, 89, 105-110; s. 52)  
  <sub>**proposed** (c-36, not law) · [primary](https://www.parl.ca/DocumentViewer/en/45-1/bill/C-36/first-reading), 2026-11-14</sub>
- `admin_penalties:` **yes** - For contraventions of listed duties, among them the privacy management program, service-provider protection, purposes, collection limits, consent, disposal, safeguards and breach reporting; not where the organisation followed an approved certification program, is being prosecuted for the same conduct, or shows due diligence. (Bill C-36, Sch. s. 113)  
  <sub>**proposed** (c-36, not law) · [primary](https://www.parl.ca/DocumentViewer/en/45-1/bill/C-36/first-reading), 2026-11-14</sub>
- `penalty_ceiling:` **Administrative: greater of CAD 10M or 3% of gross global revenue per investigation. Offences: CAD 25M or 5% (indictable), CAD 20M or 4% (summary)** - Administrative: greater of CAD 10M or 3% of gross global revenue, for all contraventions found in one investigation. Offences (knowing contravention of breach duties, re-identification rules and similar, or obstruction): indictable, greater of CAD 25M or 5%; summary, greater of CAD 20M or 4%. (Bill C-36, Sch. ss. 114, 145)  
  <sub>**proposed** (c-36, not law) · [primary](https://www.parl.ca/DocumentViewer/en/45-1/bill/C-36/first-reading), 2026-11-14</sub>
- `private_right_of_action:` **yes** - Damages for loss or injury once a Commissioner's finding is final (penalty paid, review lapsed or confirmed, appeal dismissed or lapsed), after a Federal Court finding, under a compliance agreement silent on damages, or after a conviction; within two years of learning of it, in the Federal Court or a provincial superior court. (Bill C-36, Sch. s. 132)  
  <sub>**proposed** (c-36, not law) · [primary](https://www.parl.ca/DocumentViewer/en/45-1/bill/C-36/first-reading), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric** - Knowledge and consent are required for collection, use or disclosure, except where inappropriate; s. 7 lists the exceptions. (PIPEDA Sch. 1, cl. 4.3; s. 7)  
  <sub>from 2001-01-01 · P1/P2 · `PROCEDURAL` · [primary](https://laws-lois.justice.gc.ca/eng/acts/p-8.6/page-7.html), 2026-11-14</sub>
- `default_posture:` **mixed** - Knowledge and consent required (Sch. 1 Principle 4.3). The form varies with the sensitivity of the information and the individual's reasonable expectations: express consent generally where information is likely to be sensitive, implied consent where it is less so; consent may not be obtained by deception. (PIPEDA s. 6.1; Sch. 1 cls. 4.3.4-4.3.6)  
  <sub>from 2001-01-01 · [primary](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), 2026-11-14</sub>
- [qc] `sensitive_consent:` **opt-in-explicit** - Consent to use sensitive information for a secondary purpose must be express. Sensitive means information that, by its nature (medical, biometric or otherwise intimate) or by context, carries a high reasonable expectation of privacy. Commercial or philanthropic prospection is not a consistent purpose. (PPIPS s. 12)  
  <sub>from 2023-09-22 · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- Consent stays the default (s. 15(1)) and is valid only if the purposes, manner, foreseeable consequences, types of information and third parties are explained in plain language at or before it is sought (s. 15(3)-(4)); express unless implied consent is appropriate (s. 15(5)). Purposes must be determined and recorded at or before collection (s. 12(3)). Two consent exceptions: listed business activities a reasonable person would expect (s. 18(1)-(2)), and a legitimate interest that outweighs foreseeable adverse effects, only after a privacy impact assessment and a recorded description the Commission can obtain (s. 18(3)-(5)); neither may be used to influence the individual's behaviour or decisions. A privacy management program is mandatory (s. 9) and must be made available to the Commission on request (s. 10(1)). (Bill C-36 (first reading), PPCDA ss. 9, 10, 12, 15, 18)  
  <sub>**proposed** (c-36, not law) · `PROCEDURAL` · [primary](https://www.parl.ca/DocumentViewer/en/45-1/bill/C-36/first-reading), 2026-12-05</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Collection is limited to what is necessary for the purposes identified, and those purposes must be ones a reasonable person would consider appropriate. (PIPEDA Sch. 1, cl. 4.4, 4.4.1; s. 5(3))  
  <sub>from 2001-01-01 · P1 · `ARCH-DISSOLVES` · [primary](https://laws-lois.justice.gc.ca/eng/acts/p-8.6/page-7.html), 2026-11-14</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Identify purposes before or at collection; no use or disclosure for other purposes without consent** - Purposes are identified at or before collection; information may not be used or disclosed for other purposes without consent or legal requirement. (PIPEDA Sch. 1, cl. 4.2, 4.5)  
  <sub>from 2001-01-01 · P2/P4 · `PROCEDURAL` · `ARCH-SATISFIES` when purpose-binding is enforced by separation (P6) and scoped identifiers (P5) · [primary](https://laws-lois.justice.gc.ca/eng/acts/p-8.6/page-7.html), 2026-11-14</sub>

## A5 - Sensitive categories

- `sensitive_model:` **contextual** - No list of sensitive categories: the form of consent and the level of safeguards scale with the sensitivity of the information in context, with express consent generally expected for sensitive information. (PIPEDA Sch. 1, cl. 4.3.4-4.3.6, 4.7.2)  
  <sub>from 2001-01-01 · P7 · `ARCH-SATISFIES` · [primary](https://laws-lois.justice.gc.ca/eng/acts/p-8.6/page-7.html), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, objection** - Access to one's information and an account of its use and disclosure (cl. 4.9); correction, deletion or addition where inaccuracy or incompleteness is shown (cl. 4.9.5); withdrawal of consent, recorded here as objection (cl. 4.3.8); and disposal of information no longer needed (cl. 4.5.3), the basis for 'erasure'. (PIPEDA Sch. 1, cl. 4.3.8, 4.5.3, 4.9, 4.9.5)  
  <sub>from 2001-01-01 · `PROCEDURAL` · [primary](https://laws-lois.justice.gc.ca/eng/acts/p-8.6/page-7.html), 2026-11-14</sub>
- [qc] `rights:` **access, rectification, erasure, portability, de-indexing, adm** - Access and a copy, with computerised information the person supplied also available in a structured, commonly used format and sendable to an authorised person or body (s. 27); rectification of inaccurate, incomplete or equivocal information, or where collection, communication or keeping is not authorised by law (s. 28; s. 35 provides for an attestation of deletion); cessation of dissemination, de-indexing or re-indexing where dissemination breaks the law or a court order, or causes serious injury that clearly outweighs the public interest (s. 28.1); for decisions based exclusively on automated processing, notice, the factors used and a chance to submit observations to a person who can review the decision (s. 12.1). Reply within 30 days (s. 32). Read in the official consolidation updated to 2026-10-15. The Act has no free-standing deletion right; 'erasure' here rests on ss. 28 and 35. (Act respecting the protection of personal information in the private sector (CQLR c. P-39.1), ss. 12.1, 27, 28, 28.1, 32, 35)  
  <sub>from 2023-09-22 · `PROCEDURAL` · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- `response_days:` **30** - With due diligence and not later than thirty days after receipt; extendable by up to thirty more days on listed grounds, with notice inside the first thirty. (PIPEDA s. 8(3)-(4))  
  <sub>from 2001-01-01 · [primary](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), 2026-11-14</sub>
- [qc] `response_days:` **30** - In writing, promptly and no later than 30 days after receipt; silence past 30 days is deemed a refusal. The Act sets no extension. Corrects the suite's '10-day extension', which belongs to the public-sector Access Act. (PPIPS s. 32)  
  <sub>from 2023-09-22 · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- Data mobility: on request, and as soon as feasible, an organisation must disclose the individual's personal information to another organisation, but only where both are subject to a data-mobility framework set by regulation; Division 1.2 enforcement amendments accompany it. Enacted by S.C. 2026, c. 3 (assent 2026-03-26); the Justice Laws consolidation lists ss. 10.4-10.6 among amendments not in force. Narrower than Law 25 or GDPR portability; aimed first at open banking. (PIPEDA ss. 10.4-10.6 (2026, c. 3, ss. 389-397), not in force)  
  <sub>**enacted, commencement not fixed** · `PROCEDURAL` · [primary](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), 2026-11-14</sub>
- `rights:` **access, rectification, erasure, portability, adm** - Access (s. 63(1)) with an explanation of automated decisions and a right to make representations (s. 63(4)-(6)); correction (s. 71(1)); disposal on written request in listed cases (s. 54(1)); mobility between designated organisations, subject to regulations (s. 72(1)); withdrawal of consent (s. 17(1)). Access answered within 30 days, extendable by 30 (s. 67). No general objection right was found, so 'objection' is dropped from the earlier list. (Bill C-36, Sch. ss. 17, 54, 63, 67, 71, 72)  
  <sub>**proposed** (c-36, not law) · [primary](https://www.parl.ca/DocumentViewer/en/45-1/bill/C-36/first-reading), 2026-11-14</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Information no longer required for the identified purposes should be destroyed, erased or made anonymous, under guidelines and procedures the organisation sets. (PIPEDA Sch. 1, cl. 4.5.3)  
  <sub>from 2001-01-01 · P4 · `ARCH-SATISFIES` · `ARCH-DISSOLVES` when data is held only in anonymized or aggregate form · [primary](https://laws-lois.justice.gc.ca/eng/acts/p-8.6/page-7.html), 2026-11-14</sub>

## A8 - Breach notification

- `clock_model:` **promptness-standard** - Report to the Commissioner and notify affected individuals as soon as feasible after determining that a breach has occurred; keep a record of every breach. (PIPEDA ss. 10.1(2), (6), 10.3)  
  <sub>from 2001-01-01 · `PROCEDURAL` · `ARCH-DISSOLVES` when holdings are minimized or commitment-only (the threshold is a function of what was held) · [primary](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), 2026-11-14</sub>
- `threshold:` **Real risk of significant harm (RROSH); factors: sensitivity of the information and probability of misuse** - Significant harm includes bodily harm, humiliation, damage to reputation or relationships, financial loss, identity theft and damage to property. The Act names two factors, sensitivity and probability of misuse, plus any prescribed factor; the earlier wording of this cell listed factors that are not in the Act. (PIPEDA s. 10.1(1), (7), (8))  
  <sub>from 2001-01-01 · [primary](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), 2026-11-14</sub>
- `threshold_kind:` **risk** - The test is harm or risk; no headcount limb decides whether a breach is notifiable. (PIPEDA s. 10.1(1), (7), (8))  
  <sub>from 2001-01-01 · [primary](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), 2026-11-14</sub>
- [qc] `clock_model:` **promptness-standard** - On cause to believe an incident occurred, take reasonable measures to reduce the risk of injury and prevent recurrence. Where there is a risk of serious injury, notify the CAI and each affected person promptly; the CAI may order notice. Notice to individuals may be deferred while it could hamper an investigation. (PPIPS s. 3.5)  
  <sub>from 2023-09-22 · `PROCEDURAL` · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- [qc] `threshold:` **Risk of serious injury; a confidentiality-incident register is kept for all incidents regardless of threshold** - Assessed on the sensitivity of the information, the anticipated consequences of its use and the likelihood of injurious use, after consulting the person in charge of protection. Every incident goes in the register, which the CAI may request. (PPIPS ss. 3.5, 3.7, 3.8)  
  <sub>from 2023-09-22 · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- [qc] `threshold_kind:` **risk** - The test is harm or risk; no headcount limb decides whether a breach is notifiable. (PPIPS ss. 3.5, 3.7, 3.8)  
  <sub>from 2023-09-22 · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- `clock_start:` **determination** - The report is due as soon as feasible after the organization determines that the breach occurred and poses a real risk of significant harm. (PIPEDA s. 10.1(2))  
  <sub>from 2001-01-01 · [primary](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), 2026-11-14</sub>

## A9 - Children

- `age_source:` **guidance** - No age in the Act. The Commissioner's position, applied to complaints, is that consent must come from a parent or guardian for anyone unable to give meaningful consent, which in all but exceptional circumstances includes anyone under 13. (OPC, Guidelines for obtaining meaningful consent (2018; applied from 2019-01-01))  
  <sub>from 2001-01-01 · `PROCEDURAL` · [primary](https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/p_principle/principles/p_consent/), 2026-11-14</sub>
- `child_age:` **13** - Regulator guidance, not statute: under 13, parental or guardian consent except in exceptional circumstances; older minors may consent if the process is adapted to their maturity. (OPC, Guidelines for obtaining meaningful consent)  
  <sub>from 2001-01-01 · [primary](https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/p_principle/principles/p_consent/), 2026-11-14</sub>
- [qc] `age_source:` **statutory** - Information about a minor under 14 may not be collected from the minor without the consent of the person with parental authority or the tutor, unless collection is clearly for the minor's benefit. (PPIPS s. 4.1)  
  <sub>from 2023-09-22 · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- [qc] `child_age:` **14** - For a minor under 14, consent is given by the person having parental authority or the tutor. The prose record carried no Quebec age: 'no statutory threshold' was true of PIPEDA only. (ss. 4.1, 14)  
  <sub>from 2023-09-22 · [primary](https://www.publicationsduquebec.gouv.qc.ca/fileadmin/gazette/pdf_encrypte/gaz_entiere/2202-A.pdf), 2026-11-12</sub>

## A10 - Cross-border transfer

- `transfer_model:` **accountability** - An organisation remains responsible for information it transfers to a third party for processing and must use contractual or other means to ensure a comparable level of protection. No adequacy or approval mechanism. (PIPEDA Sch. 1, cl. 4.1.3)  
  <sub>from 2001-01-01 · P6 · `PROCEDURAL` · `ARCH-DISSOLVES` when processing is local-only or data is non-personal before transfer · [primary](https://laws-lois.justice.gc.ca/eng/acts/p-8.6/page-7.html), 2026-11-14</sub>
- [qc] Before communicating personal information outside Quebec, or entrusting it to someone outside Quebec, conduct a privacy impact assessment weighing sensitivity, purposes, protection measures including contractual ones, and the destination's legal framework. Communicate only if the assessment shows adequate protection, under a written agreement. (PPIPS s. 17)  
  <sub>from 2023-09-22 · `PROCEDURAL` · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- The bill sets no rule specific to transfers outside Canada. An organization stays accountable for personal information under its control, including information a service provider handles for it (s. 7), may transfer it to a service provider without consent (s. 19), and must ensure by contract or otherwise that the service provider gives equivalent protection (s. 11(1)). A service provider that uses the information for any other purpose takes on all of the Part 1 obligations (s. 11(2)). (Bill C-36 (first reading), PPCDA ss. 7, 11, 19)  
  <sub>**proposed** (c-36, not law) · [primary](https://www.parl.ca/DocumentViewer/en/45-1/bill/C-36/first-reading), 2026-12-05</sub>
- [qc] `transfer_assessment:` **yes** - A privacy impact assessment before communicating or entrusting personal information outside Quebec; communication only if it shows adequate protection, under a written agreement. (PPIPS s. 17)  
  <sub>from 2023-09-22 · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
- `transfer_assessment:` **no** - No statutory assessment before transfer: the organisation stays accountable and uses contractual or other means for comparable protection. (PIPEDA Sch. 1, cl. 4.1.3)  
  <sub>from 2001-01-01 · [primary](https://laws-lois.justice.gc.ca/eng/acts/p-8.6/page-7.html), 2026-11-14</sub>

## A11 - Security safeguards

- `standard:` **principles** - Safeguards appropriate to the sensitivity of the information, against loss, theft and unauthorised access, disclosure, copying, use or modification, using physical, organisational and technological measures. (PIPEDA Sch. 1, cl. 4.7-4.7.3)  
  <sub>from 2001-01-01 · P7 · `ARCH-SATISFIES` · [primary](https://laws-lois.justice.gc.ca/eng/acts/p-8.6/page-7.html), 2026-11-14</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** - The Act imposes no privacy impact assessment duty; accountability (Sch. 1 Principle 4.1) requires policies and practices only. The OPC recommends assessments for significant new projects as guidance. (PIPEDA Sch. 1 Principle 4.1)  
  <sub>from 2001-01-01 · [primary](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), 2026-11-14</sub>
- [qc] `dpia_model:` **mandatory-triggered** - Mandatory for any project to acquire, develop or overhaul an information system or electronic service delivery system involving personal information, and before any communication outside Quebec. The person in charge of protection is consulted from the outset; the assessment is proportionate to sensitivity, purposes, quantity, distribution and medium. Correction: the suite cited 'Art. 63.5', which is the public-sector Access Act, and listed triggers and a CAI-consultation step that the private-sector Act does not contain. (PPIPS ss. 3.3, 17)  
  <sub>from 2023-09-22 · `PROCEDURAL` · [primary](https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf), 2026-11-14</sub>
