# Record: India - DPDPA

> **GENERATED** from `taxonomy/data/in-dpdpa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `in-dpdpa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `in-dpdpa` | Digital Personal Data Protection Act, 2023 (Act No. 22 of 2023); assent Aug 11 2023 · DPDP Rules, 2025 (MeitY, notified Nov 14 2025) | in force 2025-11-13 | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |
| `phase3` | DPDP Act substantive provisions (ss. 3-17, penalties, cross-border) and DPDP Rules 2025 rr. 3, 5-16, 22-23 | enacted 2025-11-13 · in force 2027-05-13 | 2026-11-13 ([source](https://amlegals.com/dpdp-rules-notified-immediate-actions/)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| DPDP Rules phase-in | Phase 1 (Board, definitions) 2025-11-13; Phase 2 (Consent Manager registration) 2026-11-13; Phase 3 (all substantive duties on Data Fiduciaries, rights, breach, children, penalties) 2027-05-13. Sources differ by one day on the notification date (13 or 14 November 2025). Until Phase 3 the IT Act s. 43A regime still applies. | 2026-11-12 ([source](https://amlegals.com/dpdp-rules-notified-immediate-actions/)) |

**Distinctive:** the only modeled regime with a **statutory ban on behavioral tracking and targeted advertising directed at children** (§ 9) — this moves the A9 floor from convergent guidance to statute.

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - Applies to processing outside India in connection with offering goods or services to Data Principals in India. (DPDP Act s. 3(b))  
  <sub>from 2025-11-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- `scope:` **Data Fiduciaries processing digital personal data** - Processing of digital personal data in India, including data collected on paper and later digitised. Personal or domestic use, and data the Data Principal or a legal duty has made public, are excluded. Read in the India Code text as on 2025-11-19. (DPDP Act s. 3)  
  <sub>from 2025-11-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- Data Fiduciaries processing digital personal data. **§ 10 — Significant Data Fiduciaries:** Central Government may designate by volume, sensitivity, national-security implication — attracting additional obligations (periodic DPIA, audits, DPO). Extraterritorial reach: **s. 3(b)** (web-verified 2026-07-17) — processing outside India in connection with offering goods or services to Data Principals within India.  
  <sub>from 2025-11-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Rules 1, 2 and 17-21 in force on publication; rule 4 (Consent Managers) one year later; rules 3, 5-16, 22 and 23 eighteen months after publication. Transfers abroad may be subjected by Government order to requirements on making data available to a foreign State or entities under its control. (DPDP Rules 2025 rr. 1(2)-(4), 15) `[VERIFY - Read from a copy of the Gazette notification (G.S.R. 846(E), 13 November 2025) on a non-government host; the e-Gazette and MeitY copies could not be fetched.]`  
  <sub>from 2027-05-13 · [primary](https://dpdpa.com/DPDP_Rules_2025_English_only.pdf), 2026-11-14</sub>

## A1 - Enforcement

- `private_right_of_action:` **no** - The Act gives Data Principals no right to compensation; grievances go to the fiduciary and then the Board, civil courts have no jurisdiction over matters the Board may decide, and penalties are paid to the Consolidated Fund of India. (DPDP Act ss. 13, 34, 39)  
  <sub>from 2025-11-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- `authority:` **Data Protection Board of India** - The Data Protection Board of India, a body corporate established by notification, receives breach intimations and complaints, issues directions and imposes penalties. (DPDP Act ss. 18-19, 27)  
  <sub>from 2025-11-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- `penalty_ceiling:` **INR 250 crore (security safeguards); INR 200 crore (breach notification, children's data); INR 150 crore (Significant Data Fiduciary duties); INR 50 crore otherwise** - Amounts are ceilings set in the Schedule, imposed by the Board after a hearing. After two or more penalties the Central Government may order a fiduciary's services blocked. (DPDP Act ss. 33, 37 and Schedule)  
  <sub>from 2025-11-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- Data Protection Board of India (**DPBI**). Penalties: up to **INR 250 Cr (~USD 30M) per breach per instance**, scaled by category. Private right of action: *not located*.  
  <sub>from 2025-11-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases** - Processing needs either consent or one of nine listed legitimate uses, and must serve a lawful purpose. (DPDP Act ss. 4, 7)  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- `default_posture:` **opt-in** - Consent must be free, specific, informed, unconditional and unambiguous, given by clear affirmative action after notice, and as easy to withdraw as to give; the fiduciary must be able to prove it. (DPDP Act ss. 5, 6)  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- `sensitive_consent:` **none** - The Act defines no sensitive category, so no stricter consent rule applies to any class of data. (DPDP Act s. 2)  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- `basis_model:` enumerated-bases (two-track): **§ 4** — consent, or enumerated "legitimate uses." Sensitive-category escalation: **none — the Act defines no special-category tier** `[UNVERIFIED — the Act's single-tier design (all "digital personal data") is its known structure but the absence is not stated in suite sources; confirm]`. Children (§ 9) are the escalation class instead. Tag: `PROCEDURAL`.  
  <sub>from 2027-05-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Consent covers only such personal data as is necessary for the specified purpose. (DPDP Act s. 6(1))  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- `test_type:` necessity. **§ 8(3):** a Data Fiduciary shall ensure personal data collected is limited to what is necessary for the specified purpose. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2027-05-13 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Personal data processed only for the purposes for which it was collected** - Notice states the purpose; consent is limited to that specified purpose, and data is erased once the purpose is no longer served. (DPDP Act ss. 5, 6(1), 8(7))  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- **§ 6:** personal data processed only for the purposes for which it was collected ("§ 6(1) purpose limitation" per the source quick-select). P2. Tag: `PROCEDURAL` + `ARCH-SATISFIES`.  
  <sub>from 2027-05-13 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **contextual** - No sensitive-data category. Heightened duties attach instead to children's data and to Significant Data Fiduciaries, which the Government designates by factors including the sensitivity of data processed. (DPDP Act ss. 9, 10)  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- `sensitive_model:` **none** — single-tier by design (see A2) `[UNVERIFIED — DPDP Rules 2025 (notified Nov 14 2025) reported without sensitivity tiering; confirm against Rules text]`. The protective escalations run through § 9 (children) and § 10 (SDF designation) instead of data categories.  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure** - A summary of the data processed and the recipients (s. 11); correction, completion, updating and erasure (s. 12); grievance redressal, to be exhausted before going to the Board (s. 13); nomination of a person to act on death or incapacity (s. 14). No portability or objection right. (DPDP Act ss. 11-14)  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- `response_days:` **90** - Grievances answered within a reasonable period not exceeding 90 days, with measures in place to meet it; the means of making rights requests must be published prominently on the website or app. The Rules set no shorter clock for access or correction. (DPDP Rules 2025 r. 14(1), (3)) `[VERIFY - Read from a copy of the Gazette notification (G.S.R. 846(E), 13 November 2025) on a non-government host; the e-Gazette and MeitY copies could not be fetched.]`  
  <sub>from 2027-05-13 · [primary](https://dpdpa.com/DPDP_Rules_2025_English_only.pdf), 2026-11-14</sub>
- **§§ 11–14** (web-verified 2026-07-17): access to a summary of data + processing activities (s. 11) · correction, completion, updating, erasure (s. 12) · grievance redressal (s. 13) · nomination (s. 14). Response clocks live in the DPDP Rules 2025 (Phase 3, May 13 2027). Tag: `PROCEDURAL`.  
  <sub>from 2027-05-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - A fiduciary must erase personal data when consent is withdrawn or as soon as it is reasonable to assume the purpose is no longer served, unless law requires retention. (DPDP Act s. 8(7))  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- **§ 8(7):** personal data shall not be retained beyond the period necessary for the specified purpose; **delete upon purpose fulfillment or consent withdrawal** (subject to legal retention obligations). P4. Tag: `ARCH-SATISFIES` (TTL keyed to purpose + consent-state is direct performance).  
  <sub>from 2027-05-13 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Erase personal data once the purpose is no longer served, unless law requires retention. For large e-commerce (2 crore users), online gaming (50 lakh) and social media (2 crore) platforms, the purpose is taken as served three years after the user's last engagement, with 48 hours' notice before erasure. Separately, every Data Fiduciary keeps personal data, associated traffic data and processing logs for at least one year from processing for the State purposes in the Seventh Schedule. (DPDP Rules 2025 r. 8(1)-(3); Third and Seventh Schedules) `[VERIFY - Read from a copy of the Gazette notification (G.S.R. 846(E), 13 November 2025) on a non-government host; the e-Gazette and MeitY copies could not be fetched.]`  
  <sub>from 2027-05-13 · `ARCH-MANDATES` · [primary](https://dpdpa.com/DPDP_Rules_2025_English_only.pdf), 2026-11-14</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - Two steps to the Board: intimation without delay, then a detailed report within 72 hours of becoming aware, or a longer period the Board allows on written request. The report covers the facts, mitigation, findings on who caused the breach, remedial measures and the notices sent. Each affected Data Principal is told without delay, in plain language, through their account or registered channel, of the breach, its likely consequences, the mitigation, protective steps they can take and a contact. (DPDP Act s. 8(6); DPDP Rules 2025 r. 7(1)-(2)) `[VERIFY - Read from a copy of the Gazette notification (G.S.R. 846(E), 13 November 2025) on a non-government host; the e-Gazette and MeitY copies could not be fetched.]`  
  <sub>from 2027-05-13 · [primary](https://dpdpa.com/DPDP_Rules_2025_English_only.pdf), 2026-11-14</sub>
- `authority_deadline_hours:` **72** - Detailed report to the Board within 72 hours of becoming aware of the breach; the Board may allow longer on written request. An intimation without delay precedes it. (DPDP Rules 2025 r. 7(2)(b)) `[VERIFY - Read from a copy of the Gazette notification (G.S.R. 846(E), 13 November 2025) on a non-government host; the e-Gazette and MeitY copies could not be fetched.]`  
  <sub>from 2027-05-13 · [primary](https://dpdpa.com/DPDP_Rules_2025_English_only.pdf), 2026-11-14</sub>
- **s. 8(6)** (web-verified 2026-07-17): **dual intimation — the Board and each affected Data Principal.** Clocks live in the DPDP Rules 2025 (notified Nov 14 2025; operative at Phase 3, May 13 2027) `[rule-level anchor UNVERIFIED — confirm]`. `clock_model:` pending Rules. Tag: duty `PROCEDURAL`.  
  <sub>from 2027-05-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- The Act requires intimation of a personal data breach to the Board and to each affected Data Principal in the prescribed form and manner; it states no number of hours. The 72-hour figure is in the DPDP Rules 2025, which were not read. (DPDP Act s. 8(6))  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- `threshold:` **Any personal data breach** - Every personal data breach is reported to the Board and to each affected Data Principal; there is no harm threshold. (DPDP Act s. 8(6); DPDP Rules 2025 r. 7) `[VERIFY - Read from a copy of the Gazette notification (G.S.R. 846(E), 13 November 2025) on a non-government host; the e-Gazette and MeitY copies could not be fetched.]`  
  <sub>from 2027-05-13 · [primary](https://dpdpa.com/DPDP_Rules_2025_English_only.pdf), 2026-11-14</sub>

## A9 - Children

- `age_source:` **statutory** - The Act defines a child. (DPDP Act s. 2(f))  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- `child_age:` **18** - A child is an individual who has not completed eighteen years. Processing needs verifiable consent of a parent or guardian; tracking, behavioural monitoring and advertising targeted at children are prohibited, subject to prescribed exemptions. (DPDP Act ss. 2(f), 9)  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- **Under 18** (§ 9): verifiable parental/guardian consent; **statutory prohibition on behavioral tracking and targeted advertising directed at children**; same protections for persons with disabilities via guardians. Highest statutory threshold among modeled regimes (ties LGPD/POPIA) and the only statutory ad-tracking ban. Tag: consent mechanics `PROCEDURAL`; the tracking ban is `ARCH-SATISFIES` (no-tracking is an architecture property, not a policy).  
  <sub>from 2027-05-13 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Verifiable parental consent before processing a child's data: the fiduciary checks that the person claiming to be the parent is an identifiable adult, using identity and age details it already holds, details voluntarily given, or a virtual token from an authorised entity such as a Digital Locker provider. (DPDP Rules 2025 r. 10) `[VERIFY - Read from a copy of the Gazette notification (G.S.R. 846(E), 13 November 2025) on a non-government host; the e-Gazette and MeitY copies could not be fetched.]`  
  <sub>from 2027-05-13 · [primary](https://dpdpa.com/DPDP_Rules_2025_English_only.pdf), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **none** - Transfers abroad are allowed unless the Central Government restricts transfer to a notified country or territory. (DPDP Act s. 16)  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- **s. 16(1)** (web-verified 2026-07-17): **negative-list (blacklist) model** — transfer permitted to any country except those restricted by Central Government notification. `transfer_model:` open-unless-blacklisted.  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A11 - Security safeguards

- `standard:` **principles** - Appropriate technical and organisational measures, and reasonable security safeguards to prevent personal data breaches. (DPDP Act s. 8(4)-(5))  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- Reasonable security safeguards duty — **s. 8(5)** (web-verified 2026-07-17): reasonable safeguards to prevent personal data breach. **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2027-05-13 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Reasonable safeguards include encryption, obfuscation, masking or virtual tokens; access controls; logs and monitoring to detect unauthorised access, kept with the relevant personal data for one year unless law says otherwise; backups for continuity; and security terms in processor contracts. (DPDP Rules 2025 r. 6) `[VERIFY - Read from a copy of the Gazette notification (G.S.R. 846(E), 13 November 2025) on a non-government host; the e-Gazette and MeitY copies could not be fetched.]`  
  <sub>from 2027-05-13 · `ARCH-MANDATES` · [primary](https://dpdpa.com/DPDP_Rules_2025_English_only.pdf), 2026-11-14</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** - Only Significant Data Fiduciaries must carry out periodic Data Protection Impact Assessments and audits, and appoint an India-based data protection officer and an independent data auditor. (DPDP Act s. 10(2))  
  <sub>from 2027-05-13 · [primary](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf), 2026-11-14</sub>
- `dpia_model:` mandatory-for-designated-entities — **§ 10:** Significant Data Fiduciaries must conduct **periodic DPIAs**, periodic audits, and appoint a DPO (sourced). Non-SDF fiduciaries: no DPIA duty in source. Tag: `PROCEDURAL`.  
  <sub>from 2027-05-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- A Significant Data Fiduciary carries out a Data Protection Impact Assessment and an audit once every twelve months and gives the Board the significant observations; it must also check that its algorithmic software does not risk Data Principals' rights, and keep data the Government specifies within India. (DPDP Rules 2025 r. 13) `[VERIFY - Read from a copy of the Gazette notification (G.S.R. 846(E), 13 November 2025) on a non-government host; the e-Gazette and MeitY copies could not be fetched.]`  
  <sub>from 2027-05-13 · `PROCEDURAL` · [primary](https://dpdpa.com/DPDP_Rules_2025_English_only.pdf), 2026-11-14</sub>
