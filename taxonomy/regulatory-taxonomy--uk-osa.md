# Sectoral Record: United Kingdom - Online Safety Act (age assurance)

> **GENERATED** from `taxonomy/data/uk-osa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `uk-osa` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `osa` | Online Safety Act 2023 (c. 50); Ofcom codes and guidance - illegal-content duties from March 2025; children's safety duties and highly effective age assurance from 2025-07-25 | enacted 2023-10-26 · in force 2025-07-25 | 2026-11-12 ([source](https://www.ofcom.org.uk/online-safety/protecting-children/online-safety-industry-bulletin-october-2026)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Ofcom enforcement, new codes measures, and the planned under-16 social-media restrictions | New age-assurance enforcement and a 'vet your vendor' resource this quarter; categorisation register published 2026-07-10; under-16 ban planned, not yet law | 2026-11-12 ([source](https://www.ofcom.org.uk/online-safety/protecting-children/online-safety-industry-bulletin-october-2026)) |

**Why this record exists:** the first regime to *mandate* the problem the dissolution map already answers with ZK age predicates. Two implementations of the same duty: retention-based ID checks are a surveillance honeypot; a ZK age proof meets the "highly effective" bar while holding nothing. Companion: conflict C5 in `regulatory-taxonomy--conflicts.md`.

**Migration note (2026-11-12):** enforcement has moved from programme to penalties since the prose record: fines on adult services in February 2026 (largest GBP 1.35M) and on 4chan in March 2026 (GBP 450,000); a duty to report CSEA content from April 2026; the categorisation register published 2026-07-10, which switches on extra duties for Category 1 and 2A services. Ofcom's October 2026 bulletin also notes a planned under-16 social-media ban; existing duties stay in force meanwhile.

## S0 - Scope trigger

**Data:** online-service, children · **Where:** uk

**Services with UK users** that (a) publish their own pornographic content (Part 5), or (b) are user-to-user or search services where children can encounter primary priority content - pornography, and content encouraging suicide, self-harm or eating disorders (Part 3). Applies by UK-user linkage, not establishment.

## S1 - Enforcement

- `authority:` **Ofcom**  
  <sub>from 2025-07-25 · [primary](https://www.ofcom.org.uk/online-safety/protecting-children/online-safety-industry-bulletin-october-2026), 2026-11-12</sub>
- `penalty_ceiling:` **GBP 18M or 10% of qualifying worldwide revenue, whichever is greater; business-disruption measures; senior-manager criminal liability for ignoring information notices** - Largest penalty to date: GBP 1.35M (8579 LLC, February 2026), plus GBP 50,000 for failing to answer an information request.  
  <sub>from 2025-07-25 · [secondary](https://www.lewissilkin.com/en/insights/2026/02/24/ofcom-keeps-busy-with-online-safety-investigations-102mk78), 2026-11-12</sub>
- `admin_penalties:` **yes**  
  <sub>from 2025-07-25 · [secondary](https://www.rpclegal.com/snapshots/consumer/summer-2026/ofcom-fines-4chan-for-breaches-of-online-safety-act/), 2026-11-12</sub>

## S2 - Obligation spine

- **Highly effective age assurance:** checks must be technically accurate, robust, reliable and fair. Self-declaration is not permissible. Accepted methods include facial age estimation, ID document plus liveness, open-banking or credit-card checks, mobile-operator age flags, and digital identity wallets.  
  <sub>from 2025-07-25 · `PROCEDURAL` · `ARCH-SATISFIES` when a ZK age proof or verify-and-discard check meets the bar without retaining identity data · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- **Data protection runs alongside:** the age check is itself processing under UK GDPR and must be data-minimizing - verify age, do not build an identity record. Ofcom and the ICO published an updated joint statement on age assurance in March 2026.  
  <sub>from 2025-07-25 · `ARCH-SATISFIES` · [secondary](https://www.scl.org/regulators-warn-tech-platforms-that-age-assurance-must-actually-work/), 2026-11-12</sub>
- **CSEA reporting:** regulated providers must report detected, unreported child sexual exploitation and abuse content to the National Crime Agency. `[VERIFY - commencement given only as 'April 2026' in the source; the day is assumed]`  
  <sub>from 2026-04-01 · `PROCEDURAL` · [secondary](https://wiggin.co.uk/?p=27726), 2026-11-12</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A3** Minimization applies to the age check itself: retaining verification documents is the non-compliant pattern; verify-and-discard is the compliant one.  
  <sub>from 2025-07-25 · P1/P4 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- **A5** `categories:` **biometric** - Verification data (face scan, ID image) is biometric or special-category the moment it is collected - the argument against retention-based methods.  
  <sub>from 2025-07-25 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- **A9** `age_source:` **statutory**  
  <sub>from 2025-07-25 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- **A9** `child_age:` **18** - Age *assurance* (prove the age band) is a hard gate, distinct from age of *consent*: the standard moves from GDPR's reasonable efforts to highly effective.  
  <sub>from 2025-07-25 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
- **A12** `dpia_model:` **mandatory-triggered** - Children's access assessment and risk assessments are mandatory; categorised (Category 1 and 2A) services carry additional risk-assessment duties since the register of 2026-07-10.  
  <sub>from 2025-07-25 · `PROCEDURAL` · [primary](https://www.ofcom.org.uk/online-safety/protecting-children/online-safety-industry-bulletin-october-2026), 2026-11-12</sub>

## S4 - Interactions

- **layers** `eu-gdpr-uk` - Sits alongside UK GDPR: age assurance is processing, regulated jointly by Ofcom and the ICO.
- **parallels** `us-coppa` - Parallels COPPA and the US state age-verification wave: *Free Speech Coalition v. Paxton*, 606 U.S. 461 (2025), upheld Texas's mandate under intermediate scrutiny. The privacy cost of ID-based checks is exactly what a ZK age predicate removes.

## S5 - Defined lists

- `identifiers:` **pornography, suicide-content, self-harm-content, eating-disorder-content** - Primary priority content.  
  <sub>from 2025-07-25 · suite: `.fable/reconciliation-log.md`, 2026-07-17</sub>
