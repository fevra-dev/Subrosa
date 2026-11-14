# Sectoral Record: United States - COPPA

> **GENERATED** from `taxonomy/data/us-coppa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `us-coppa` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `coppa` | COPPA, 15 U.S.C. §§ 6501-6506; FTC COPPA Rule, 16 CFR Part 312 | enacted 1998-10-21 · in force 2000-04-21 | 2026-11-12 ([source](https://privacylawmap.com/blog/coppa-rule-amendments-april-2026-compliance-checklist)) |
| `rule-2025` | COPPA Rule amendments, 90 FR 16970 - published 2025-04-22; compliance date 2026-04-22 (safe-harbor provisions § 312.11(d)(1), (d)(4), (g) earlier); the statute itself was not amended | enacted 2025-04-22 · in force 2025-06-23 | 2026-11-12 ([source](https://www.privacylawnetwork.com/news/coppa-rule-2025-amendments.html)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| FTC enforcement under the amended Rule, and the next civil-penalty inflation adjustment | FTC named children's privacy a 2026 priority; no extension of the 2026-04-22 date in the Federal Register | 2026-11-12 ([source](https://www.privacylawnetwork.com/news/coppa-rule-2025-amendments.html)) |

**Migration note (2026-11-12):** the prose record (stamped 2026-07-17, "verification pass") described the Rule as "amended 2013; 2023 amendments proposed - verify status". The amendments were finalized in the Federal Register on 2025-04-22 (90 FR 16970), took effect 2025-06-23, and their compliance date passed on 2026-04-22. The cells dated 2026-04-22 below carry what changed.

## S0 - Scope trigger

**Data:** children · **Where:** us · (16 CFR § 312.2)

**PI of a child under 13 x (child-directed service or actual knowledge).** "Directed to children" turns on subject matter, visuals, characters, ads and models. Mixed-audience services: COPPA attaches per user on actual knowledge. Applies regardless of operator location if directed at US children.

## S1 - Enforcement

- `authority:` **FTC; state attorneys general may sue as parens patriae** - The chapter is enforced by the Commission under the FTC Act, and by the banking, credit-union, transport and farm-credit regulators for entities under them; a state attorney general may bring a civil action for injunctions, compliance, damages or restitution. (15 U.S.C. §§ 6504(a)(1), 6505(a)-(b))  
  <sub>from 2000-04-21 · [primary](https://www.govinfo.gov/link/uscode/15/6505), 2026-11-14</sub>
- `penalty_ceiling:` **Civil penalties up to USD 53,088 per violation** - Raised from USD 51,744 with effect from 2025-01-17. No 2026 adjustment was made: OMB cancelled the 2026 inflation multiplier (M-26-11, 2026-04-17), so the 2025 amount stands. (FTC Act § 5(m)(1)(A); 16 CFR § 1.98)  
  <sub>from 2000-04-21 · [primary](https://www.ftc.gov/node/87476), 2026-11-12</sub>
- `private_right_of_action:` **no** - Enforcement is assigned to the FTC, other federal regulators and state attorneys general; the chapter gives individuals no right to sue. (15 U.S.C. §§ 6504-6505)  
  <sub>from 2000-04-21 · [primary](https://www.govinfo.gov/link/uscode/15/6504), 2026-11-14</sub>

## S2 - Obligation spine

- **Verifiable parental consent before collection** - approved methods per § 312.5(b): email-plus, print-and-send, video conference, government-ID check (delete afterward), credit card, knowledge-based authentication. Email alone is not verifiable. The 2025 amendments allow additional methods. (15 U.S.C. § 6502(b)(1)(A); 16 CFR § 312.5)  
  <sub>from 2000-04-21 · `PROCEDURAL` · `ARCH-SATISFIES` when verification is ephemeral: check, then delete · suite: `skills/consent-language/references/childrens-consent.md`, 2026-07-17</sub>
- **Separate verifiable parental consent for disclosure to third parties** (including for advertising or AI training), unless the disclosure is integral to the service. (16 CFR § 312.5(a)(2))  
  <sub>from 2026-04-22 · `PROCEDURAL` · `ARCH-DISSOLVES` when children's data is never disclosed to third parties · [secondary](https://www.privacylawnetwork.com/news/coppa-rule-2025-amendments.html), 2026-11-12</sub>
- **Notice** - direct notice to the parent before collection with context-specific content, plus a prominent online notice at the home page and every collection point (§ 312.4). From 2026-04-22 the online notice must name the identities and categories of third-party recipients. (16 CFR § 312.4)  
  <sub>from 2000-04-21 · `PROCEDURAL` · [secondary](https://bbbprograms.org/media/insights/blog/coppa-amended), 2026-11-12</sub>
- **Neutral age screening and parental rights** - no PI collection after an under-13 signal, no re-ask, no bypassable gates (actual knowledge accrues on circumventable screens). Parents may review, delete, refuse further collection, and revoke.  
  <sub>from 2000-04-21 · `ARCH-MANDATES` when the age gate collects no PI and cannot be bypassed · `PROCEDURAL` · suite: `skills/consent-language/references/childrens-consent.md`, 2026-07-17</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A2** `default_posture:` **opt-in** - Verifiable parental consent before any collection, use or disclosure of a child's personal information; disclosure to third parties needs separate consent unless integral to the service. Read in the eCFR as of 2026-10-22. (16 CFR § 312.5(a))  
  <sub>from 2000-04-21 · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312), 2026-11-14</sub>
- **A3** `test_type:` **necessity** - An operator may not condition a child's participation on disclosing more personal information than is reasonably necessary to take part. (16 CFR § 312.7)  
  <sub>from 2000-04-21 · P1 · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312), 2026-11-14</sub>
- **A7** `deletion_duty:` **self-executing** - Personal information collected from a child may be kept only as long as reasonably necessary for the purpose it was collected for, never indefinitely, under a written retention policy published in the notice. Parents may direct deletion. (16 CFR §§ 312.6, 312.10)  
  <sub>from 2000-04-21 · P4 · `ARCH-SATISFIES` · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312), 2026-11-14</sub>
- **A9** `age_source:` **statutory** - The Rule defines a child. (16 CFR § 312.2)  
  <sub>from 2000-04-21 · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312), 2026-11-14</sub>
- **A9** `child_age:` **13** - A child is an individual under the age of 13. (16 CFR § 312.2)  
  <sub>from 2000-04-21 · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312), 2026-11-14</sub>

## S4 - Interactions

- **layers** `us-ca-ccpa` - Sits under CCPA's minor provisions (13-16 opt-in, § 1798.120(c)).
- **parallels** `eu-gdpr-uk` - The UK Age Appropriate Design Code imposes broader under-18 design duties.
- **conflicts** - Conflict C5 in `regulatory-taxonomy--conflicts.md`: verifiable parental consent creates verification data. Resolution: ephemeral verification, delete after check; architectural end-state: ZKP age and guardianship proofs.

## S5 - Defined lists

- `identifiers:` **name, address, email, phone, social-security-number, persistent-identifiers, photo-video-audio-of-child, geolocation, anything-permitting-contact** - Personal information includes a name, a physical address, online contact information, a screen name that works as one, a phone number, a government identifier, a persistent identifier such as a cookie, IP address or device ID, a photo, video or audio file with the child's image or voice, geolocation down to street or city, biometric identifiers, and information combined with any of these. A child is under 13. Read in the eCFR as of 2026-06-16. (16 CFR § 312.2 'personal information', 'child')  
  <sub>from 2000-04-21 until 2026-04-22 · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312/section-312.2), 2026-11-14</sub>
- `identifiers:` **name, address, email, phone, social-security-number, persistent-identifiers, photo-video-audio-of-child, geolocation, anything-permitting-contact, biometric-identifiers, government-issued-identifiers** - The definition lists: name; address; online contact information; screen or user name functioning as contact information; telephone number; government-issued identifiers such as Social Security, state ID, birth certificate or passport numbers; persistent identifiers; photo, video or audio of the child; geolocation precise to street and city; biometric identifiers such as fingerprints, iris patterns, DNA, voiceprints, gait and faceprints; and information combined with any of these. (16 CFR § 312.2 'personal information')  
  <sub>from 2026-04-22 · [primary](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312), 2026-11-14</sub>
