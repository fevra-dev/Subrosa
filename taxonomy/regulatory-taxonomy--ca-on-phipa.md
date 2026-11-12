# Sectoral Record: Canada (Ontario) - PHIPA

> **GENERATED** from `taxonomy/data/ca-on-phipa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `ca-on-phipa` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `phipa` | Personal Health Information Protection Act, 2004, S.O. 2004, c. 3, Sched. A; O. Reg. 329/04 | in force 2004-11-01 | 2026-11-12 ([source](https://www.ipc.on.ca/en/about-us/trust-in-digital-health)) |
| `2020-c5-unproclaimed` | S.O. 2020, c. 5, Sched. 6 - provisions awaiting proclamation (s. 10.1 electronic audit log; s. 54.1 consumer electronic service providers; amended de-identify definition) - still unproclaimed per sources dated Sept-Oct 2026 | enacted 2020-03-25 | 2026-11-12 ([source](https://fusioncomputing.ca/ipc-ai-healthcare-checklist-clinic-walkthrough/)) |
| `2025-c7-dhi` | More Convenient Care Act, 2025 (Bill 11), S.O. 2025, c. 7, Sched. 6 - digital health identifier amendments - assented June 2025 (exact day not confirmed: e-Laws needs JavaScript); ss. 1-9, 10(1)-(3), 11-13 in force 2026-01-01 by O.C. 1649/2025 | in force 2026-01-01 | 2026-11-12 ([source](https://www.ontario.ca/orders-in-council/oc-16492025)) |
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

- `authority:` **Information and Privacy Commissioner of Ontario (IPC)** (Part VI)  
  <sub>from 2004-11-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- `admin_penalties:` **yes** - Against a custodian or any other person, including an individual employee. (ss. 61(1), 61.1)  
  <sub>from 2024-01-01 · [secondary](https://www.legal500.com/intelligence/canada/privacy/ipc-imposes-second-monetary-penalty-under-ontario%E2%80%99s-health-privacy-law), 2026-11-12</sub>
- `penalty_ceiling:` **Administrative: CAD 50,000 individuals / 500,000 organizations. Offences (s. 72): CAD 200,000 and/or 1 year (individuals) / 1,000,000 (organizations)**  
  <sub>from 2004-11-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- `private_right_of_action:` **yes** - Action for damages after a final order or conviction; up to CAD 10,000 for mental anguish from wilful or reckless conduct. Common-law claims are not precluded (*Hopkins v. Kay*, 2015 ONCA 112). (s. 65)  
  <sub>from 2004-11-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>

## S2 - Obligation spine

- **Circle-of-care implied consent** - custodians may assume implied consent to collect, use and disclose for providing health care within the circle; anything outside (marketing, research without REB waiver, most fundraising) needs express consent. (ss. 18-20)  
  <sub>from 2004-11-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- **Consent directives (the lockbox)** - the patient may withhold or withdraw consent for specific information or recipients; the custodian must honour it, with a narrow override and a mandatory incomplete-record flag to the recipient. The system must be able to segment and withhold per datum and per recipient, revocably. (ss. 19-20)  
  <sub>from 2004-11-01 · `ARCH-MANDATES` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- **De-identification exit** - de-identified information leaves PHI scope; using PHI in order to dispose of it or conceal identity is a permitted use without consent. (ss. 2, 37(1)(f))  
  <sub>from 2004-11-01 · `ARCH-DISSOLVES` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- **Electronic audit log** - on proclamation, custodians handling PHI electronically must maintain, audit and monitor a log of the type of PHI, date and time of access, who accessed it and whose PHI it was. Build it now: all three penalty decisions to date were only possible because an access trail existed. (s. 10.1)  
  <sub>**enacted, commencement not fixed** · `ARCH-MANDATES` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A0** Would expand the digital health services patients can reach through the digital health identifier, with duties on Ontario Health and on 'Digital Health Resource Providers' using its authentication services, including records of each use of an identifier.  
  <sub>**proposed** (dhi-reg-2026, not law) · [primary](https://www.ontario.ca/document/ontario-gazette-volume-159-issue-34-august-22-2026), 2026-11-12</sub>
- **A2** `default_posture:` **mixed** - Implied within the circle of care, express outside it, and qualified by directives - consent is granular and revocable in flight. (ss. 18-20)  
  <sub>from 2004-11-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- **A3** `test_type:` **proportionality+necessity** - Dual test: do not collect, use or disclose PHI if other information will serve the purpose; and never more than reasonably necessary. Statutory data-substitution plus proportionality. (s. 30)  
  <sub>from 2004-11-01 · P1/P3 · `ARCH-DISSOLVES` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- **A5** `categories:` **health** - All PHI is sensitive - no internal tiering; the safeguard ceiling applies to the whole record.  
  <sub>from 2004-11-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- **A6** `rights:` **access, rectification** - Part V access and correction; the correction duty has a professional-opinion carve-out. (Part V)  
  <sub>from 2004-11-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- **A6** `response_days:` **30** - Extensible. (s. 54)  
  <sub>from 2004-11-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- **A8** `clock_model:` **promptness-standard** - Three duties, no fixed regulator clock: notify the individual at the first reasonable opportunity; report to the IPC in prescribed circumstances; file annual breach statistics. (s. 12(2)-(3); O. Reg. 329/04)  
  <sub>from 2004-11-01 · `PROCEDURAL` · [secondary](https://www.legal500.com/intelligence/canada/privacy/ipc-imposes-second-monetary-penalty-under-ontario%E2%80%99s-health-privacy-law), 2026-11-12</sub>
- **A8** `threshold:` **Individual: any theft, loss or unauthorized use or disclosure. IPC: prescribed circumstances (use or disclosure without authority, stolen information, further use after a breach, patterns, disciplinary events)** (s. 12(2)-(3); O. Reg. 329/04)  
  <sub>from 2004-11-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- **A11** `standard:` **principles** - Safeguards s. 12(1); secure handling, retention and disposal s. 13. Hardens toward prescriptive when s. 10.1 is proclaimed. (ss. 12(1), 13)  
  <sub>from 2004-11-01 · `ARCH-SATISFIES` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- **A12** `dpia_model:` **mandatory-triggered** - Mandatory only for health information network providers: a written PIA made available to custodians. For ordinary custodians a PIA is best practice, not statute. (O. Reg. 329/04 s. 6(3))  
  <sub>from 2004-11-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>

## S4 - Interactions

- **displaces** `ca-pipeda-law25` - Displaces PIPEDA for custodians' in-Ontario collection, use and disclosure; PIPEDA re-attaches to cross-border commercial flows. (SOR/2005-399)
- **layers** `ca-ab-bc-pipa` - An Ontario clinic chain with AB/BC back-office staff runs PHIPA (patient data), the provincial PIPAs (employee data) and PIPEDA (interprovincial flows) at once.
- **parallels** `us-hipaa` - Same overlay shape; consent-based rather than authorization-based.

## S5 - Defined lists

- `identifiers:` **health-or-health-care-history, provider-identity, health-number, substitute-decision-maker-identity, payments-or-eligibility, donation-of-body-part-or-substance** - Plus mixed-record capture: identifying non-health information in a PHI record is PHI (s. 4(3)). (s. 4(1)(a)-(g))  
  <sub>from 2004-11-01 until 2026-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-24</sub>
- `identifiers:` **health-or-health-care-history, provider-identity, health-number, substitute-decision-maker-identity, payments-or-eligibility, donation-of-body-part-or-substance, digital-health-identifier** - The individual's digital health identifier is PHI: a design that touches one is inside PHIPA by definition. The framework is the new **Part V.2** (Digital Health Identifier Activities, ss. 55.15-55.23) - not Part V.1, which is the electronic health record. The prescribed organization (Ontario Health) carries custodian-like duties for identifier records. (s. 4(1)(h); Part V.2, ss. 55.15-55.23)  
  <sub>from 2026-01-01 · [primary](https://www.ontario.ca/laws/statute/04p03), 2026-11-12</sub>
