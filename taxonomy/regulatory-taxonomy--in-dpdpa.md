# Record: India - DPDPA

> **GENERATED** from `taxonomy/data/in-dpdpa.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `in-dpdpa` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `in-dpdpa` | Digital Personal Data Protection Act, 2023 (Act No. 22 of 2023); assent Aug 11 2023 · DPDP Rules, 2025 (MeitY, notified Nov 14 2025) | in force 2025-11-13 | 2026-11-12 ([source](https://www.complyjet.com/blog/data-privacy-laws-by-country)) |
| `phase3` | DPDP Act substantive provisions (ss. 3-17, penalties, cross-border) and DPDP Rules 2025 rr. 3, 5-16, 22-23 | enacted 2025-11-13 · in force 2027-05-13 | 2026-11-13 ([source](https://amlegals.com/dpdp-rules-notified-immediate-actions/)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| DPDP Rules phase-in | Phase 1 (Board, definitions) 2025-11-13; Phase 2 (Consent Manager registration) 2026-11-13; Phase 3 (all substantive duties on Data Fiduciaries, rights, breach, children, penalties) 2027-05-13. Sources differ by one day on the notification date (13 or 14 November 2025). Until Phase 3 the IT Act s. 43A regime still applies. | 2026-11-12 ([source](https://amlegals.com/dpdp-rules-notified-immediate-actions/)) |

**Distinctive:** the only modeled regime with a **statutory ban on behavioral tracking and targeted advertising directed at children** (§ 9) — this moves the A9 floor from convergent guidance to statute.

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes**  
  <sub>from 2025-11-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `scope:` **Data Fiduciaries processing digital personal data**  
  <sub>from 2025-11-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Data Fiduciaries processing digital personal data. **§ 10 — Significant Data Fiduciaries:** Central Government may designate by volume, sensitivity, national-security implication — attracting additional obligations (periodic DPIA, audits, DPO). Extraterritorial reach: **s. 3(b)** (web-verified 2026-07-17) — processing outside India in connection with offering goods or services to Data Principals within India.  
  <sub>from 2025-11-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **no** - No statutory right to compensation and no direct private action against a Data Fiduciary; penalties go to the Consolidated Fund of India. IT Act s. 43A, which gave compensation, is repealed when the Act comes fully into force on 2027-05-13. (DPDP Act ss. 34, 44(2))  
  <sub>from 2025-11-13 · [secondary](https://elplaw.in/wp-content/uploads/2026/06/The-DPDPAs-Enforcement-Gap-Limited-Remedies-for-Data-Principles-and-Independence-of-the-DPB.pdf), 2026-11-12</sub>
- `authority:` **Data Protection Board of India**  
  <sub>from 2025-11-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `penalty_ceiling:` **INR 250 crore (security safeguards); INR 200 crore (breach notification, children's data); INR 50 crore otherwise** - Enforceable from 2027-05-13. (DPDP Act s. 33 and Schedule)  
  <sub>from 2025-11-13 · [secondary](https://amlegals.com/digital-personal-data-protection-rules-2025/), 2026-11-12</sub>
- Data Protection Board of India (**DPBI**). Penalties: up to **INR 250 Cr (~USD 30M) per breach per instance**, scaled by category. Private right of action: *not located*.  
  <sub>from 2025-11-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases**  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `default_posture:` **opt-in**  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_consent:` **none** `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2027-05-13</sub>
- `basis_model:` enumerated-bases (two-track): **§ 4** — consent, or enumerated "legitimate uses." Sensitive-category escalation: **none — the Act defines no special-category tier** `[UNVERIFIED — the Act's single-tier design (all "digital personal data") is its known structure but the absence is not stated in suite sources; confirm]`. Children (§ 9) are the escalation class instead. Tag: `PROCEDURAL`.  
  <sub>from 2027-05-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **necessity**  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `test_type:` necessity. **§ 8(3):** a Data Fiduciary shall ensure personal data collected is limited to what is necessary for the specified purpose. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2027-05-13 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Personal data processed only for the purposes for which it was collected** (s. 6)  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **§ 6:** personal data processed only for the purposes for which it was collected ("§ 6(1) purpose limitation" per the source quick-select). P2. Tag: `PROCEDURAL` + `ARCH-SATISFIES`.  
  <sub>from 2027-05-13 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **contextual** `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2027-05-13</sub>
- `sensitive_model:` **none** — single-tier by design (see A2) `[UNVERIFIED — DPDP Rules 2025 (notified Nov 14 2025) reported without sensitivity tiering; confirm against Rules text]`. The protective escalations run through § 9 (children) and § 10 (SDF designation) instead of data categories.  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure**  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `response_days:` **90** - Grievances must be resolved within a reasonable time not exceeding 90 days. (DPDP Rules 2025 r. 14(3)) `[VERIFY - This is the grievance ceiling; no separate shorter clock for access or correction was located.]`  
  <sub>from 2027-05-13 · [secondary](https://www.mondaq.com/india/privacy-protection/1707558/digital-personal-data-protection-rules-2025-highlights), 2026-11-12</sub>
- **§§ 11–14** (web-verified 2026-07-17): access to a summary of data + processing activities (s. 11) · correction, completion, updating, erasure (s. 12) · grievance redressal (s. 13) · nomination (s. 14). Response clocks live in the DPDP Rules 2025 (Phase 3, May 13 2027). Tag: `PROCEDURAL`.  
  <sub>from 2027-05-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing**  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **§ 8(7):** personal data shall not be retained beyond the period necessary for the specified purpose; **delete upon purpose fulfillment or consent withdrawal** (subject to legal retention obligations). P4. Tag: `ARCH-SATISFIES` (TTL keyed to purpose + consent-state is direct performance).  
  <sub>from 2027-05-13 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - Intimate the Board without delay, then file a detailed report within 72 hours of becoming aware (extendable by the Board on request); notify each affected Data Principal without delay. (DPDP Act s. 8(6); DPDP Rules 2025 r. 7)  
  <sub>from 2027-05-13 · [secondary](https://www.mondaq.com/india/privacy-protection/1707558/digital-personal-data-protection-rules-2025-highlights), 2026-11-12</sub>
- `authority_deadline_hours:` **72** - Detailed report to the Board within 72 hours of becoming aware. (DPDP Rules 2025 r. 7)  
  <sub>from 2027-05-13 · [secondary](https://www.mondaq.com/india/privacy-protection/1707558/digital-personal-data-protection-rules-2025-highlights), 2026-11-12</sub>
- **s. 8(6)** (web-verified 2026-07-17): **dual intimation — the Board and each affected Data Principal.** Clocks live in the DPDP Rules 2025 (notified Nov 14 2025; operative at Phase 3, May 13 2027) `[rule-level anchor UNVERIFIED — confirm]`. `clock_model:` pending Rules. Tag: duty `PROCEDURAL`.  
  <sub>from 2027-05-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A9 - Children

- `age_source:` **statutory**  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `child_age:` **18**  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **Under 18** (§ 9): verifiable parental/guardian consent; **statutory prohibition on behavioral tracking and targeted advertising directed at children**; same protections for persons with disabilities via guardians. Highest statutory threshold among modeled regimes (ties LGPD/POPIA) and the only statutory ad-tracking ban. Tag: consent mechanics `PROCEDURAL`; the tracking ban is `ARCH-SATISFIES` (no-tracking is an architecture property, not a policy).  
  <sub>from 2027-05-13 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **none**  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **s. 16(1)** (web-verified 2026-07-17): **negative-list (blacklist) model** — transfer permitted to any country except those restricted by Central Government notification. `transfer_model:` open-unless-blacklisted.  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A11 - Security safeguards

- `standard:` **principles**  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Reasonable security safeguards duty — **s. 8(5)** (web-verified 2026-07-17): reasonable safeguards to prevent personal data breach. **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2027-05-13 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered**  
  <sub>from 2027-05-13 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `dpia_model:` mandatory-for-designated-entities — **§ 10:** Significant Data Fiduciaries must conduct **periodic DPIAs**, periodic audits, and appoint a DPO (sourced). Non-SDF fiduciaries: no DPIA duty in source. Tag: `PROCEDURAL`.  
  <sub>from 2027-05-13 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
