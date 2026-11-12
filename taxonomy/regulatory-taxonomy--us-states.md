# Record: United States - state comprehensive privacy laws (Virginia model)

> **GENERATED** from `taxonomy/data/us-states.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `us-states` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |
| **Variants** | `md` Maryland Online Data Privacy Act (2025-10-01) · `ut` Utah Consumer Privacy Act (2023-12-31) · `ia` Iowa Consumer Data Protection Act (2025-01-01) · `ct` Connecticut Data Privacy Act (2023-07-01; amended 2026-07-01) · `co` Colorado Privacy Act (2023-07-01) · `fl` Florida Digital Bill of Rights (2024-07-01) · `mn` Minnesota Consumer Data Privacy Act (2025-07-31) · `nj` New Jersey Data Privacy Act (2025-01-15) · `tx` Texas Data Privacy and Security Act (2024-07-01) · `or` Oregon Consumer Privacy Act (2024-07-01) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `va-model` | Virginia Consumer Data Protection Act and the state laws modelled on it (19 in effect besides California) | in force 2023-01-01 | 2026-11-12 ([source](https://www.enzuzo.com/blog/us-state-privacy-laws)) |
| `ok-la-2026` | Oklahoma and Louisiana comprehensive privacy laws (enacted 2026) | enacted 2026-06-30 · in force 2027-01-01 | 2026-11-12 ([source](https://captaincompliance.com/solutions/new-privacy-laws)) |
| `al-2026` | Alabama comprehensive privacy law (enacted 2026) | enacted 2026-06-30 · in force 2027-05-01 | 2026-11-12 ([source](https://captaincompliance.com/solutions/new-privacy-laws)) |
| `vt-2026` | Vermont comprehensive privacy law (enacted 2026) | enacted 2026-06-30 · in force 2028-01-01 | 2026-11-12 ([source](https://captaincompliance.com/solutions/new-privacy-laws)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Content of the four laws enacted in 2026 (OK, LA, AL, VT), and of Kentucky and Rhode Island | NOT DONE: effective dates only. The enacted-date fields on the 2026 instruments are a placeholder (all four were enacted by mid-2026); exact signing dates were not read | 2026-11-12 ([source](https://captaincompliance.com/solutions/new-privacy-laws)) |

One record for the state omnibus laws other than California (which has its own record, `us-ca-ccpa`). The **base cells are the Virginia model** that most states copied; each **variant** carries only where that state departs from it. A state with no variant below follows the base closely on the typed fields.

**Roster (in effect, with effective date and whether a universal opt-out signal must be honoured):** Virginia 2023-01-01 (no) · Colorado 2023-07-01 (yes) · Connecticut 2023-07-01 (yes; major amendments 2026-07-01) · Utah 2023-12-31 (no) · Texas 2024-07-01 (yes) · Oregon 2024-07-01 (yes) · Florida 2024-07-01 (no) · Montana 2024-10-01 (yes) · Delaware 2025-01-01 (yes) · Iowa 2025-01-01 (no) · Nebraska 2025-01-01 (yes) · New Hampshire 2025-01-01 (yes) · New Jersey 2025-01-15 (yes) · Tennessee 2025-07-01 (no) · Minnesota 2025-07-31 (yes) · Maryland 2025-10-01 (yes) · Indiana, Kentucky, Rhode Island 2026-01-01. **Enacted in 2026, not yet in effect:** Oklahoma and Louisiana 2027-01-01, Alabama 2027-05-01, Vermont 2028-01-01.

**Limits of this record (2026-11-12):** built from one secondary comparison table plus general knowledge of the Virginia model, not from the statutes. Kentucky, Rhode Island and the four 2026 laws are listed but not characterized. Thresholds, exemptions and cure periods are in notes, not typed cells. Treat every base cell marked unverified as a prompt to read the statute.

## A0 - Scope & applicability

- `scope:` **Controllers doing business in the state or targeting its residents, above a volume threshold (Virginia: 100,000 consumers, or 25,000 with over 50% of revenue from data sales)** - Thresholds vary widely: Texas and Nebraska have none (small-business carve-out instead); Connecticut, Delaware, Maryland and New Hampshire use 35,000; Montana 25,000; Tennessee needs USD 25M revenue and 175,000 consumers; Florida's full obligations reach only USD 1B+ platforms. Most exclude employee and B2B data; Colorado also covers non-profits.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- `extraterritorial:` **yes** - Reach follows residents of the state, not the controller's location. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01</sub>

## A1 - Enforcement

- `authority:` **State attorney general (exclusively, in most states)** - Colorado adds district attorneys. Cure periods are disappearing: permanent 30 days in Virginia, Utah, Texas, Nebraska, Indiana; 60 in Tennessee; 90 in Iowa; sunset in Colorado, Connecticut, Oregon, Montana, Delaware, New Hampshire, New Jersey, Minnesota.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- `penalty_ceiling:` **Civil penalties per violation set by each state (Virginia: up to USD 7,500)** - New Hampshire up to USD 10,000; New Jersey USD 10,000 then 20,000; Tennessee trebles for willful violations. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01</sub>
- `private_right_of_action:` **no** - None in the Virginia-model states; Maryland says so expressly.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **notice-and-optout**  
  <sub>from 2023-01-01 · `PROCEDURAL` · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- `default_posture:` **opt-out** - Opt-out of targeted advertising, sale, and profiling with significant effects. A universal opt-out signal (GPC) is binding in most states that have enacted since 2023 - see the roster.  
  <sub>from 2023-01-01 · `ARCH-SATISFIES` when the opt-out signal is honoured by a technical control · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- `sensitive_consent:` **opt-in-explicit** - The structural difference from California: sensitive data needs consent, not a limit-use right.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [ut] `sensitive_consent:` **opt-out** - Notice and opt-out only; also no assessments, no profiling opt-out, no appeal right.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [ia] `sensitive_consent:` **opt-out** - Notice and opt-out only; no assessments; no correction right.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [md] Selling sensitive data is banned even with consent. Geofencing near health facilities is banned.  
  <sub>from 2023-01-01 · `ARCH-MANDATES` · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [tx] Consent to sell sensitive data is required even of otherwise-exempt small businesses.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Collection limited to what is adequate, relevant and reasonably necessary for the disclosed purposes. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01 · P1 · `ARCH-DISSOLVES`</sub>
- [md] `test_type:` **minimum-necessary** - The strictest state test: collection limited to what is strictly necessary for the specific product or service requested.  
  <sub>from 2023-01-01 · P1 · `ARCH-DISSOLVES` · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>

## A4 - Purpose limitation

- `purpose_binding:` **No processing for purposes incompatible with those disclosed without consent** `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Consent-escalation form.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- `categories:` **racial-ethnic-origin, religious-beliefs, health, sexual-orientation, genetic, biometric, precise-geolocation** - Plus personal data of a known child and, in most states, citizenship or immigration status (no slug in the vocabulary). `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01</sub>
- [nj] `categories:` **racial-ethnic-origin, religious-beliefs, health, sexual-orientation, genetic, biometric, precise-geolocation, financial-account-credentials** - Financial information is sensitive data.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, portability, opt-out-of-sale, adm** - The ADM right is an opt-out of profiling with legal or similarly significant effects, plus an appeal of refused requests. Oregon and Delaware add a right to the list of specific third-party recipients. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01 · `PROCEDURAL`</sub>
- [ia] `rights:` **access, erasure, portability, opt-out-of-sale**  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [ut] `rights:` **access, erasure, portability, opt-out-of-sale** `[VERIFY - the source lists what Utah lacks (profiling opt-out, appeal); absence of a correction right is from general knowledge]`  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [mn] Adds a right to question the result of profiling and receive an explanation; requires a documented privacy program the attorney general can inspect.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [or] Consumers may obtain the specific third parties their data went to. From 2026: no selling of under-16s' data.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- `response_days:` **45** - Extendable once by 45 days. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01</sub>

## A7 - Retention & erasure

- `deletion_duty:` **on-request** - Deletion is a consumer right; retention is bounded only through the necessity test. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01</sub>

## A8 - Breach notification

- `clock_model:` **none** - No breach clock in the privacy statutes; each state's separate breach-notification law applies. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01</sub>

## A9 - Children

- `age_source:` **statutory** `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01</sub>
- `child_age:` **13** - Data of a known child under 13 is sensitive and handled per COPPA. Most newer laws add teen protections above that. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01</sub>
- [md] `child_age:` **18** - No targeted advertising to, or sale of data of, under-18s.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [ct] `child_age:` **18** - Bans targeted advertising and sales for known 13-17-year-olds; consent to sell sensitive data. Thresholds lowered and scope widened by the 2026-07-01 amendments.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [fl] `child_age:` **18** - Children are defined as under 18.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [co] Biometric and minors' rules apply to controllers of any size; a 60-day cure for the minors' rules runs through 2026-12-31.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>

## A10 - Cross-border transfer

- `transfer_model:` **none** - No transfer regime; processor contracts carry the obligations. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01</sub>

## A11 - Security safeguards

- `standard:` **principles** - Reasonable administrative, technical and physical security practices. Tennessee makes a NIST-aligned privacy program an affirmative defense. `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2023-01-01 · P7 · `ARCH-SATISFIES`</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** - Data protection assessments for targeted advertising, sale, sensitive data and significant profiling, producible to the attorney general.  
  <sub>from 2023-01-01 · `PROCEDURAL` · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [ut] `dpia_model:` **none**  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [ia] `dpia_model:` **none**  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
