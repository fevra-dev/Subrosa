# Record: South Africa - POPIA

> **GENERATED** from `taxonomy/data/za-popia.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `za-popia` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `za-popia` | Protection of Personal Information Act, Act 4 of 2013; enforcement operative July 1 2021 | in force 2021-07-01 | 2026-11-12 ([source](https://nhimg.org/global-privacy-regulatory-map)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| POPIA amendments and Information Regulator rules | None reported in two October 2026 surveys (weak check) | 2026-11-12 ([source](https://nhimg.org/global-privacy-regulatory-map)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **no** - Applies to a responsible party domiciled in South Africa, or one not domiciled there that uses means in South Africa to process. No targeting test. (POPIA s. 3) `[VERIFY - A foreign party that processes through means located in South Africa is still caught.]`  
  <sub>from 2021-07-01 · [secondary](https://www.lexmundi.com/guides/data-privacy-guide/jurisdictions/africa/south-africa/), 2026-11-12</sub>
- `scope:` **Responsible parties processing personal information**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Responsible parties processing PI. Extraterritorial reach: *not located*. Thresholds/exemptions: *not located*.  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - A data subject (or the Regulator at their request) may sue a responsible party for damages, whether or not there was intent or negligence. (POPIA s. 99)  
  <sub>from 2021-07-01 · [secondary](https://www.recordinglaw.com/world-laws/world-data-privacy-laws/south-africa-data-privacy-laws/), 2026-11-12</sub>
- `admin_penalties:` **yes** - Infringement notice with an administrative fine of up to R10 million. (POPIA s. 109(2)(c))  
  <sub>from 2021-07-01 · [secondary](https://www.acts.co.za/protection-of-personal-information-/109__administrative_fines), 2026-11-12</sub>
- `authority:` **Information Regulator**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `penalty_ceiling:` **ZAR 10M administrative fine; imprisonment up to 10 years for listed offences**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **Information Regulator (IR)** (naming corrected — one suite table had "IOPA"). Penalties: up to ZAR 10M or imprisonment up to 10 years. Private right of action: *not located*.  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `default_posture:` **opt-in**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_consent:` **opt-in-explicit**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `basis_model:` justification-grounds — **s. 11**: consent, contract, legal obligation, protection of legitimate interest, public-law duty, legitimate interests of responsible/third party (web-confirmed placement; enumeration `[UNVERIFIED — confirm the full s. 11(1) list against the Act text]`). Sensitive escalation: § 26 prohibition except § 27 grounds. Direct marketing by electronic communication: prior consent (§ 69). Tag: `PROCEDURAL`.  
  <sub>from 2021-07-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **necessity**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `test_type:` necessity (non-excessiveness). **s. 10 — minimality:** PI must be adequate, relevant, and **not excessive** (mirrors GDPR Art. 5(1)(c)); within the processing-limitation condition ss. 9–12. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2021-07-01 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Collect for a specific, explicitly defined, lawful purpose; further processing must be compatible** (ss. 13, 15)  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **s. 13** purpose specification (specific, explicitly defined, lawful purpose) + **s. 15** further-processing compatibility. P2. Tag: `PROCEDURAL` + `ARCH-SATISFIES` via separation.  
  <sub>from 2021-07-01 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `categories:` **religious-beliefs, creed, racial-ethnic-origin, trade-union-membership, political-opinions, health, biometric, criminal-data**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_model:` prohibitive-list. § 26 special information: religious/philosophical beliefs; race/ethnic origin; trade union membership; political persuasion; health/sex life; biometric information; criminal behaviour. Processing prohibited except on § 27 grounds. Tag: `ARCH-DISSOLVES` where provable-not-disclosable; else `PROCEDURAL`.  
  <sub>from 2021-07-01 · `ARCH-DISSOLVES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `response_days:` **30** - Access requests run on the PAIA procedure: decision within 30 days, extendable once by 30. (PAIA (applied to POPIA s. 23 requests)) `[VERIFY - The source states the PAIA clock; that POPIA s. 25 routes s. 23 access requests through PAIA is my reading and was not confirmed in a source this pass.]`  
  <sub>from 2021-07-01 · [secondary](https://www.clearcomply.co.za/blog/paia-popia-compliance-south-africa-2025), 2026-11-12</sub>
- Data-subject participation **ss. 23–25**: access (s. 23), correction/deletion request (s. 24), manner of request (s. 25). Objection: s. 11(3) `[UNVERIFIED — confirm]`. Portability: none in the Act. Response clock: *not located*. Tag: `PROCEDURAL`.  
  <sub>from 2021-07-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **s. 14:** retention only as long as necessary for the purpose; destruction/deletion/de-identification thereafter (within the purpose-specification condition). P4. Tag: `ARCH-SATISFIES` (TTL).  
  <sub>from 2021-07-01 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **promptness-standard**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `clock_model:` promptness-standard. **s. 22:** notify the Information Regulator and affected data subjects **as soon as reasonably possible** after reasonable grounds to believe PI was accessed/acquired unlawfully (anchor web-confirmed; previously [UNVERIFIED]). Tag: duty `PROCEDURAL`; trigger shrinks with minimized holdings.  
  <sub>from 2021-07-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A9 - Children

- `age_source:` **statutory**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `child_age:` **18**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **Under 18**; parental/guardian consent — § 35 (per children's-consent age table). Tag: `PROCEDURAL`.  
  <sub>from 2021-07-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **s. 72(1)** (web-verified 2026-07-17) — grounds: recipient bound by law / BCRs / binding agreement providing substantially-similar protection (incl. onward-transfer rules) · consent · contract performance with or in the interest of the data subject · transfer for the data subject's benefit where consent is impracticable but likely. `transfer_model:` adequacy+mechanisms.  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A11 - Security safeguards

- `standard:` **principles**  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **ss. 19–22:** appropriate, reasonable technical and organisational measures against loss, damage, unauthorised destruction, and unlawful access/processing (s. 19); operator duties (ss. 20–21); breach notification (s. 22). **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2021-07-01 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **none** `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2021-07-01</sub>
- `dpia_model:` none documented — *not located* (a PIA appears in the Regulator's s. 55 prior-authorisation/compliance-framework context `[UNVERIFIED]`).  
  <sub>from 2021-07-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
