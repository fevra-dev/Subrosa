# Record: United States (California) - CCPA/CPRA

> **GENERATED** from `taxonomy/data/us-ca-ccpa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `us-ca-ccpa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `ccpa` | CCPA as amended by CPRA, Cal. Civ. Code §§ 1798.100-1798.199.100 - CCPA eff. 2020-01-01; CPRA substantive provisions eff. 2023-01-01 | enacted 2018-06-28 · in force 2020-01-01 | 2026-11-12 ([source](https://www.controlcase.com/california-2026-privacy-bills-ccpa/)) |
| `cppa-regs-2026` | CPPA regulations, Cal. Code Regs. tit. 11 - ADMT / risk-assessment / cybersecurity-audit package - adopted 2025-07-24; OAL-approved 2025-09-23 | enacted 2025-09-23 · in force 2026-01-01 | 2026-11-12 ([source](https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf)) |
| `delete-act` | Delete Act (SB 362) - data-broker registration and the DROP deletion platform | enacted 2023-10-10 · in force 2026-01-01 | 2026-11-12 ([source](https://www.mcdermottlaw.com/insights/californias-fall-2026-privacy-roundup-expanded-ccpa-deletion-rights-and-more/)) |
| `sb-923` | SB 923, Expanding Privacy Rights Act (2026) - signed 2026-09-27; sponsored by CalPrivacy | enacted 2026-09-27 · in force 2027-01-01 | 2026-11-12 ([source](https://privacy.ca.gov/2026/09/california-expands-privacy-protections-by-strengthening-deletion-rights/)) |
| `ab-883` | AB 883 (2026) - Delete Act amendment - signed by the 2026-09-30 deadline; operative date not stated in the sources read | enacted 2026-09-30 | 2026-11-12 ([source](https://www.mcdermottlaw.com/insights/californias-fall-2026-privacy-roundup-expanded-ccpa-deletion-rights-and-more/)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| CalPrivacy rulemaking after the 2026-01-01 regulations package | WEAK CHECK: a search surfaced no later final regulations, and CalPrivacy still hosts the 1/1/2026 text - the rulemaking page itself was not read | 2026-11-12 ([source](https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf)) |
| January 2027 CPI adjustment of the revenue threshold, fines and damages | Due January 2027 (adjusted every odd-numbered year); the 2026 figures below will then be stale | 2026-11-12 ([source](https://www.controlcase.com/california-2026-privacy-bills-ccpa/)) |
| Other 2026-session California privacy statutes touching this record | AB 1542 (ban on selling/sharing sensitive PI) vetoed; a replacement for the Age-Appropriate Design Code Act was signed (not modeled here); SB 690 narrows CIPA pen-register claims (outside CCPA) | 2026-11-12 ([source](https://staussfirm.com/2026/10/01/californias-2026-privacy-and-ai-bills-what-newsom-signed-and-vetoed/)) |

**Design rule (sourced):** CPRA aligned California materially with GDPR on minimization and purpose limitation - design to CPRA standard = materially GDPR-compatible for most data types.

**Divergence from the other Tier-1 records:** the only one with no lawful-basis concept, no regulator breach clock, and a breach-only private right of action; sensitive-data protection is a consumer right (limit-use), not a prohibition or consent escalation; a browser signal (GPC) is a legally binding opt-out (tit. 11 § 7026).

**Related:** other US state omnibus laws are not modeled here. Federal sectoral overlays (COPPA, HIPAA, GLBA, BIPA-IL) have their own records.

**Migration note (2026-11-12):** two 2026 statutes signed after the prose record was stamped are carried as pending cells: SB 923 (deletion reaches third-party-sourced data, from 2027-01-01) and AB 883 (DROP cycle 45 -> 30 days). The prose record's `transfer_model: none-specific` and `dpia_model: regulatory risk-assessment` were off-enum; normalized to `none` and `risk-analysis-equivalent`.

## A0 - Scope & applicability

- `scope:` **For-profit businesses doing business in California meeting any of: gross revenue over USD 26.625M (2026 CPI-adjusted figure); buys/sells/shares PI of 100,000+ consumers or households; 50%+ of revenue from selling/sharing PI** (§ 1798.140(d))  
  <sub>from 2020-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `extraterritorial:` **yes** - Follows the consumer's California residency, subject to the doing-business-in-California nexus. (§ 1798.140(d))  
  <sub>from 2020-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A1 - Enforcement

- `authority:` **California Privacy Protection Agency (CPPA / CalPrivacy)** (§ 1798.199.40)  
  <sub>from 2020-01-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `penalty_ceiling:` **USD 2,500 per violation; USD 7,500 per intentional violation or violation involving PI of consumers known to be under 16 (CPI-adjusted)** (§ 1798.155)  
  <sub>from 2020-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `admin_penalties:` **yes** (§ 1798.155)  
  <sub>from 2020-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `private_right_of_action:` **yes** - Breach-only: statutory damages where a breach results from failure to maintain reasonable security. No general private right of action. (§ 1798.150)  
  <sub>from 2020-01-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **notice-and-optout** - No lawful-basis concept: processing is permitted subject to at-collection notice (§ 1798.100(b)) and consumer rights. At least two request-submission methods; opt-outs processed within 15 business days. (§ 1798.100(b))  
  <sub>from 2020-01-01 · `PROCEDURAL` · suite: `skills/consent-language/references/rights-language.md`, 2026-07-17</sub>
- `default_posture:` **opt-out** - Opt-out of sale/sharing; a GPC signal is a valid opt-out and must be honoured. (§§ 1798.120, 1798.135; tit. 11 § 7026)  
  <sub>from 2020-01-01 · `ARCH-SATISFIES` when GPC is honoured by a technical control · suite: `skills/consent-language/references/cookie-consent.md`, 2026-07-17</sub>
- `sensitive_consent:` **opt-out** - Not consent: a consumer may direct a business to limit use of sensitive personal information to what is needed to provide the goods or services an average consumer would expect, plus listed purposes. After that direction, other uses need the consumer's later consent. Sensitive information not used to infer characteristics is outside the right. (§ 1798.121(a)-(d)) `[VERIFY - Read in a reproduction current to 2026-01-01, not the official publication.]`  
  <sub>from 2020-01-01 · [secondary](https://codes.findlaw.com/ca/civil-code/civ-sect-1798-121/), 2026-11-14</sub>
- Online-only businesses with a direct consumer relationship must offer a web form or portal for requests in addition to an email address.  
  <sub>from 2027-01-01 · `PROCEDURAL` · [secondary](https://www.mondaq.com/unitedstates/privacy-protection/1858026/californias-fall-2026-privacy-roundup-expanded-ccpa-deletion-rights-and-more), 2026-11-12</sub>

## A3 - Collection limitation

- `test_type:` **proportionality+necessity** - Collection, use, retention and sharing must be reasonably necessary and proportionate to the disclosed purpose; a necessary field can still fail as disproportionate. (§ 1798.100(c))  
  <sub>from 2020-01-01 · P1 · `ARCH-DISSOLVES` · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-13</sub>

## A4 - Purpose limitation

- `purpose_binding:` **No use incompatible with the purposes disclosed at collection** (§ 1798.100(a)(4))  
  <sub>from 2020-01-01 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` when purpose-binding is enforced by separation and scoped identifiers · suite: `skills/data-minimization/references/pipeda-gdpr.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **rights-based-list** - Trigger is the right to limit use plus special notice, not a processing prohibition. Always CRITICAL tier. (§§ 1798.140(ae), 1798.121)  
  <sub>from 2020-01-01 · `ARCH-DISSOLVES` when the attribute is never held in usable form (truncating geolocation takes it outside the 1,850 ft definition) · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `categories:` **government-id-numbers, financial-account-credentials, precise-geolocation, racial-ethnic-origin, religious-beliefs, trade-union-membership, communications-contents, genetic, biometric, health, sexual-orientation** - Government identifiers; account credentials; precise geolocation (within 1,850 ft); racial or ethnic origin; religious or philosophical beliefs; union membership; contents of mail, email and text messages not addressed to the business; genetic data; biometric data used to identify; health; sex life or sexual orientation. Also citizenship or immigration status and neural data, for which the vocabulary has no slug. Gender identity is not in the list and was removed from this cell on 2026-11-14. (§ 1798.140(ae)) `[VERIFY - Read in a reproduction of the Legislature's text (updated 2026-01-01); the official page and the agency's statute PDF could not be fetched.]`  
  <sub>from 2020-01-01 · [secondary](https://california.public.law/codes/civil_code_section_1798.140), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, portability, opt-out-of-sale, limit-sensitive, adm** - Know/access and portability § 1798.100; delete § 1798.105 (no soft-delete); correct § 1798.106; opt out of sale/sharing §§ 1798.120, 1798.135; limit sensitive PI § 1798.121; non-discrimination § 1798.125. ADMT (pre-use notice, opt-out, access to logic) under the 2026 regulations, compliance by 2027-01-01. No GDPR-style restriction or objection rights. (§§ 1798.100-1798.125; tit. 11)  
  <sub>from 2020-01-01 · `PROCEDURAL` · suite: `skills/consent-language/references/rights-language.md`, 2026-07-17</sub>
- `response_days:` **45** - Plus a 45-day extension notified within the first 45. Opt-outs: 15 business days.  
  <sub>from 2020-01-01 · suite: `skills/consent-language/references/rights-language.md`, 2026-07-17</sub>
- DROP (Delete Request and Opt-out Platform): a statutory one-stop erasure mechanism distinct from § 1798.105. Live for consumers 2026-01-01; registered data brokers process requests from 2026-08-01 (retrieve at least every 45 days, delete within 90 days absent an exception). Reaches registered data brokers only.  
  <sub>from 2026-01-01 · `PROCEDURAL` · `ARCH-DISSOLVES` when the holding was never collected · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- DROP response cycle shortened from 45 to 30 days.  
  <sub>**enacted, commencement not fixed** · [secondary](https://www.mcdermottlaw.com/insights/californias-fall-2026-privacy-roundup-expanded-ccpa-deletion-rights-and-more/), 2026-11-12</sub>
- The deletion right extends to all information the business has collected about the consumer, including third-party-sourced data, not only what it collected from them. A business may keep a suppression list so the data stays deleted as new third-party data arrives. (§ 1798.105 (as amended))  
  <sub>from 2027-01-01 · `PROCEDURAL` · `ARCH-DISSOLVES` when no third-party enrichment data is acquired · [primary](https://privacy.ca.gov/2026/09/california-expands-privacy-protections-by-strengthening-deletion-rights/), 2026-11-12</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - PI may not be retained longer than reasonably necessary for the disclosed purpose; the notice must state the retention period per category or the criteria for it. Deletion on verifiable request under § 1798.105 - no soft-delete. (§§ 1798.100(a)(3), 1798.105)  
  <sub>from 2020-01-01 · P4/P6 · `ARCH-SATISFIES` · `ARCH-DISSOLVES` when holdings are never-collected or aggregate-only · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **none** - No regulator-notification duty in the CCPA; § 1798.150 creates breach liability instead. California's general breach statute (Civ. Code § 1798.82) is outside suite sources. The exposure is economic: reasonable security defeats the liability and minimized holdings shrink the class. (§ 1798.150)  
  <sub>from 2020-01-01 · `ARCH-SATISFIES` · `ARCH-DISSOLVES` when holdings are minimized · suite: `skills/consent-language/references/breach-notification.md`, 2026-07-17</sub>

## A9 - Children

- `age_source:` **statutory**  
  <sub>from 2020-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- `child_age:` **16** - No sale/sharing with actual knowledge the consumer is under 16 unless 13-16 authorize it themselves; under 13 needs parent or guardian authorization; willful disregard of age is actual knowledge. COPPA overlays for under 13. (§ 1798.120(c))  
  <sub>from 2020-01-01 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **none** - No transfer regime in suite sources; obligations follow the data by contract (service-provider terms), not geography. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2020-01-01</sub>

## A11 - Security safeguards

- `standard:` **principles** - Duty to implement and maintain reasonable security procedures, enforced through the breach private right of action. (§ 1798.150)  
  <sub>from 2020-01-01 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **risk-analysis-equivalent** - Not in the statute: the regulations require documented risk assessments before significant-risk processing (selling/sharing PI, sensitive PI, ADMT for significant decisions, training ADMT on PI). Pre-2026 activities assessed by 2027-12-31; first filing to the CPPA 2028-04-01. Annual cybersecurity audits for larger sellers/sharers, submissions phased 2028-04-01 / 2029 / 2030. (Cal. Code Regs. tit. 11)  
  <sub>from 2026-01-01 · `PROCEDURAL` · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
