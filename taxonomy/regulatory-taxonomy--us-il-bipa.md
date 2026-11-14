# Sectoral Record: United States (Illinois) - BIPA

> **GENERATED** from `taxonomy/data/us-il-bipa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `us-il-bipa` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `bipa` | Biometric Information Privacy Act, 740 ILCS 14/1 et seq. | enacted 2008-10-03 · in force 2008-10-03 | 2026-11-12 ([source](https://secureprivacy.ai/blog/illinois-bipa-2026-guide)) |
| `sb-2979` | SB 2979 - amendment to BIPA § 20 (damages) | enacted 2024-08-02 · in force 2024-08-02 | 2026-11-12 ([source](https://blogs.duanemorris.com/classactiondefense/2026/04/03/seventh-circuit-holds-bipa-amendment-applies-retroactively-reversing-three-illinois-federal-court-decisions/)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Illinois Supreme Court ruling on whether SB 2979 applies to cases pending at enactment | None found. Seventh Circuit (Clay, 2026-04-01) says yes; most Illinois circuit courts had said no | 2026-11-12 ([source](https://secureprivacy.ai/blog/illinois-bipa-2026-guide)) |

**The dominant dissolution:** do not collect biometrics if a PIN or password works; on-device matching (templates never leave the device or TEE) collapses the entire exposure.

**Migration note (2026-11-12):** the prose record (stamped 2026-07-05) described per-collection accrual ("500 employees scanned daily = hundreds of thousands of violations"). That stopped being the damages rule on 2024-08-02, when SB 2979 limited a person to one recovery per collection method. The Seventh Circuit applied the amendment to pending cases in *Clay v. Union Pacific* (2026-04-01); Illinois state courts are split and are not bound by it.

## S0 - Scope trigger

**Data:** biometric · **Where:** us · **Within:** Illinois (il) · (740 ILCS 14/10)

**Biometric identifiers or information x private entity x Illinois nexus.** Covered: retina or iris scan, fingerprint, voiceprint, scan of hand or face geometry. Not covered: photographs, signatures, physical descriptions, demographics.

## S1 - Enforcement

- `authority:` **No regulator: enforced by private action** - The Act names no regulator; it is enforced through the private right of action in state circuit court or as a supplemental federal claim. Read in the Illinois Compiled Statutes on the General Assembly's site. (740 ILCS 14/20(a))  
  <sub>from 2008-10-03 · [primary](https://ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004), 2026-11-14</sub>
- `private_right_of_action:` **yes** - Any person aggrieved by a violation may sue, and may recover liquidated or actual damages, attorneys' fees and costs including expert fees, and injunctive relief. (740 ILCS 14/20(a))  
  <sub>from 2008-10-03 · [primary](https://ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004), 2026-11-14</sub>
- `penalty_ceiling:` **USD 1,000 per negligent violation, USD 5,000 per intentional or reckless violation, accruing per collection with no aggregate cap** - Before P.A. 103-769: liquidated damages of USD 1,000 per negligent violation or USD 5,000 per intentional or reckless one, or actual damages if greater, plus fees. Cothron v. White Castle (Ill. 2023) held that a claim accrued with each scan; P.A. 103-769 (in force 2024-08-02) now counts repeated collection from one person by one method as a single violation. (740 ILCS 14/20 (as in force before P.A. 103-769)) `[VERIFY - The pre-amendment text was read in a 2021 bill that reproduces the section; Cothron was not re-read.]`  
  <sub>from 2008-10-03 until 2024-08-02 · [primary](https://www.ilga.gov/legislation/102/SB/PDF/10200SB0056.pdf), 2026-11-14</sub>
- `penalty_ceiling:` **USD 1,000 per negligent violation, USD 5,000 per intentional or reckless violation - at most one recovery per person for repeated collection of the same identifier by the same method** - USD 1,000 or actual damages for a negligent violation; USD 5,000 or actual damages for an intentional or reckless one. Since 2024-08-02, repeated collection of the same identifier from the same person by the same method, or repeated disclosure to the same recipient, is a single violation with at most one recovery. (740 ILCS 14/20(a)-(c) (P.A. 103-769))  
  <sub>from 2024-08-02 · [primary](https://ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004), 2026-11-14</sub>

## S2 - Obligation spine

- **§ 15(a)** - a written, public retention-and-destruction policy before any collection: destroy at purpose satisfaction or within 3 years of the last interaction. (740 ILCS 14/15(a))  
  <sub>from 2008-10-03 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **§ 15(b)** - informed written release before collection: purpose and duration disclosed, signed. (740 ILCS 14/15(b))  
  <sub>from 2008-10-03 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **§ 15(c)** - no selling, leasing, trading or profiting from biometric data. Absolute: only a design that cannot monetize biometrics complies. (740 ILCS 14/15(c))  
  <sub>from 2008-10-03 · `ARCH-MANDATES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **§ 15(d)** - no disclosure absent consent, legal requirement or warrant. (740 ILCS 14/15(d))  
  <sub>from 2008-10-03 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A2** `sensitive_consent:` **opt-in-explicit** - Before collecting a biometric identifier or biometric information, a private entity must tell the subject in writing that it is being collected or stored, state the specific purpose and length of term, and obtain a written release, which may be an electronic signature. (740 ILCS 14/10, 14/15(b))  
  <sub>from 2008-10-03 · [primary](https://ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004), 2026-11-14</sub>
- **A4** A private entity may not sell, lease, trade or otherwise profit from biometric data, and may disclose it only with consent, to complete a financial transaction the subject requested, or where law, a warrant or a subpoena requires. The Act does not apply to GLBA financial institutions or to government contractors acting for a public body. (740 ILCS 14/15(c)-(d), 14/25)  
  <sub>from 2008-10-03 · [primary](https://ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004), 2026-11-14</sub>
- **A5** `categories:` **biometric** - Biometric identifiers and information derived from them and used to identify an individual. (740 ILCS 14/10)  
  <sub>from 2008-10-03 · P1 · `ARCH-DISSOLVES` when matching is on-device and no template leaves it · [primary](https://ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004), 2026-11-14</sub>
- **A7** `deletion_duty:` **self-executing** - A public written policy must set a retention schedule and require permanent destruction once the initial purpose is satisfied or within 3 years of the individual's last interaction, whichever comes first. (740 ILCS 14/15(a))  
  <sub>from 2008-10-03 · P4 · [primary](https://ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004), 2026-11-14</sub>
- **A11** `standard:` **principles** - Biometric data must be stored, transmitted and protected using the reasonable standard of care in the entity's industry, and at least as protectively as its other confidential and sensitive information. (740 ILCS 14/15(e))  
  <sub>from 2008-10-03 · `ARCH-SATISFIES` · [primary](https://ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004), 2026-11-14</sub>

## S4 - Interactions

- **hardens** `us-ca-ccpa` - CCPA treats biometric data as sensitive PI with a limit-use right; BIPA's written release plus private action is strictly harder where both apply. State variants (TX CUBI, WA My Health My Data, NYC LL 894) are registered in stubs only.

## S5 - Defined lists

- `identifiers:` **retina-or-iris-scan, fingerprint, voiceprint, hand-geometry-scan, face-geometry-scan** - Retina or iris scan, fingerprint, voiceprint, and scan of hand or face geometry. Excluded: writing samples, signatures, photographs, demographic data, physical descriptions, biological samples for scientific testing, and information captured in a health care setting or under HIPAA. (740 ILCS 14/10)  
  <sub>from 2008-10-03 · [primary](https://ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004), 2026-11-14</sub>
