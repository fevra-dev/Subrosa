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

- `scope:` **For-profit businesses doing business in California meeting any of: annual gross revenue over USD 25M as CPI-adjusted; buys, sells or shares personal information of 100,000 or more consumers or households; 50% or more of revenue from selling or sharing personal information** - The statute states the revenue test as USD 25,000,000 'as adjusted' under § 1798.199.95(d) and marks it as updated; the adjusted 2026 figure reported elsewhere is USD 26.625M and is not in this document. (Civ. Code § 1798.140(d)(1))  
  <sub>from 2020-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>
- `extraterritorial:` **yes** - Applies to a business that does business in California, wherever established, in respect of consumers who are California residents. (Civ. Code § 1798.140(d)(1), (i))  
  <sub>from 2020-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>

## A1 - Enforcement

- `authority:` **California Privacy Protection Agency (CPPA / CalPrivacy)** - The California Privacy Protection Agency is vested with full administrative power to implement and enforce the Act, governed by a five-member board. The Attorney General may also bring civil actions (§ 1798.199.90). (Civ. Code §§ 1798.199.10(a), 1798.199.40(a), 1798.199.90)  
  <sub>from 2020-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>
- `penalty_ceiling:` **USD 2,500 per violation; USD 7,500 per intentional violation or violation involving PI of consumers known to be under 16 (CPI-adjusted)** - Administrative fine (Agency) or civil penalty (Attorney General) of up to USD 2,500 per violation, or USD 7,500 per intentional violation or violation involving consumers known to be under 16. These are the base figures; both are CPI-adjusted under § 1798.199.95(d). (Civ. Code §§ 1798.155(a), 1798.199.55(a)(2), 1798.199.90(a))  
  <sub>from 2020-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>
- `admin_penalties:` **yes** - The Agency imposes administrative fines after a hearing on probable cause. (Civ. Code §§ 1798.155(a), 1798.199.55(a))  
  <sub>from 2020-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>
- `private_right_of_action:` **yes** - Breach only: a consumer whose non-encrypted, non-redacted personal information, or email with password, is taken because the business failed to keep reasonable security may sue for USD 100 to 750 per consumer per incident (base figures, CPI-adjusted) or actual damages, plus injunctive relief. Statutory damages need 30 days' written notice and a chance to cure. No general private right of action. (Civ. Code § 1798.150(a)-(b))  
  <sub>from 2020-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **notice-and-optout** - No lawful-basis concept: processing is permitted subject to notice at or before collection of the categories, purposes and retention periods, and to the consumer's rights. (Civ. Code § 1798.100(a)-(b))  
  <sub>from 2020-01-01 · `PROCEDURAL` · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>
- `default_posture:` **opt-out** - Opt-out of sale and sharing. A business that sells or shares must treat a qualifying opt-out preference signal as a valid opt-out and show whether it honoured it. It may not ask an opted-out consumer to opt back in for 12 months. (Civ. Code §§ 1798.120, 1798.135; 11 CCR §§ 7025, 7026)  
  <sub>from 2026-01-01 · `ARCH-SATISFIES` when GPC is honoured by a technical control · [primary](https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf), 2026-11-14</sub>
- `sensitive_consent:` **opt-out** - Not consent: a right to limit use of sensitive personal information to the listed permitted purposes, honoured within 15 business days; the business may not ask again for 12 months. Sensitive information not used to infer characteristics is outside the right. (Civ. Code § 1798.121; 11 CCR § 7027)  
  <sub>from 2026-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf), 2026-11-14</sub>
- Online-only businesses with a direct consumer relationship must offer a web form or portal for requests in addition to an email address.  
  <sub>from 2027-01-01 · `PROCEDURAL` · [secondary](https://www.mondaq.com/unitedstates/privacy-protection/1858026/californias-fall-2026-privacy-roundup-expanded-ccpa-deletion-rights-and-more), 2026-11-12</sub>
- Consent means a freely given, specific, informed and unambiguous indication of the consumer's wishes; agreement obtained through dark patterns is not consent. Choices must use plain language and be symmetrical. (§ 1798.140(h), (l); 11 CCR § 7004(a))  
  <sub>from 2020-01-01 · [secondary](https://cppa.ca.gov/pdf/enfadvisory202402.pdf), 2026-11-14</sub>

## A3 - Collection limitation

- `test_type:` **proportionality+necessity** - Collection, use, retention and sharing must be reasonably necessary and proportionate to the purposes for which the information was collected or processed, or to another disclosed, compatible purpose. Read in the statute; 11 CCR § 7002(d) bases the test on the minimum data needed, the possible negative impacts and the safeguards in place. (Civ. Code § 1798.100(c); 11 CCR § 7002(d))  
  <sub>from 2020-01-01 · P1 · `ARCH-DISSOLVES` · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>
- The minimisation principle also governs what a business may ask for when handling a consumer's own rights request: it may not demand more personal information than the request needs. (§ 1798.100(c); 11 CCR § 7002(d))  
  <sub>from 2020-01-01 · [secondary](https://cppa.ca.gov/pdf/enfadvisory202401.pdf), 2026-11-14</sub>

## A4 - Purpose limitation

- `purpose_binding:` **No use incompatible with the purposes disclosed at collection** - A business may not collect further categories or use information for purposes incompatible with the disclosed purpose without new notice, and may not further process it incompatibly. (Civ. Code § 1798.100(a)(1), (c))  
  <sub>from 2020-01-01 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` when purpose-binding is enforced by separation and scoped identifiers · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>

## A5 - Sensitive categories

- `sensitive_model:` **rights-based-list** - Trigger is the right to limit use plus special notice, not a processing prohibition. Always CRITICAL tier. (Civ. Code §§ 1798.121, 1798.140(ae))  
  <sub>from 2020-01-01 · `ARCH-DISSOLVES` when the attribute is never held in usable form (truncating geolocation takes it outside the 1,850 ft definition) · `PROCEDURAL` · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>
- `categories:` **government-id-numbers, financial-account-credentials, precise-geolocation, racial-ethnic-origin, religious-beliefs, trade-union-membership, communications-contents, genetic, biometric, health, sexual-orientation** - Government identifiers; account credentials; precise geolocation; racial or ethnic origin; religious or philosophical beliefs; union membership; contents of mail, email and text messages not addressed to the business; genetic data; biometric information used to identify; health; sex life or sexual orientation. Also citizenship or immigration status, neural data and the personal information of consumers the business knows are under 16, for which the vocabulary has no slug. Gender identity is not listed. Read in the regulations' definition, which restates the statute's list and adds under-16 data. (11 CCR § 7001(bbb); Civ. Code § 1798.140(ae))  
  <sub>from 2026-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf), 2026-11-14</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, portability, opt-out-of-sale, limit-sensitive, adm** - Know and access (§§ 1798.110, 1798.115); delete (§ 1798.105); correct (§ 1798.106); opt out of sale and sharing (§ 1798.120); limit use of sensitive personal information (§ 1798.121); no retaliation (§ 1798.125); disclosures delivered in a readily usable format the consumer can transmit to another entity (§ 1798.130(a)). Automated decisionmaking: pre-use notice, opt-out and access under the regulations (11 CCR §§ 7220-7222). No restriction or objection rights of the GDPR kind. (Civ. Code §§ 1798.105-1798.130; 11 CCR §§ 7022-7027, 7220-7222)  
  <sub>from 2020-01-01 · `PROCEDURAL` · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>
- `response_days:` **45** - 45 days from receipt, extendable once by 45 days with notice in the first 45 (statute); the regulations state the same as 45 calendar days extendable to 90 in total, with receipt confirmed in 10 business days. Opt-outs and requests to limit: within 15 business days. (Civ. Code § 1798.130(a)(2); 11 CCR §§ 7021, 7026(f)(1), 7027(g)(1))  
  <sub>from 2026-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>
- DROP (Delete Request and Opt-out Platform): a statutory one-stop erasure mechanism distinct from § 1798.105. Live for consumers 2026-01-01; registered data brokers process requests from 2026-08-01 (retrieve at least every 45 days, delete within 90 days absent an exception). Reaches registered data brokers only.  
  <sub>from 2026-01-01 · `PROCEDURAL` · `ARCH-DISSOLVES` when the holding was never collected · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- DROP response cycle shortened from 45 to 30 days.  
  <sub>**enacted, commencement not fixed** · [secondary](https://www.mcdermottlaw.com/insights/californias-fall-2026-privacy-roundup-expanded-ccpa-deletion-rights-and-more/), 2026-11-12</sub>
- The deletion right extends to all information the business has collected about the consumer, including third-party-sourced data, not only what it collected from them. A business may keep a suppression list so the data stays deleted as new third-party data arrives. (§ 1798.105 (as amended))  
  <sub>from 2027-01-01 · `PROCEDURAL` · `ARCH-DISSOLVES` when no third-party enrichment data is acquired · [primary](https://privacy.ca.gov/2026/09/california-expands-privacy-protections-by-strengthening-deletion-rights/), 2026-11-12</sub>
- From 2026-01-01: a business must let a consumer confirm the status of an opt-out, including one sent by an opt-out preference signal; requests to know reach back to 2022-01-01 where data is kept over 12 months; on correction the business must name the source of inaccurate data or tell the source itself, and keep corrected data corrected. (11 CCR §§ 7023(c), (i), 7025(c)(6), 7026(g))  
  <sub>from 2026-01-01 · [secondary](https://cppa.ca.gov/pdf/things_to_know_before_2026_updates.pdf), 2026-11-14</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Personal information may not be kept for longer than is reasonably necessary for each disclosed purpose, and the notice must state the retention period per category or the criteria for it. Deletion on request under § 1798.105. (Civ. Code §§ 1798.100(a)(3), 1798.105)  
  <sub>from 2020-01-01 · P4/P6 · `ARCH-SATISFIES` · `ARCH-DISSOLVES` when holdings are never-collected or aggregate-only · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>
- A deletion request is met by permanently and completely erasing the data from existing systems (archived or backup systems excepted until next accessed), de-identifying it or aggregating it, and by telling service providers, contractors and third-party recipients to delete. (11 CCR § 7022(b)-(d))  
  <sub>from 2026-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf), 2026-11-14</sub>

## A8 - Breach notification

- `clock_model:` **none** - The Act sets no regulator-notification duty; § 1798.150 creates breach liability instead. California's general breach statute (Civ. Code § 1798.82) is outside this record. (Civ. Code § 1798.150)  
  <sub>from 2020-01-01 · `ARCH-SATISFIES` · `ARCH-DISSOLVES` when holdings are minimized · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>

## A9 - Children

- `age_source:` **statutory** - The age thresholds are in the statute. (Civ. Code § 1798.120(c))  
  <sub>from 2020-01-01 · `PROCEDURAL` · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>
- `child_age:` **16** - A business with actual knowledge that a consumer is under 16 may not sell or share their personal information without opt-in: from the consumer at 13 to 15, from a parent or guardian under 13. Wilful disregard of age counts as actual knowledge. (Civ. Code § 1798.120(c); 11 CCR §§ 7070-7071)  
  <sub>from 2026-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>
- The personal information of consumers a business actually knows are under 16 is sensitive personal information, so the right to limit applies to it. Wilful disregard of age counts as actual knowledge. (11 CCR § 7001(bbb)(4))  
  <sub>from 2026-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **none** - The CCPA has no rule on transfers abroad; its duties follow the data through contracts with service providers, contractors and third parties. (Cal. Civ. Code § 1798.100 et seq.)  
  <sub>from 2020-01-01 · [primary](https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf), 2026-11-14</sub>

## A11 - Security safeguards

- `standard:` **principles** - A business must implement reasonable security procedures and practices appropriate to the nature of the personal information; failure exposes it to the breach action in § 1798.150. (Civ. Code §§ 1798.100(e), 1798.150)  
  <sub>from 2020-01-01 · P7 · `ARCH-SATISFIES` · [primary](https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf), 2026-11-14</sub>

## A12 - DPIA / PIA

- `dpia_model:` **risk-analysis-equivalent** - Not in the statute: the regulations require a documented risk assessment before selling or sharing personal information, processing sensitive personal information, using automated decisionmaking technology for a significant decision, certain automated inference, and training such technology. Activities begun before 2026 must be assessed by 2027-12-31; assessments from 2026 and 2027 go to the Agency by 2028-04-01; review every three years. Cybersecurity audit reports are due 2028-04-01, 2029-04-01 or 2030-04-01 by revenue band. (11 CCR §§ 7150-7157, 7120-7124)  
  <sub>from 2026-01-01 · `PROCEDURAL` · [primary](https://cppa.ca.gov/regulations/pdf/ccpa_statute_eff_20260101.pdf), 2026-11-14</sub>
