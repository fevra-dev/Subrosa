# Record: Malaysia - PDPA

> **GENERATED** from `taxonomy/data/my-pdpa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `my-pdpa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `my-pdpa` | Personal Data Protection Act 2010 (Act 709) + PDP (Amendment) Act 2024 (Act A1727 — royal assent Oct 9 2024, gazetted Oct 17 2024, in force in three phases: Jan 1 / Apr 1 / Jun 1 2025) + Commissioner's Guidelines (2025): Data Breach Notification · DPO Appointment · Cross-Border Personal Data Transfer (No. 3/2025, issued Apr 29 2025) - The principal Act read in the Commissioner of Law Revision reprint as at 1 July 2023, on a copy; Act A1727 read in its gazetted text, on a copy. Phase dates come from secondary sources. | in force 2025-06-01 | 2026-11-14 ([source](https://aipalync.org/document/view/103)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Commissioner's guidelines under Act A1727 | Second tranche issued 2026-04-30: DPIA, Data Protection by Design, Automated Decision-Making and Profiling. Data-portability guideline still to come | 2026-11-12 ([source](https://www.roedl.com/en/insights/malaysia-new-personal-data-protection-guidelines/)) |
| State of the 2024 amendment's transfer and breach rules | Cross-border rules in force 2025-04-01 (transfer guidelines 2025-04-29 require a transfer impact assessment); breach notification under s. 12B operative 2025-06-01. | 2026-11-12 ([source](https://www.dlapiperdataprotection.com/?c=MY)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - Besides persons established in Malaysia, the Act applies to a person not established there who uses equipment in Malaysia to process personal data otherwise than for transit. Data processed wholly outside Malaysia is excluded unless intended for further processing in Malaysia. Recorded as true on the equipment limb; previously false. (PDPA ss. 2(2), 3(2))  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- `scope:` **Processing of personal data in commercial transactions; federal and state governments excluded** - Any person who processes, or controls or authorises the processing of, personal data in respect of commercial transactions. The Federal and State Governments are excluded. Read in the official reprint as at 1 July 2023, on a third-party host, together with Amendment Act A1727. (PDPA ss. 2(1), 3(1))  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- Processing of personal data in respect of **commercial transactions**; Federal/State Governments excluded. 2024 Amendment renames "data user" → **"data controller"** and extends direct obligations to **data processors** (security). Extraterritorial reach: limited (established-in-Malaysia or equipment-in-Malaysia model).  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **no** - The Act gives data subjects no civil right to compensation. Remedies run through complaints to the Commissioner, enforcement notices and the Appeal Tribunal, and criminal offences; the 2024 amendment adds none. (PDPA ss. 102-109; Act A1727)  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- `authority:` **Personal Data Protection Commissioner** - The Personal Data Protection Commissioner, appointed by the Minister, enforces the Act and monitors compliance. (PDPA ss. 47-48)  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- `penalty_ceiling:` **RM 1,000,000 and 3 years imprisonment for breach of the Data Protection Principles** - Contravening the Personal Data Protection Principles: fine of up to RM 1,000,000, imprisonment of up to three years, or both, raised from RM 300,000 and two years by the 2024 amendment and extended to data processors for the Security Principle. Failing to notify a breach: up to RM 250,000 or two years. (PDPA ss. 5(2), 12B (as amended by Act A1727))  
  <sub>from 2025-06-01 · [primary](https://christopherleeong.com/wp-content/uploads/2024/12/PDPA-Amendment-Act-A1727.pdf), 2026-11-14</sub>
- Personal Data Protection Commissioner (JPDP/PDPD). Penalties (web-verified): Data Protection Principles breaches raised **RM300,000 → RM1,000,000** and imprisonment **2 → 3 years** (A1727). Private right of action: *not located*.  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **consent-centric** - Personal data other than sensitive data may not be processed without consent, subject to listed exceptions such as contract performance and legal obligation. (PDPA s. 6(1)-(2))  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- `default_posture:` **opt-in** - A data controller may not process personal data unless the data subject has consented, subject to listed necessity exceptions; sensitive personal data needs explicit consent. (PDPA ss. 6(1)-(2), 40(1)(a))  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- `sensitive_consent:` **opt-in-explicit** - Sensitive personal data may be processed only with explicit consent or under a listed exception such as employment law, vital interests, medical purposes or legal proceedings. (PDPA s. 40)  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- `basis_model:` consent-centric — General Principle requires consent unless a listed necessity ground applies (contract, legal obligation, vital interests, justice, public functions). Seven Personal Data Protection Principles structure the Act (General; Notice & Choice; Disclosure; Security; Retention; Data Integrity; Access). Sensitive personal data: explicit consent. Tag: `PROCEDURAL`.  
  <sub>from 2025-06-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Processing must be for a lawful purpose directly related to an activity of the controller, and the data must be adequate but not excessive in relation to that purpose. (PDPA s. 6(3))  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- `test_type:` necessity — personal data must not be excessive in relation to purpose. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2025-06-01 · P1 · `ARCH-DISSOLVES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Notice and Choice fixes the purpose set; no disclosure for another purpose without consent** - Written notice sets out the purposes and classes of third parties; without consent, data may not be disclosed for another purpose or to parties outside those classes. (PDPA ss. 7, 8)  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- Notice & Choice fixes the purpose set; Disclosure Principle bars other-purpose disclosure without consent. P2. Tag: `PROCEDURAL`.  
  <sub>from 2025-06-01 · P2 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** (PDPA ss. 4, 40)  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- `categories:` **health, political-opinions, religious-beliefs, criminal-data, biometric** - Physical or mental health or condition; political opinions; religious beliefs or other beliefs of a similar nature; the commission or alleged commission of an offence; biometric data, added by the 2024 amendment; and any other category the Minister prescribes. (PDPA s. 4 'sensitive personal data' (as amended by Act A1727))  
  <sub>from 2025-06-01 · [primary](https://christopherleeong.com/wp-content/uploads/2024/12/PDPA-Amendment-Act-A1727.pdf), 2026-11-14</sub>
- `sensitive_model:` prohibitive-list (consent-escalation form): physical/mental health; political opinions; religious or similar beliefs; commission/alleged commission of an offence; **+ biometric data (added by A1727, web-verified — "personal data resulting from technical processing of physical, physiological or behavioural characteristics")**. Explicit consent required. Tag: `PROCEDURAL`.  
  <sub>from 2025-06-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, portability, objection** - Access and a copy (ss. 30-31); correction (ss. 34-35); withdrawal of consent (s. 38); to stop processing likely to cause unwarranted substantial damage or distress (s. 42) and to stop direct marketing (s. 43), recorded together as objection; transmission of one's data to another controller where technically feasible (s. 43A, added in 2024). (PDPA ss. 30-35, 38, 42, 43, 43A)  
  <sub>from 2025-06-01 · [primary](https://christopherleeong.com/wp-content/uploads/2024/12/PDPA-Amendment-Act-A1727.pdf), 2026-11-14</sub>
- `response_days:` **21** - Access and correction requests: not later than twenty-one days from receipt; where that is not possible, notice before the deadline and full compliance within fourteen further days. (PDPA ss. 31, 35)  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- Access + correction (Act 709 principles) `[section anchors UNVERIFIED]`; consent withdrawal; direct-marketing cessation. **Data portability: NEW from June 1 2025 (A1727, web-verified)** — direct controller-to-controller transmission on request, subject to technical feasibility and format compatibility. Tag: `PROCEDURAL`.  
  <sub>from 2025-06-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Personal data may not be kept longer than necessary for its purpose, and the controller must take all reasonable steps to destroy or permanently delete it once no longer required. (PDPA s. 10)  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- Retention Principle: no longer than necessary; reasonable steps to destroy or permanently delete thereafter. P4. Tag: `ARCH-SATISFIES`.  
  <sub>from 2025-06-01 · P4 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - Commissioner: as soon as practicable and no later than 72 hours; missing items may follow in phases within 30 days; a late notice must give reasons with evidence (timeline, internal communications). Affected data subjects: without unnecessary delay and no later than 7 days after the Commissioner notification. A notification counts only once the Commissioner confirms receipt. The duty is the controller's; processors must be bound by contract to tell the controller promptly and help. (PDPA s. 12B; DBN Guideline paras. 6.1, 7.3, 7.5, 7.7, 9.1, 12)  
  <sub>from 2025-06-01 · [primary](https://www.maicsa.org.my/media/9930/technical_announcements_250228_1_4.pdf), 2026-11-14</sub>
- `authority_deadline_hours:` **72** - 72 hours. Para 6.1 runs it from the occurrence of the breach, but the worked examples in para 6.2 start it when the controller is informed, realises the mistake or confirms the compromise. Design to the earlier reading. (DBN Guideline paras. 6.1-6.2) `[VERIFY - The 72 hours is set by the Commissioner's guideline, not the Act (s. 12B: as soon as practicable). Para 6.1 runs it from the occurrence of the breach (selepas berlakunya); the para 6.2 examples run it from awareness or confirmation.]`  
  <sub>from 2025-06-01 · [primary](https://www.maicsa.org.my/media/9930/technical_announcements_250228_1_4.pdf), 2026-11-14</sub>
- `clock_start:` **occurrence** - Para 6.1 runs the 72 hours from the occurrence of the breach. The worked examples in para 6.2 start later, when the controller is informed, realises the mistake or confirms the compromise. The earlier reading is recorded. (DBN Guideline paras. 6.1-6.2) `[VERIFY - The 72 hours is set by the Commissioner's guideline, not the Act (s. 12B: as soon as practicable). Para 6.1 runs it from the occurrence of the breach (selepas berlakunya); the para 6.2 examples run it from awareness or confirmation.]`  
  <sub>from 2025-06-01 · [primary](https://www.maicsa.org.my/media/9930/technical_announcements_250228_1_4.pdf), 2026-11-14</sub>
- `stage notification -> authority` (trigger + **72 h**) - As soon as practicable and no later than 72 hours; missing items may follow in phases within 30 days. (DBN Guideline paras. 6.1-6.2) `[VERIFY - The 72 hours is set by the Commissioner's guideline, not the Act (s. 12B: as soon as practicable). Para 6.1 runs it from the occurrence of the breach (selepas berlakunya); the para 6.2 examples run it from awareness or confirmation.]`  
  <sub>from 2025-06-01 · [primary](https://www.maicsa.org.my/media/9930/technical_announcements_250228_1_4.pdf), 2026-11-14</sub>
- `stage notification -> individuals` (authority:notification + **168 h**) - Affected people: without unnecessary delay and no later than 7 days after the notification to the Commissioner. (PDPA s. 12B; DBN Guideline paras. 6.1, 7.3, 7.5, 7.7, 9.1, 12) `[VERIFY - The 7 days is set by the Commissioner's guideline, not the Act (s. 12B: without unnecessary delay).]`  
  <sub>from 2025-06-01 · [primary](https://www.maicsa.org.my/media/9930/technical_announcements_250228_1_4.pdf), 2026-11-14</sub>
- `clock_model:` **fixed-clock (web-verified, from June 1 2025):** notify the Commissioner as soon as practicable and **no later than 72 hours** from becoming aware of the breach; notify affected individuals **without unnecessary delay where significant harm is likely** (Commissioner's Guidelines, 2025). Pre-2024 the Act had no breach duty. Tag: duty `PROCEDURAL`.  
  <sub>from 2025-06-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- The Act requires a controller to notify the Commissioner of a personal data breach as soon as practicable, and affected data subjects without unnecessary delay where significant harm is likely. It states no number of hours; the 72-hour figure comes from the Commissioner's guideline, read on 2026-11-14 (see the A8 clock cells). (PDPA s. 12B (inserted by Act A1727))  
  <sub>from 2025-06-01 · [primary](https://christopherleeong.com/wp-content/uploads/2024/12/PDPA-Amendment-Act-A1727.pdf), 2026-11-14</sub>
- `threshold:` **Significant harm (five listed tests, including more than 1,000 data subjects); individuals on the same tests without the scale limb** - Commissioner: breaches that cause or are likely to cause significant harm, meaning the data could cause physical harm, financial loss, credit damage or loss of property; be misused for illegal purposes; is sensitive personal data; could enable identity fraud with other information; or affects more than 1,000 data subjects. Individuals: the same tests without the scale limb; encrypted, unintelligible data needs no individual notice. Keep a register of every breach, notified or not, for at least two years. (DBN Guideline paras. 5.1-5.4, 8.1-8.3, 14.1)  
  <sub>from 2025-06-01 · [primary](https://www.maicsa.org.my/media/9930/technical_announcements_250228_1_4.pdf), 2026-11-14</sub>
- `threshold_kind:` **risk-or-scale** - A harm or risk test with a headcount limb among the alternatives, so the clock reaches serious breaches whatever their size. (DBN Guideline paras. 5.1-5.4, 8.1-8.3, 14.1)  
  <sub>from 2025-06-01 · [primary](https://www.maicsa.org.my/media/9930/technical_announcements_250228_1_4.pdf), 2026-11-14</sub>

## A9 - Children

- `age_source:` **statutory** - The Act's definition of 'relevant person' sets the age at which a parent or guardian acts for a data subject. (PDPA s. 4 'relevant person')  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- `child_age:` **18** - For a data subject below eighteen, the relevant person is the parent, guardian or person with parental responsibility. (PDPA s. 4 'relevant person')  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- No statutory age threshold or child-consent regime — *not located*. Tag: —.  
  <sub>from 2025-06-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Since the 2024 amendment, the Minister's whitelist is gone: a controller may transfer where the destination has a law substantially similar to the Act or ensures an adequate level of protection, or under an exception such as consent, contract necessity, legal proceedings, vital interests, or reasonable precautions and due diligence. (PDPA s. 129(2)-(3), as amended by Act A1727 s. 12) `[VERIFY - The amending Act was read as amending instructions; the consolidated s. 129 after amendment was not read. Commencement on 2025-04-01 comes from a secondary source.]`  
  <sub>from 2025-06-01 · [primary](https://christopherleeong.com/wp-content/uploads/2024/12/PDPA-Amendment-Act-A1727.pdf), 2026-11-14</sub>
- `transfer_model:` **receiving-jurisdiction assessment (whitelist removed)** — A1727 removed the s. 129 ministerial whitelist `[UNVERIFIED at section level]`. **CBPDT Guidelines No. 3/2025 (Apr 29 2025; contents web-verified 2026-07-17):** transfer permitted where the destination has law **substantially similar** to the PDPA, or ensures protection **at least equivalent**, or under enumerated exceptions — a risk-based assessment model replacing the whitelist. Tag: `PROCEDURAL`.  
  <sub>from 2025-06-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A11 - Security safeguards

- `standard:` **principles** - Practical steps to protect personal data from loss, misuse, modification and unauthorised access or disclosure. Since the 2024 amendment the Security Principle binds data processors directly. (PDPA ss. 5(1A), 9)  
  <sub>from 2025-06-01 · [primary](https://christopherleeong.com/wp-content/uploads/2024/12/PDPA-Amendment-Act-A1727.pdf), 2026-11-14</sub>
- Security Principle: practical protective steps; A1727 extends security obligations **directly to data processors** (web-verified). **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2025-06-01 · P7 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** - Neither the Act nor the 2024 amendment requires an impact assessment. (PDPA (Act 709); Act A1727) `[VERIFY - The Commissioner issued a DPIA guideline on 2026-04-30 (reported in a secondary source); whether it binds was not checked.]`  
  <sub>from 2025-06-01 · [primary](https://aipalync.org/document/view/103), 2026-11-14</sub>
- `dpia_model:` none in the Act. **DPO mandatory from June 1 2025 (web-verified)** for controllers *and* processors meeting thresholds: **>20,000 data subjects; or >10,000 sensitive-data subjects; or regular and systematic monitoring** — Commissioner notified of appointments. (Governance-roles fact — parked for the v1.1 A1 field.) Tag: `PROCEDURAL`.  
  <sub>from 2025-06-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- Since 2026-04-30 there is a Commissioner's **DPIA Guideline** (with a template; review after significant change or at least every two years), alongside guidelines on Data Protection by Design (voluntary) and Automated Decision-Making and Profiling. The Act itself still mandates no DPIA; whether the DPIA Guideline binds was not confirmed.  
  <sub>from 2025-06-01 · [secondary](https://hlc.com/en/publications/malaysia-issues-three-data-protection-risk-management-guides), 2026-11-12</sub>
- Controllers and processors must appoint one or more data protection officers and notify the Commissioner of the appointment. (PDPA s. 12A (inserted by Act A1727))  
  <sub>from 2025-06-01 · [primary](https://christopherleeong.com/wp-content/uploads/2024/12/PDPA-Amendment-Act-A1727.pdf), 2026-11-14</sub>
