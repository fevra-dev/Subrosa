# Sectoral Record: Canada (Ontario) - PHIPA

> **GENERATED** from `taxonomy/data/ca-on-phipa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `ca-on-phipa` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `phipa` | Personal Health Information Protection Act, 2004, S.O. 2004, c. 3, Sched. A; O. Reg. 329/04 | in force 2004-11-01 | 2026-11-14 ([source](https://www.ontario.ca/laws/statute/04p03)) |
| `2020-c5-unproclaimed` | S.O. 2020, c. 5, Sched. 6 - provisions awaiting proclamation (s. 10.1 electronic audit log; s. 54.1 consumer electronic service providers and its regulation power s. 73(1)(m.1); amended de-identify definition, s. 1(2)) - still 'on a day to be named by proclamation' in the e-Laws consolidation, currency date 2026-11-27 | enacted 2020-03-25 | 2026-12-05 ([source](https://www.ontario.ca/laws/statute/04p03)) |
| `2025-c7-dhi` | More Convenient Care Act, 2025 (Bill 11), S.O. 2025, c. 7, Sched. 6 - digital health identifier amendments - s. 10(4) in force 2025-06-05 per the Act's own amendment table; ss. 1-9, 10(1)-(3), 11-13 in force 2026-01-01 by O.C. 1649/2025 | in force 2026-01-01 | 2026-11-12 ([source](https://www.ontario.ca/orders-in-council/oc-16492025)) |
| `dhi-reg-2026` | Proposed amendment to O. Reg. 329/04 - wider digital-health-identifier services (Ontario Gazette notice) | introduced 2026-08-22 | 2026-11-12 ([source](https://www.ontario.ca/document/ontario-gazette-volume-159-issue-34-august-22-2026)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| IPC administrative monetary penalty decisions under PHIPA | Three to date: Decisions 298, 334 (2026-04-23) and 341 (2026-08-26) | 2026-11-12 ([source](https://www.ipc.on.ca/en/about-us/trust-in-digital-health)) |

**Do not port HIPAA assumptions.** Same overlay shape, but consent-based rather than authorization-based: HIPAA permits without consent inside treatment/payment/operations; PHIPA *implies* consent and lets the patient revoke it (the lockbox).

**Migration note (2026-11-12):** the prose record (stamped 2026-07-24) knew one administrative penalty decision. There are now three: Decision 298 (Aug 2025), Decision 334 (2026-04-23, CAD 2,000 against an individual clerk for 436 unauthorized accesses) and Decision 341 (2026-08-26). All three concern insider snooping caught by access logs. A regulation to widen digital-health-identifier services was proposed on 2026-08-22.

## S0 - Scope trigger

**Data:** health · **Where:** ca · **Within:** Ontario (on) · (PHIPA s. 3; O. Reg. 329/04 s. 6)

**PHI x (health information custodian, agent, or health-sector service provider), Ontario.** Custodians: practitioners, hospitals, pharmacies, labs, long-term-care homes, the ministry, others prescribed. Agents (s. 17) act for a custodian, which stays liable. Electronic service providers and health information network providers carry their own duties - this is what pulls a health-tech SaaS into PHIPA without it ever being a custodian. Non-custodian recipients are bound by s. 49.

## S1 - Enforcement

- `authority:` **Information and Privacy Commissioner of Ontario (IPC)** - Anyone with reasonable grounds may complain to the Commissioner, who reviews and may make orders, including access, compliance and administrative penalty orders. (ss. 56(1), 61(1); Part VI)  
  <sub>from 2004-11-01 · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
- `admin_penalties:` **yes** - By order against any person whose activities the Commissioner reviewed, so a custodian or an individual employee. The purpose is to encourage compliance or strip economic benefit; the amount follows the regulations; no order more than two years after the latest contravention came to the Commissioner's knowledge. Appeal to the Divisional Court on a question of law within 30 days. (ss. 61(1)(h.1), 61.1, 62(1))  
  <sub>from 2024-01-01 · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
- `penalty_ceiling:` **Administrative: CAD 50,000 individuals / 500,000 others, per order for any number of contraventions, plus any economic benefit gained. Offences (s. 72): CAD 200,000 and/or 1 year (individuals) / 1,000,000 (others)** - Administrative maxima are set by regulation and cover all the contraventions in one order; the Commissioner may add the economic benefit gained, and weighs eight listed factors including prevention, harm, mitigation, the number affected, whether the Commissioner and individuals were notified, and prior contraventions. Offence maxima are in the Act. (s. 72(2); O. Reg. 329/04 s. 35)  
  <sub>from 2004-11-01 · [primary](https://www.ontario.ca/laws/regulation/040329), 2026-11-14</sub>
- `private_right_of_action:` **yes** - Action in the Superior Court for actual harm once a Commissioner's order or a conviction is final; up to CAD 10,000 more for mental anguish where the conduct was wilful or reckless. Enforcement measures do not exclude other remedies available in law (s. 65.1). Common-law claims: *Hopkins v. Kay*, 2015 ONCA 112 (case not read in this pass). (ss. 65, 65.1)  
  <sub>from 2004-11-01 · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>

## S2 - Obligation spine

- **Circle-of-care implied consent** - a custodian that receives PHI to provide health care may assume implied consent to collect, use and disclose it for that care, unless it knows the individual expressly withheld or withdrew consent. Consent must be express for a disclosure to a non-custodian, or to another custodian for a purpose other than care. Fundraising needs express consent, or implied consent limited to name and prescribed contact details. (ss. 18(1)-(3), 20(2), 32(1))  
  <sub>from 2004-11-01 · `PROCEDURAL` · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
- **Consent directives (the lockbox)** - consent, express or implied, may be withdrawn by notice, without retroactive effect; a condition cannot stop recording required by law or professional standards. A custodian that lacks consent to disclose everything it thinks reasonably necessary for care must tell the receiving custodian so. The system must be able to segment and withhold per datum and per recipient, revocably. (ss. 19, 20(2)-(3))  
  <sub>from 2004-11-01 · `ARCH-MANDATES` · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
- **De-identification exit** - PHI is identifying information, meaning it identifies or could foreseeably be used, alone or with other information, to identify; to de-identify is to remove all of that. Using PHI to dispose of it or to modify it to conceal identity is a permitted use without consent. An unproclaimed amendment would require removal 'in accordance with such requirements as may be prescribed'. (ss. 2, 4(2), 37(1)(f))  
  <sub>from 2004-11-01 · `ARCH-DISSOLVES` · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
- **Electronic audit log** - on proclamation, custodians handling PHI electronically must maintain, audit and monitor a log recording, for every viewing, handling or modification, the type of information, the date and time, everyone who dealt with it and whose PHI it was, and give the Commissioner a copy on request. Shown as not in force on e-Laws (currency date 2026-11-27). Build it now: all three penalty decisions to date were only possible because an access trail existed. (s. 10.1 (2020, c. 5, Sched. 6, s. 3))  
  <sub>**enacted, commencement not fixed** · `ARCH-MANDATES` · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-12-05</sub>
- **Health-tech vendors** - a supplier enabling a custodian's electronic handling of PHI, if not its agent, may use PHI only as needed to provide the service, may not disclose it, and must bind staff to the same terms; on those terms supplying the service is not a disclosure by the custodian. A health information network provider must also tell each custodian at the first reasonable opportunity of its own unauthorised handling or any unauthorised access; publish a plain-language description of its services and safeguards; keep, and produce on request, logs of every access (who, when) and every transfer (who, to whom, when); give each custodian a written threat-and-privacy assessment; flow the terms down to subcontractors; and sign a written agreement with each custodian. (PHIPA s. 10(4); O. Reg. 329/04 s. 6(1)-(4))  
  <sub>from 2004-11-01 · `ARCH-MANDATES` · [primary](https://www.ontario.ca/laws/regulation/040329), 2026-11-14</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A0** Would expand the digital health services patients can reach through the digital health identifier, with duties on Ontario Health and on 'Digital Health Resource Providers' using its authentication services, including records of each use of an identifier.  
  <sub>**proposed** (dhi-reg-2026, not law) · [primary](https://www.ontario.ca/document/ontario-gazette-volume-159-issue-34-august-22-2026), 2026-11-12</sub>
- **A2** `default_posture:` **mixed** - Implied within the circle of care, express outside it, and qualified by directives - consent is granular and revocable in flight. (ss. 18-20)  
  <sub>from 2004-11-01 · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
- **A3** `test_type:` **proportionality+necessity** - Dual test: do not collect, use or disclose PHI if other information will serve the purpose; and never more than reasonably necessary for it. Neither limb applies to PHI the custodian is required by law to collect, use or disclose. (s. 30(1)-(3))  
  <sub>from 2004-11-01 · P1/P3 · `ARCH-DISSOLVES` · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
- **A5** `categories:` **health** - All PHI is sensitive - no internal tiering; the safeguard ceiling applies to the whole record. (s. 4(1))  
  <sub>from 2004-11-01 · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
- **A6** `rights:` **access, rectification** - Access to one's record, with a copy on request, unless an exception applies; written correction request once access is granted. No duty to correct a record the custodian did not create and cannot competently correct, or a professional opinion or observation made in good faith. (ss. 52(1), 54(1), 55(1), (8)-(9))  
  <sub>from 2004-11-01 · `PROCEDURAL` · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
- **A6** `response_days:` **30** - As soon as possible and no later than 30 days, for access and for correction; one extension of up to 30 days with written notice and reasons. A correction request not granted in time is deemed refused. (ss. 54(2)-(4), 55(3)-(5))  
  <sub>from 2004-11-01 · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
- **A8** `clock_model:` **promptness-standard** - No fixed clock: notify the individual at the first reasonable opportunity, telling them of the right to complain to the Commissioner; notify the Commissioner at the first reasonable opportunity where a prescribed circumstance exists. A researcher who received the PHI under s. 44 notifies only through the disclosing custodian. Every custodian also files an annual count of thefts, losses and unauthorised uses, disclosures and EHR collections by March 1. (s. 12(2)-(4); O. Reg. 329/04 ss. 6.3(3), 6.4)  
  <sub>from 2004-11-01 · `PROCEDURAL` · [primary](https://www.ontario.ca/laws/regulation/040329), 2026-11-14</sub>
- **A8** `threshold:` **Individual: any theft, loss or unauthorized use or disclosure. Commissioner: seven prescribed circumstances, including knowing unauthorised use or disclosure, theft, further use after a breach, a pattern, a College-reportable event, or a breach judged significant** - Commissioner notice is required where the custodian has reasonable grounds to believe PHI was used or disclosed without authority by someone who knew or ought to have known it; was stolen; was or will be further misused after an initial breach; where the breach is part of a pattern; where a College must be (or would be, for an agent) notified; or where the custodian judges it significant, weighing sensitivity, volume, number of individuals and whether more than one custodian or agent was responsible. (s. 12(2)-(3); O. Reg. 329/04 s. 6.3(1))  
  <sub>from 2004-11-01 · [primary](https://www.ontario.ca/laws/regulation/040329), 2026-11-14</sub>
- **A8** `threshold_kind:` **risk** - The test is harm or risk; no headcount limb decides whether a breach is notifiable. (s. 12(2)-(3); O. Reg. 329/04 s. 6.3(1))  
  <sub>from 2004-11-01 · [primary](https://www.ontario.ca/laws/regulation/040329), 2026-11-14</sub>
- **A11** `standard:` **principles** - Steps reasonable in the circumstances against theft, loss and unauthorised use or disclosure, and against unauthorised copying, modification or disposal of records; secure retention, transfer and disposal. Hardens toward prescriptive when s. 10.1 is proclaimed. (ss. 12(1), 13)  
  <sub>from 2004-11-01 · `ARCH-SATISFIES` · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
- **A12** `dpia_model:` **mandatory-triggered** - Mandatory only for health information network providers (services to two or more custodians mainly to let them exchange PHI electronically): a written assessment of security threats, vulnerabilities and risks and of privacy effects, given to each custodian. For ordinary custodians a PIA is best practice, not law. (O. Reg. 329/04 s. 6(2), (3) para. 5)  
  <sub>from 2004-11-01 · `PROCEDURAL` · [primary](https://www.ontario.ca/laws/regulation/040329), 2026-11-14</sub>

## S4 - Interactions

- **displaces** `ca-pipeda-law25` - Displaces PIPEDA for custodians' in-Ontario collection, use and disclosure; PIPEDA re-attaches to cross-border commercial flows. (SOR/2005-399)
- **layers** `ca-ab-bc-pipa` - An Ontario clinic chain with AB/BC back-office staff runs PHIPA (patient data), the provincial PIPAs (employee data) and PIPEDA (interprovincial flows) at once.
- **parallels** `us-hipaa` - Same overlay shape; consent-based rather than authorization-based.

## S5 - Defined lists

- `identifiers:` **health-or-health-care-history, provider-identity, home-and-community-care-plan, payments-or-eligibility, donation-or-testing-of-body-part-or-substance, health-number, substitute-decision-maker-identity** - Clauses (a)-(g) before the digital health identifier was added: clause (c) was repealed and (c.1), the home and community care plan, added with effect from 2022-05-01 (2020, c. 13, Sch. 3, s. 8). Plus mixed-record capture: identifying non-health information in a PHI record is PHI (s. 4(3)). (s. 4(1)(a)-(g), as amended to 2025-12-31)  
  <sub>from 2004-11-01 until 2026-01-01 · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
- `identifiers:` **health-or-health-care-history, provider-identity, home-and-community-care-plan, payments-or-eligibility, donation-or-testing-of-body-part-or-substance, health-number, substitute-decision-maker-identity, digital-health-identifier** - Clauses (a) to (h), with (c) repealed and (c.1), the home and community care plan, in force since 2022-05-01. The digital health identifier, and identifying information related to creating it, is PHI: a design that touches one is inside PHIPA by definition. Mixed records: identifying non-health information in a PHI record is PHI (s. 4(3)); records kept mainly about employees or agents for non-care purposes are excluded (s. 4(4)). The identifier framework is Part V.2, not Part V.1. (s. 4(1)-(4); Part V.2)  
  <sub>from 2026-01-01 · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-14</sub>
