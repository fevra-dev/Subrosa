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

- `authority:` **National authorities designated by each member state** - Member states set penalties that are effective, proportionate and dissuasive, and give the competent national authority power to order infringements to stop and to investigate. Which body enforces the cookie rule differs by state (in France, the CNIL). (Directive 2002/58/EC Art. 15a(1)-(3))  
  <sub>from 2003-10-31 · [primary](https://www.legislation.gov.uk/eudr/2002/58/article/15a), 2026-11-14</sub>
- UK: since 2026-02-05 PECR breaches face the UK GDPR penalty regime (GBP 17.5M or 4% of global turnover), and analytics and functionality cookies gained consent exemptions under the Data (Use and Access) Act 2025.  
  <sub>from 2003-10-31 · [secondary](https://bratby.law/data-use-and-access-act-2025-commencement/), 2026-11-12</sub>

## S2 - Obligation spine

- **Art. 5(3):** storing or accessing information in a user's terminal equipment only with consent, given after clear and comprehensive information including the purposes. Two exemptions: storage or access solely to transmit a communication, and storage or access strictly necessary for a service the user explicitly requested. Analytics, ads, A/B testing and social plugins are not exempt, even first-party (regulator guidance, not the article). **Art. 4:** providers of public communications services notify personal data breaches to the authority without undue delay and to individuals where adversely affected, unless the data was rendered unintelligible. (Arts. 4(3), 5(3)) `[VERIFY - Read in a third-party reproduction of the EUR-Lex consolidated text (02002L0058-20091219), stated to be extracted mechanically and verified verbatim; EUR-Lex pages do not render for fetch.]`  
  <sub>from 2003-10-31 · `PROCEDURAL` · `ARCH-DISSOLVES` when analytics are truly anonymous (Recital 26 grade) and nothing is stored on or read from the device · [primary](https://edlaw.eduverse.com/docs/jurisdiction/int/eu/eprivacy/SECURITY-AND-CONFIDENTIALITY.md), 2026-11-14</sub>
- **Art. 6 traffic data:** erase or anonymise once no longer needed for transmission; billing and interconnection only until the bill can no longer be challenged; marketing and value-added services only with prior, withdrawable consent and after saying which data and for how long; processing limited to staff handling billing, traffic management, enquiries, fraud detection, marketing or value-added services. **Art. 9 location data:** only anonymised or with consent, to the extent a value-added service needs, after information on type, purpose, duration and third parties; consent withdrawable, and refusable temporarily per connection or transmission, free of charge. **Art. 13** (prior consent for e-mail and SMS marketing, soft opt-in for existing customers) was not read. (Arts. 6, 9) `[VERIFY - Read in a third-party reproduction of the EUR-Lex consolidated text (02002L0058-20091219), stated to be extracted mechanically and verified verbatim; EUR-Lex pages do not render for fetch.]`  
  <sub>from 2003-10-31 · `PROCEDURAL` · [primary](https://edlaw.eduverse.com/docs/jurisdiction/int/eu/eprivacy/TRAFFIC-AND-LOCATION-DATA.md), 2026-11-14</sub>
- The Commission proposed moving terminal-equipment rules for personal data into new GDPR Arts. 88a and 88b, with a duty on browsers to carry machine-readable consent signals. The Council mandate (2026-10-21) deletes both: the rules stay in Art. 5(3), amended directly, and the browser-signal duty is gone. Incident reporting would move to shared entry points with GDPR, NIS2 and DORA. Cookie changes would allow 24 months for national transposition after adoption.  
  <sub>**proposed** (digital-omnibus, not law) · [secondary](https://legal247.no/en/insights/digital-omnibus-gdpr/), 2026-11-13</sub>
- Direct marketing by automated calling systems, fax or e-mail needs the subscriber's or user's prior consent. Exception: a business that obtained contact details in the context of a sale may market its own similar products to that customer, if a free, simple opt-out was offered at collection and is offered in every message. Member States choose opt-in or opt-out for other means. Disguising or concealing the sender's identity, or giving no valid opt-out address, is prohibited. Paragraphs 1 and 3 protect natural-person subscribers; anyone adversely affected, including a provider protecting its business interests, may bring legal proceedings. (Art. 13(1)-(6)) `[VERIFY - Read in a copy of the EUR-Lex consolidated text (02002L0058, 19.12.2009) hosted by Japan's Ministry of Internal Affairs and Communications, not on EUR-Lex.]`  
  <sub>from 2003-10-31 · `PROCEDURAL` · [primary](https://www.soumu.go.jp/main_content/000196314.pdf), 2026-11-14</sub>
- Providers of publicly available electronic communications services notify personal data breaches to the national authority without undue delay, and to subscribers or individuals likely to be adversely affected; individual notice is not needed where technological protection made the data unintelligible. Member States set effective, proportionate and dissuasive penalties. (Arts. 4(3), 15a) `[VERIFY - Read in a copy of the EUR-Lex consolidated text (02002L0058, 19.12.2009) hosted by Japan's Ministry of Internal Affairs and Communications, not on EUR-Lex. Commission Regulation (EU) No 611/2013, which sets the notification timing, was not read.]`  
  <sub>from 2003-10-31 · [primary](https://www.soumu.go.jp/main_content/000196314.pdf), 2026-11-14</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A2** `default_posture:` **opt-in** - Consent before the tag fires replaces every other basis for terminal access. GPC is valid for withdrawal (EDPB Opinion 8/2024, not read), not for initial consent. (Art. 5(3)) `[VERIFY - Read in a third-party reproduction of the EUR-Lex consolidated text (02002L0058-20091219), stated to be extracted mechanically and verified verbatim; EUR-Lex pages do not render for fetch.]`  
  <sub>from 2003-10-31 · `ARCH-SATISFIES` when consent state gates script loading technically · [primary](https://edlaw.eduverse.com/docs/jurisdiction/int/eu/eprivacy/SECURITY-AND-CONFIDENTIALITY.md), 2026-11-14</sub>
- **A3** `test_type:` **necessity** - The 'strictly necessary for a service explicitly requested' exemption is a necessity test applied per storage or access operation. (Art. 5(3)) `[VERIFY - Read in a third-party reproduction of the EUR-Lex consolidated text (02002L0058-20091219), stated to be extracted mechanically and verified verbatim; EUR-Lex pages do not render for fetch.]`  
  <sub>from 2003-10-31 · [primary](https://edlaw.eduverse.com/docs/jurisdiction/int/eu/eprivacy/SECURITY-AND-CONFIDENTIALITY.md), 2026-11-14</sub>
- **A4** `purpose_binding:` **Closed statutory purpose list for traffic data** (Art. 6(2)-(5)) `[VERIFY - Read in a third-party reproduction of the EUR-Lex consolidated text (02002L0058-20091219), stated to be extracted mechanically and verified verbatim; EUR-Lex pages do not render for fetch.]`  
  <sub>from 2003-10-31 · [primary](https://edlaw.eduverse.com/docs/jurisdiction/int/eu/eprivacy/TRAFFIC-AND-LOCATION-DATA.md), 2026-11-14</sub>
- **A7** `deletion_duty:` **self-executing** - Traffic data must be erased or made anonymous when no longer needed for transmission, subject to the billing, marketing-with-consent and Art. 15(1) exceptions. (Art. 6(1)) `[VERIFY - Read in a third-party reproduction of the EUR-Lex consolidated text (02002L0058-20091219), stated to be extracted mechanically and verified verbatim; EUR-Lex pages do not render for fetch.]`  
  <sub>from 2003-10-31 · P4 · [primary](https://edlaw.eduverse.com/docs/jurisdiction/int/eu/eprivacy/TRAFFIC-AND-LOCATION-DATA.md), 2026-11-14</sub>

## S4 - Interactions

- **layers** `eu-gdpr-uk` - Sits over GDPR and imports its consent definition (Art. 4(11)). Refused patterns per Planet49 C-673/17: pre-ticked boxes, cookie walls, 'by continuing'.

## S5 - Defined lists

- `identifiers:` **session-authentication, load-balancing, shopping-cart, consent-storage** - Storing or reading information on a user's device needs consent after clear and comprehensive information, except storage or access solely to carry a communication, or strictly necessary to provide a service the user explicitly requested. Session, load-balancing, cart and consent-storage cookies are the usual examples of the second exemption; the list is illustrative, not in the Directive. (Directive 2002/58/EC Art. 5(3))  
  <sub>from 2003-10-31 · [primary](https://www.legislation.gov.uk/eudr/2002/58/article/5/data.htm), 2026-11-14</sub>
