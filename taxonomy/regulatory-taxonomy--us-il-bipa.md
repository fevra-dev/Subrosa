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

- `authority:` **No regulator: enforced by private action**  
  <sub>from 2008-10-03 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- `private_right_of_action:` **yes** - The defining feature: no proof of actual harm required; fees and costs; 5-year limitation period. Size controls against class-action exposure, not regulator fines. (740 ILCS 14/20)  
  <sub>from 2008-10-03 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- `penalty_ceiling:` **USD 1,000 per negligent violation, USD 5,000 per intentional or reckless violation, accruing per collection with no aggregate cap** - The per-scan accrual rule of *Cothron v. White Castle* (Ill. 2023). (740 ILCS 14/20)  
  <sub>from 2008-10-03 until 2024-08-02 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- `penalty_ceiling:` **USD 1,000 per negligent violation, USD 5,000 per intentional or reckless violation - at most one recovery per person for repeated collection of the same identifier by the same method** - Whether this reaches cases filed before 2024-08-02 is unsettled in state court (see watch). (740 ILCS 14/20 (as amended))  
  <sub>from 2024-08-02 · [secondary](https://www.afslaw.com/perspectives/privacy-counsel/damages-limiting-amendment-bipa-applies-retroactively), 2026-11-12</sub>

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

- **A2** `sensitive_consent:` **opt-in-explicit** - Written release only; no implied or deemed path, no opt-out alternative. (740 ILCS 14/15(b))  
  <sub>from 2008-10-03 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A5** `categories:` **biometric** - Biometrics are CRITICAL with a written-release trigger - a stricter consent form than any omnibus regime.  
  <sub>from 2008-10-03 · P1 · `ARCH-DISSOLVES` when matching is on-device and no template leaves it · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A7** `deletion_duty:` **self-executing** - A statutory TTL: a mandatory public retention schedule, required before collection. (740 ILCS 14/15(a))  
  <sub>from 2008-10-03 · P4 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A11** `standard:` **principles** - Comparative standard: store and transmit at least as carefully as other confidential data, to the industry standard of care. (740 ILCS 14/15(e))  
  <sub>from 2008-10-03 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S4 - Interactions

- **hardens** `us-ca-ccpa` - CCPA treats biometric data as sensitive PI with a limit-use right; BIPA's written release plus private action is strictly harder where both apply. State variants (TX CUBI, WA My Health My Data, NYC LL 894) are registered in stubs only.

## S5 - Defined lists

- `identifiers:` **retina-or-iris-scan, fingerprint, voiceprint, hand-geometry-scan, face-geometry-scan** (740 ILCS 14/10)  
  <sub>from 2008-10-03 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
