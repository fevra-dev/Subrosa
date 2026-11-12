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

- `authority:` **HHS Office for Civil Rights (OCR)**  
  <sub>from 2003-04-14 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- `penalty_ceiling:` **Civil: USD 100-50,000+ per violation, up to USD 1.9M per violation category per year (adjusted annually); criminal: up to 10 years for knowing misuse** (45 CFR § 160.404; 42 U.S.C. § 1320d-6)  
  <sub>from 2003-04-14 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- `private_right_of_action:` **no** - None under HIPAA itself - standard characterization, not stated in suite sources. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2003-04-14</sub>

## S2 - Obligation spine

- **Minimum Necessary** - limit PHI to the minimum needed for the purpose; internal-use policies § 164.514(d). Not applicable to disclosures to the individual, to HHS, required by law, or for treatment. (§ 164.502(b))  
  <sub>from 2003-04-14 · P1/P2 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **De-identification paths** - Safe Harbor: remove all 18 identifiers and hold no actual knowledge (§ 164.514(b)(2)); Expert Determination: documented very small risk (§ 164.514(b)(1)). Re-identification codes restricted (§ 164.514(c)). (§ 164.514)  
  <sub>from 2003-04-14 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **Security Rule** - technical (§ 164.312: access control, audit, integrity, transmission encryption), administrative (§ 164.308: risk analysis and management, training), physical (§ 164.310). BAAs, training and risk-analysis paper are procedural. (§§ 164.308-164.312)  
  <sub>from 2003-04-14 · `ARCH-SATISFIES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A3** `test_type:` **minimum-necessary** - Per-disclosure scoping. (§ 164.502(b))  
  <sub>from 2003-04-14 · P1 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A5** `categories:` **health** - All 18 PHI identifiers are CRITICAL regardless of omnibus tiering - including full IP address, all dates except year (ages over 89 aggregate to 90+), and geographic subdivisions below state (3-digit ZIP rules).  
  <sub>from 2003-04-14 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A7** De-identification is the sanctioned exit from scope - a dissolution with a statutory recipe. (§ 164.514(b))  
  <sub>from 2003-04-14 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A8** `clock_model:` **fixed-clock** - Encryption per NIST with an uncompromised key is a safe harbor: not a reportable breach. (45 CFR §§ 164.400-164.414)  
  <sub>from 2003-04-14 · `PROCEDURAL` · `ARCH-SATISFIES` when PHI is encrypted and the key is uncompromised · suite: `skills/consent-language/references/breach-notification.md`, 2026-07-05</sub>
- **A8** `authority_deadline_hours:` **1440** - 60 days: individuals § 164.404(b); HHS § 164.408; media where more than 500 residents of a state are affected § 164.406. (§§ 164.404-164.408)  
  <sub>from 2003-04-14 · suite: `skills/consent-language/references/breach-notification.md`, 2026-07-05</sub>
- **A8** `threshold:` **Breach of unsecured PHI unless a 4-factor assessment shows a low probability of compromise** (§ 164.402(2))  
  <sub>from 2003-04-14 · suite: `skills/consent-language/references/breach-notification.md`, 2026-07-05</sub>
- **A11** `standard:` **prescriptive** - Encryption in transit (§ 164.312(e)(1)); audit controls; unique user IDs. (§ 164.312)  
  <sub>from 2003-04-14 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A11** Would remove the required/addressable distinction, making implementation specifications required with narrow exceptions. If finalized as proposed: effective 60 days after publication, most provisions due within 180 days after that.  
  <sub>**proposed** (security-nprm, not law) · [secondary](https://medcurity.com/hipaa-security-rule-2026/), 2026-11-12</sub>
- **A12** `dpia_model:` **risk-analysis-equivalent** - Risk analysis is effectively mandatory - the most-cited violation; must be ongoing and documented. (§ 164.308(a)(1))  
  <sub>from 2003-04-14 · `PROCEDURAL` · suite: `skills/privacy-impact-assessment/references/dpia-triggers.md`, 2026-07-05</sub>

## S4 - Interactions

- **exempts** `us-ferpa` - School health records are generally FERPA-covered, not HIPAA - except records held by a school health professional acting as a provider.

## S5 - Defined lists

- `identifiers:` **names, geographic-subdivisions-below-state, dates-except-year, phone-numbers, fax-numbers, email-addresses, social-security-numbers, medical-record-numbers, health-plan-beneficiary-numbers, account-numbers, certificate-license-numbers, vehicle-identifiers, device-identifiers, urls, ip-addresses, biometric-identifiers, full-face-photographs, any-other-unique-identifier** - The 18 Safe Harbor identifiers, compared line by line against the suite table on 2026-11-12: all 18 match, in order. Nuances (ZIP rules, ages over 89, full IP) are in that table. (§ 164.514(b)(2))  
  <sub>from 2003-04-14 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-11-12</sub>
