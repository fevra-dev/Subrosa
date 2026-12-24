# Sectoral Record: United States - HIPAA

> **GENERATED** from `taxonomy/data/us-hipaa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `us-hipaa` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `hipaa` | HIPAA, Pub. L. 104-191; 45 CFR Parts 160, 164 (Privacy, Security and Breach Notification Rules) | enacted 1996-08-21 · in force 2003-04-14 | 2026-11-12 ([source](https://www.hipaajournal.com/hipaa-updates-hipaa-changes/)) |
| `security-nprm` | HIPAA Security Rule NPRM, 90 FR 898 (RIN 0945-AA22) - comment period closed 2025-03-07; May 2026 target missed; Unified Agenda now targets July 2027; could be modified or withdrawn | introduced 2025-01-06 | 2026-11-12 ([source](https://www.beefedupit.com/blog/hipaa-security-rule-proposed-changes/)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Final rule on the pending HIPAA Privacy Rule changes (OCR target was August 2026) | Not reported as issued in a source dated mid-October 2026; OCR said to be prioritising it over the Security Rule | 2026-11-12 ([source](https://www.hipaajournal.com/hipaa-updates-hipaa-changes/)) |

**Migration note (2026-11-12):** the prose record (stamped 2026-07-05) did not mention the pending Security Rule overhaul. It is carried below as a *proposed* cell: still an NPRM, with final action now targeted for July 2027.

## S0 - Scope trigger

**Data:** health · **Where:** us · (45 CFR § 160.103)

**PHI x (covered entity or business associate).** Covered entities: health plans, clearinghouses, providers transmitting PHI electronically. Business associates: vendors that create, receive, maintain or transmit PHI for a covered entity - a BAA is required (§ 164.308(b)). Inferred health data is PHI if held by a covered entity, regardless of source.

## S1 - Enforcement

- `authority:` **HHS Office for Civil Rights (OCR)** - The Secretary of HHS imposes civil money penalties; the Secretary delegated Privacy Rule enforcement to the Director of the Office for Civil Rights (65 FR 82381, 28 December 2000). State attorneys general may also sue. (42 U.S.C. § 1320d-5(a), (d); 65 FR 82381)  
  <sub>from 2003-04-14 · [primary](https://www.hhs.gov/hipaa/for-professionals/privacy/delegation-of-authority/index.html), 2026-11-14</sub>
- `penalty_ceiling:` **Up to USD 50,000 per violation and USD 1.5M per calendar year for identical violations, before inflation adjustment; criminal penalties for knowing misuse** - Four culpability tiers with minimums of USD 100, 1,000, 10,000 and 50,000 per violation; each capped at USD 50,000 per violation and USD 1,500,000 a year for identical violations. The amounts are adjusted for inflation each year and published at 45 CFR part 102. State attorneys general may recover up to USD 100 per violation, USD 25,000 a year. (42 U.S.C. § 1320d-5(a)(3), (d)(2); 45 CFR § 160.404(b)(2)) `[VERIFY - The current inflation-adjusted figures in 45 CFR part 102 were not read; the criminal provision (42 U.S.C. § 1320d-6) was not read in this pass.]`  
  <sub>from 2003-04-14 · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-160/subpart-D), 2026-11-14</sub>
- `private_right_of_action:` **no** - Civil enforcement is by the Secretary and by state attorneys general as parens patriae; the section gives individuals no right to sue. (42 U.S.C. § 1320d-5(a), (d))  
  <sub>from 2003-04-14 · [primary](https://www.govinfo.gov/link/uscode/42/1320d-5?link-type=html), 2026-11-14</sub>

## S2 - Obligation spine

- **Minimum Necessary** - limit PHI to the minimum needed for the purpose; internal-use policies § 164.514(d). Not applicable to disclosures to the individual, to HHS, required by law, or for treatment. (§ 164.502(b))  
  <sub>from 2003-04-14 · P1/P2 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **De-identification paths** - Safe Harbor: remove all 18 identifiers and hold no actual knowledge (§ 164.514(b)(2)); Expert Determination: documented very small risk (§ 164.514(b)(1)). Re-identification codes restricted (§ 164.514(c)). (§ 164.514)  
  <sub>from 2003-04-14 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **Security Rule** - technical (§ 164.312: access control, audit, integrity, transmission encryption), administrative (§ 164.308: risk analysis and management, training), physical (§ 164.310). BAAs, training and risk-analysis paper are procedural. (§§ 164.308-164.312)  
  <sub>from 2003-04-14 · `ARCH-SATISFIES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A2** Uses and disclosures outside treatment, payment and health care operations generally need a written authorisation; psychotherapy notes, marketing and the sale of PHI always do, subject to narrow exceptions. A covered entity may pass PHI to a business associate only under a written contract giving satisfactory assurances. (45 CFR §§ 164.502(a), (e), 164.506, 164.508(a)) `[VERIFY - Read in the official annual edition revised as of 2018-10-01; the current eCFR page for Subpart E could not be fetched, and later amendments to the subpart were not checked.]`  
  <sub>from 2003-04-14 · [primary](https://www.govinfo.gov/content/pkg/CFR-2018-title45-vol1/pdf/CFR-2018-title45-vol1-part164-subpartE.pdf), 2026-11-14</sub>
- **A3** `test_type:` **minimum-necessary** - Reasonable efforts to limit PHI used, disclosed or requested to the minimum necessary for the purpose. Not applicable to disclosures to a provider for treatment, to the individual, under an authorisation, to the Secretary, or as required by law or for compliance. Implemented through role-based access, standard protocols for routine disclosures and case-by-case review of others; an entire medical record needs specific justification. (45 CFR §§ 164.502(b), 164.514(d)) `[VERIFY - Read in the official annual edition revised as of 2018-10-01; the current eCFR page for Subpart E could not be fetched, and later amendments to the subpart were not checked.]`  
  <sub>from 2003-04-14 · P1 · [primary](https://www.govinfo.gov/content/pkg/CFR-2018-title45-vol1/pdf/CFR-2018-title45-vol1-part164-subpartE.pdf), 2026-11-14</sub>
- **A5** `categories:` **health** - Health information about an individual. Safe-harbour de-identification removes 18 identifier categories, including every geographic subdivision below a state (only the first three ZIP digits may stay, and only where that area has more than 20,000 people), all date elements except the year, and ages over 89 (grouped as 90 or older). (45 CFR § 164.514(b)(2)(i))  
  <sub>from 2003-04-14 · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-E/section-164.514), 2026-11-14</sub>
- **A6** Individuals may get access to their PHI within 30 days, with one extension of up to 30 days, in the form requested if readily producible and for a reasonable cost-based fee; ask for amendment, answered within 60 days plus one 30-day extension; receive an accounting of disclosures for the past six years; and request restrictions, which must be honoured for disclosures to a health plan about items paid for in full out of pocket. (45 CFR §§ 164.522, 164.524, 164.526, 164.528) `[VERIFY - Read in the official annual edition revised as of 2018-10-01; the current eCFR page for Subpart E could not be fetched, and later amendments to the subpart were not checked.]`  
  <sub>from 2003-04-14 · [primary](https://www.govinfo.gov/content/pkg/CFR-2018-title45-vol1/pdf/CFR-2018-title45-vol1-part164-subpartE.pdf), 2026-11-14</sub>
- **A7** De-identification is the sanctioned exit from scope - a dissolution with a statutory recipe. (§ 164.514(b))  
  <sub>from 2003-04-14 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A7** De-identified information is outside the rule. A re-identification code may be kept if it is not derived from the individual's information and the mechanism is not disclosed. A limited data set, with direct identifiers removed, may be shared for research, public health or operations under a data use agreement. Required documentation is kept six years. (45 CFR §§ 164.502(d), 164.514(c), (e), 164.530(j)) `[VERIFY - Read in the official annual edition revised as of 2018-10-01; the current eCFR page for Subpart E could not be fetched, and later amendments to the subpart were not checked.]`  
  <sub>from 2003-04-14 · [primary](https://www.govinfo.gov/content/pkg/CFR-2018-title45-vol1/pdf/CFR-2018-title45-vol1-part164-subpartE.pdf), 2026-11-14</sub>
- **A8** `clock_model:` **fixed-clock** - Individuals: without unreasonable delay and no later than 60 calendar days after discovery, which is the first day the breach is known or would be known with reasonable diligence. Secretary: at the same time for breaches of 500 or more; within 60 days after the end of the calendar year for smaller ones. Media: for more than 500 residents of a state. Business associates notify the covered entity within 60 days. Read in the eCFR as of 2026-10-22. (45 CFR §§ 164.404, 164.406, 164.408, 164.410)  
  <sub>from 2003-04-14 · `PROCEDURAL` · `ARCH-SATISFIES` when PHI is encrypted and the key is uncompromised · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D), 2026-11-14</sub>
- **A8** `authority_deadline_hours:` **1440** - 60 calendar days, recorded as 1,440 hours; applies to breaches affecting 500 or more individuals. Smaller breaches are reported annually. (45 CFR § 164.408(b)-(c))  
  <sub>from 2003-04-14 · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D), 2026-11-14</sub>
- **A8** `threshold:` **Breach of unsecured PHI unless a 4-factor assessment shows a low probability of compromise** - An impermissible acquisition, access, use or disclosure of unsecured PHI is presumed a breach unless a risk assessment shows a low probability of compromise, weighing the nature of the PHI, who received it, whether it was actually acquired or viewed, and mitigation. (45 CFR § 164.402)  
  <sub>from 2003-04-14 · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D), 2026-11-14</sub>
- **A8** `threshold_kind:` **risk** - The notifiability test is risk-based (a four-factor assessment). The 500-person line changes timing only: below it the report to the Secretary is made annually. (45 CFR § 164.402)  
  <sub>from 2003-04-14 · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D), 2026-11-14</sub>
- **A8** `clock_start:` **constructive-discovery** - A breach is treated as discovered on the first day it is known, or by exercising reasonable diligence would have been known. The clock can therefore start before anyone actually knew. (45 CFR § 164.404(a)(2))  
  <sub>from 2003-04-14 · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D), 2026-12-13</sub>
- **A8** `stage notification -> controller` (trigger + **1440 h**) - Business associates notify the covered entity within 60 days. (45 CFR § 164.410)  
  <sub>from 2003-04-14 · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D), 2026-11-14</sub>
- **A8** `stage notification -> authority` (trigger + **1440 h**) - The Secretary, at the same time as individuals, for breaches affecting 500 or more people; within 60 days after the end of the calendar year for smaller ones. (45 CFR § 164.408(b)-(c))  
  <sub>from 2003-04-14 · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D), 2026-12-13</sub>
- **A8** `stage notification -> individuals` (trigger + **1440 h**) - Without unreasonable delay and no later than 60 calendar days after discovery; a law-enforcement delay under § 164.412 can override this. (45 CFR § 164.404(b))  
  <sub>from 2003-04-14 · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D), 2026-12-13</sub>
- **A8** `stage notification -> media` (trigger + **1440 h**) - Prominent media outlets, for breaches of more than 500 residents of a state or jurisdiction, on the same timing as individuals. (45 CFR § 164.406)  
  <sub>from 2003-04-14 · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D), 2026-12-13</sub>
- **A11** `standard:` **prescriptive** - Named administrative, physical and technical standards with implementation specifications marked required or addressable. Unique user identification, audit controls and authentication are required; encryption at rest and in transit is addressable, meaning it must be assessed and either implemented or replaced by a documented equivalent. Documentation is kept six years. Read in the eCFR as of 2026-06-04. (45 CFR §§ 164.306, 164.312, 164.316)  
  <sub>from 2003-04-14 · P7 · `ARCH-SATISFIES` · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C), 2026-11-14</sub>
- **A11** Would remove the required/addressable distinction, making implementation specifications required with narrow exceptions. If finalized as proposed: effective 60 days after publication, most provisions due within 180 days after that.  
  <sub>**proposed** (security-nprm, not law) · [secondary](https://medcurity.com/hipaa-security-rule-2026/), 2026-11-12</sub>
- **A12** `dpia_model:` **risk-analysis-equivalent** - An accurate and thorough assessment of risks to electronic PHI is a required specification, followed by measures that reduce those risks to a reasonable and appropriate level, with periodic evaluation. (45 CFR § 164.308(a)(1)(ii)(A)-(B), (a)(8))  
  <sub>from 2003-04-14 · `PROCEDURAL` · [primary](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C), 2026-11-14</sub>

## S4 - Interactions

- **exempts** `us-ferpa` - School health records are generally FERPA-covered, not HIPAA - except records held by a school health professional acting as a provider.

## S5 - Defined lists

- `identifiers:` **names, geographic-subdivisions-below-state, dates-except-year, phone-numbers, fax-numbers, email-addresses, social-security-numbers, medical-record-numbers, health-plan-beneficiary-numbers, account-numbers, certificate-license-numbers, vehicle-identifiers, device-identifiers, urls, ip-addresses, biometric-identifiers, full-face-photographs, any-other-unique-identifier** - The eighteen safe-harbor identifiers, (A) to (R), which must be removed for the individual and for relatives, employers and household members, with no actual knowledge that the remainder could identify anyone. Geographic units below state level go, except the first three ZIP digits where the area holds more than 20,000 people; dates keep the year only, and ages over 89 are grouped as 90 or older. The alternative is an expert's documented determination that re-identification risk is very small. (45 CFR § 164.514(a)-(b)) `[VERIFY - Read in the official annual edition revised as of 2018-10-01; the current eCFR page for Subpart E could not be fetched, and later amendments to the subpart were not checked.]`  
  <sub>from 2003-04-14 · [primary](https://www.govinfo.gov/content/pkg/CFR-2018-title45-vol1/pdf/CFR-2018-title45-vol1-part164-subpartE.pdf), 2026-11-14</sub>
