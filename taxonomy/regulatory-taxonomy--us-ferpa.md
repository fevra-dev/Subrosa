# Sectoral Record: United States - FERPA

> **GENERATED** from `taxonomy/data/us-ferpa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `us-ferpa` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `ferpa` | FERPA, 20 U.S.C. § 1232g; 34 CFR Part 99 | in force 1974-11-19 | 2026-11-12 ([source](https://www.everycrsreport.com/files/2026-06-05_R46799_ab046875ffe38de60406c87fb0aa78a0fbb1ba84.html)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Negotiated rulemaking to revise 34 CFR Part 99 (on the Department's 2026 agenda, targeted September 2026) | On the agenda as of July 2026; no notice of proposed rulemaking located in this check | 2026-11-12 ([source](https://www.nixonpeabody.com/-/media/files/alerts/2026/07/department-of-education-sets-2026-higher-ed-rule-agenda.pdf)) |

The exposure model is institutional (federal funding), not litigational. Role-scoped access that enforces "legitimate educational interest" is separation of concerns as access architecture.

**Migration note (2026-11-12):** the prose record named the enforcer as the Family Policy Compliance Office; it is the **Student Privacy Policy Office (SPPO)**. Enforcement is no longer dormant: SPPO opened its first statewide investigations in 2025, found the California Department of Education out of compliance on 2026-01-28, and since June 2026 enforces with the Department of Justice. The Department's 2026 agenda lists a negotiated rulemaking to revise the FERPA regulations (education-record definition, vendor disclosures, law-enforcement requests, enforcement) - no proposed rule located yet.

## S0 - Scope trigger

**Data:** education · **Where:** us

**Education records x educational agency or institution receiving US Department of Education funds.** Education records are records directly related to a student and maintained by the institution. Pulls in EdTech platforms and SIS/LMS vendors handling US K-12 or higher-education student data.

## S1 - Enforcement

- `authority:` **US Department of Education, Student Privacy Policy Office (SPPO); with the Department of Justice since June 2026**  
  <sub>from 1974-11-19 · [primary](https://www.ed.gov/about/news/press-release/us-department-of-education-partners-us-department-of-justice-protect-parental-rights), 2026-11-12</sub>
- `penalty_ceiling:` **Withholding or termination of federal education funding; no monetary penalty scale**  
  <sub>from 1974-11-19 · [secondary](https://www.everycrsreport.com/files/2026-06-05_R46799_ab046875ffe38de60406c87fb0aa78a0fbb1ba84.html), 2026-11-12</sub>
- `private_right_of_action:` **no**  
  <sub>from 1974-11-19 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S2 - Obligation spine

- **Disclosure restriction:** no disclosure of education records without written consent, except enumerated exceptions - school officials with a legitimate educational interest, transfer schools, financial aid, judicial orders, health or safety emergencies. De-identified records may be disclosed without consent (34 CFR § 99.31(b)). (20 U.S.C. § 1232g(b); 34 CFR § 99.31)  
  <sub>from 1974-11-19 · `PROCEDURAL` · `ARCH-SATISFIES` when access is role-scoped to the records a staff function needs · `ARCH-DISSOLVES` when records are de-identified before disclosure · [secondary](https://www.everycrsreport.com/files/2026-06-05_R46799_ab046875ffe38de60406c87fb0aa78a0fbb1ba84.html), 2026-11-12</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A2** `default_posture:` **opt-in** - Written consent or an enumerated exception. Directory information inverts the default: disclosable unless the student opts out.  
  <sub>from 1974-11-19 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A4** `purpose_binding:` **Legitimate educational interest: staff may access only the records their function needs**  
  <sub>from 1974-11-19 · P1/P2/P6 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A6** `rights:` **access, rectification** - Parents (and students from 18 or in post-secondary education) may inspect and review, request amendment, and complain to SPPO.  
  <sub>from 1974-11-19 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S4 - Interactions

- **exempts** `us-hipaa` - School health records are FERPA-covered, not HIPAA - except records held by a school health professional acting as a care provider.

## S5 - Defined lists

- `identifiers:` **name, address, phone, attendance-dates, degrees** - Directory information: disclosable by default, with an opt-out.  
  <sub>from 1974-11-19 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
