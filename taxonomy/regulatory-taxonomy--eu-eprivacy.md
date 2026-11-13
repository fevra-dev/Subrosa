# Sectoral Record: EU - ePrivacy Directive

> **GENERATED** from `taxonomy/data/eu-eprivacy.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `eu-eprivacy` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `eprivacy` | Directive 2002/58/EC as amended by 2009/136/EC; implemented in member-state law (UK: PECR 2003; DE: TKG 2021) | enacted 2002-07-12 · in force 2003-10-31 | 2026-11-12 ([source](https://trueprivacy.io/blog/gdpr-digital-omnibus-council-mandate)) |
| `digital-omnibus` | Digital Omnibus Regulation proposal, COM(2025) 837 - ePrivacy elements - Council mandate 2026-10-21 rewrites Art. 5(3); Parliament has no position; cookie changes would allow 24 months for national transposition after adoption | introduced 2025-11-19 | 2026-11-13 ([source](https://www.technology.org/2026/11/10/gdpr-changes-digital-omnibus-council-position/)) |

***Lex specialis* to GDPR:** where ePrivacy applies, GDPR legal bases do not substitute for ePrivacy consent. The only exit that is not a banner is truly anonymous analytics.

**Migration note (2026-11-12):** the prose record's reform watch named only the stalled 2017 ePrivacy Regulation. The live vehicle is now the Digital Omnibus (COM(2025) 837): the Commission proposed moving cookie rules into the GDPR; the Council's mandate of 2026-10-21 deleted that and instead rewrites Art. 5(3) of this Directive. Still a proposal - carried below as a proposed cell.

## S0 - Scope trigger

**Data:** terminal-equipment · **Where:** eu, uk

**(a) Storing or accessing information on terminal equipment** - cookies, localStorage, IndexedDB, pixels, link decoration, canvas or audio fingerprinting, any device read or write - **or (b) processing in the electronic-communications sector** (traffic and location data). EU-facing services regardless of establishment. In the UK the same rules run through PECR 2003.

## S1 - Enforcement

- `authority:` **National authorities under member-state implementations (CNIL the strictest: equal-prominence reject, 13-month consent validity)**  
  <sub>from 2003-10-31 · suite: `skills/consent-language/references/cookie-consent.md`, 2026-07-05</sub>
- UK: since 2026-02-05 PECR breaches face the UK GDPR penalty regime (GBP 17.5M or 4% of global turnover), and analytics and functionality cookies gained consent exemptions under the Data (Use and Access) Act 2025.  
  <sub>from 2003-10-31 · [secondary](https://bratby.law/data-use-and-access-act-2025-commencement/), 2026-11-12</sub>

## S2 - Obligation spine

- **Art. 5(3):** prior, informed, GDPR-quality consent before any terminal-equipment storage or access. Exempt: strictly necessary only (session auth, load balancing, cart, consent storage). Analytics, ads, A/B testing and social plugins are not exempt, even first-party. (Art. 5(3))  
  <sub>from 2003-10-31 · `PROCEDURAL` · `ARCH-DISSOLVES` when analytics are truly anonymous (Recital 26 grade) and nothing is stored on or read from the device · suite: `skills/consent-language/references/cookie-consent.md`, 2026-07-05</sub>
- **Art. 6 traffic data:** only for transmission, billing, interconnection, fraud detection and network management; erase or anonymize afterwards. Not usable for analytics or advertising without consent. **Art. 9 location data:** consent per value-added service, withdrawable per session. **Art. 13:** prior consent for email/SMS/automated marketing, with a soft opt-in for existing customers. (Arts. 6, 9, 13)  
  <sub>from 2003-10-31 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- The Commission proposed moving terminal-equipment rules for personal data into new GDPR Arts. 88a and 88b, with a duty on browsers to carry machine-readable consent signals. The Council mandate (2026-10-21) deletes both: the rules stay in Art. 5(3), amended directly, and the browser-signal duty is gone. Incident reporting would move to shared entry points with GDPR, NIS2 and DORA. Cookie changes would allow 24 months for national transposition after adoption.  
  <sub>**proposed** (digital-omnibus, not law) · [secondary](https://legal247.no/en/insights/digital-omnibus-gdpr/), 2026-11-13</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A2** `default_posture:` **opt-in** - Consent before the tag fires replaces every other basis for terminal access. GPC is valid for withdrawal (EDPB Opinion 8/2024), not for initial consent. (Art. 5(3))  
  <sub>from 2003-10-31 · `ARCH-SATISFIES` when consent state gates script loading technically · suite: `skills/consent-language/references/cookie-consent.md`, 2026-07-05</sub>
- **A3** `test_type:` **necessity** - The strictly-necessary exemption is a necessity test applied per cookie. (Art. 5(3))  
  <sub>from 2003-10-31 · suite: `skills/consent-language/references/cookie-consent.md`, 2026-07-05</sub>
- **A4** `purpose_binding:` **Closed statutory purpose list for traffic data** (Art. 6)  
  <sub>from 2003-10-31 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>
- **A7** `deletion_duty:` **self-executing** - Traffic data must be erased or anonymized when no longer needed for transmission. (Art. 6)  
  <sub>from 2003-10-31 · P4 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-05</sub>

## S4 - Interactions

- **layers** `eu-gdpr-uk` - Sits over GDPR and imports its consent definition (Art. 4(11)). Refused patterns per Planet49 C-673/17: pre-ticked boxes, cookie walls, 'by continuing'.

## S5 - Defined lists

- `identifiers:` **session-authentication, load-balancing, shopping-cart, consent-storage** - Consent-exempt (strictly necessary) classes. The non-compliant-pattern table lives in the cookie-consent reference.  
  <sub>from 2003-10-31 · suite: `skills/consent-language/references/cookie-consent.md`, 2026-07-05</sub>
