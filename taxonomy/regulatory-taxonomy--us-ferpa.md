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
- `penalty_ceiling:` **Withholding or termination of federal education funding; no monetary penalty scale** - If an institution does not comply voluntarily, the Secretary may withhold payments, issue a cease-and-desist order or terminate eligibility for funding. A third party that violates the rules can be barred from receiving records for at least five years. Read on the Department of Education's page reproducing 34 CFR Part 99. (34 CFR § 99.67)  
  <sub>from 1974-11-19 · [primary](https://studentprivacy.ed.gov/Ferpa), 2026-11-14</sub>
- `private_right_of_action:` **no** - The Secretary enforces, through an office and review board that investigates complaints; the section contains no right for individuals to sue. The Supreme Court has held FERPA's provisions create no individual rights enforceable under 42 U.S.C. 1983 (Gonzaga University v. Doe, 2002). (20 U.S.C. § 1232g(f)-(g)) `[VERIFY - The Gonzaga holding is stated from general knowledge; the opinion was not re-read in this pass.]`  
  <sub>from 1974-11-19 · [primary](https://www.govinfo.gov/content/pkg/USCODE-2024-title20/html/USCODE-2024-title20-chap31-subchapIII-part4.htm), 2026-11-14</sub>

## S2 - Obligation spine

- **Disclosure restriction:** no disclosure of education records without written consent, except enumerated exceptions - school officials with a legitimate educational interest, transfer schools, financial aid, judicial orders, health or safety emergencies. De-identified records may be disclosed without consent (34 CFR § 99.31(b)). (20 U.S.C. § 1232g(b); 34 CFR § 99.31)  
  <sub>from 1974-11-19 · `PROCEDURAL` · `ARCH-SATISFIES` when access is role-scoped to the records a staff function needs · `ARCH-DISSOLVES` when records are de-identified before disclosure · [secondary](https://www.everycrsreport.com/files/2026-06-05_R46799_ab046875ffe38de60406c87fb0aa78a0fbb1ba84.html), 2026-11-12</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A2** `default_posture:` **opt-in** - Signed and dated written consent, specifying the records, purpose and recipients, is required before disclosing personally identifiable information from education records, subject to listed exceptions. Directory information may be disclosed after public notice and a chance to opt out. (34 CFR §§ 99.30, 99.31, 99.37)  
  <sub>from 1974-11-19 · [primary](https://studentprivacy.ed.gov/Ferpa), 2026-11-14</sub>
- **A4** `purpose_binding:` **Legitimate educational interest: staff may access only the records their function needs** - Without consent, records may go to school officials, including qualifying contractors, only where they have legitimate educational interests. (34 CFR § 99.31(a)(1))  
  <sub>from 1974-11-19 · P1/P2/P6 · `ARCH-SATISFIES` · [primary](https://studentprivacy.ed.gov/Ferpa), 2026-11-14</sub>
- **A6** `rights:` **access, rectification** - Parents, or students once 18 or in postsecondary education, may inspect and review education records within 45 days of a request, and may ask for amendment of records that are inaccurate, misleading or in violation of privacy, with a hearing if refused and a right to add a statement. (34 CFR §§ 99.5, 99.10, 99.20-99.21)  
  <sub>from 1974-11-19 · `PROCEDURAL` · [primary](https://studentprivacy.ed.gov/Ferpa), 2026-11-14</sub>

## S4 - Interactions

- **exempts** `us-hipaa` - School health records are FERPA-covered, not HIPAA - except records held by a school health professional acting as a care provider.

## S5 - Defined lists

- `identifiers:` **name, address, phone, attendance-dates, degrees** - Directory information is information not generally considered harmful if disclosed: name, address, telephone listing, email, photograph, major field, grade level, enrolment status, dates of attendance, participation in sports, degrees and honours. Social Security numbers are excluded. Personally identifiable information is wider: family names, identifiers including biometric records, indirect identifiers such as date and place of birth, and anything linkable to a student. (34 CFR § 99.3)  
  <sub>from 1974-11-19 · [primary](https://studentprivacy.ed.gov/Ferpa), 2026-11-14</sub>
