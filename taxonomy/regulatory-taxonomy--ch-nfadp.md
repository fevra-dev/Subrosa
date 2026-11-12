# Record: Switzerland - nFADP

> **GENERATED** from `taxonomy/data/ch-nfadp.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `ch-nfadp` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `ch-nfadp` | Federal Act on Data Protection (DSG/nFADP), SR 235.1; in force Sept 1 2023 (replaces 1992 FADP) | in force 2023-09-01 | 2026-11-12 ([source](https://nhimg.org/global-privacy-regulatory-map)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Amendments to the revised FADP or its Ordinance | None reported in two October 2026 surveys; the regulator's site was not read (weak check) | 2026-11-12 ([source](https://nhimg.org/global-privacy-regulatory-map)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `scope:` **Private persons and federal bodies; processing in Switzerland or with effects in Switzerland**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Private persons and federal bodies; processing in Switzerland and processing with effects in Switzerland (extraterritorial, GDPR-like). **EU adequacy holds** — free EU↔CH flows (sourced).  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - Data subjects can bring civil claims for protection of personality before the civil courts. (FADP Art. 32)  
  <sub>from 2023-09-01 · [secondary](https://www.mondaq.com/privacy-protection/1645580/what-privacy-rights-to-individuals-have-under-the-federal-act-on-data-protection-fadp), 2026-11-12</sub>
- `authority:` **Federal Data Protection and Information Commissioner (FDPIC)**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `penalty_ceiling:` **Criminal fines up to CHF 250,000 against the responsible individual, not the entity**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- FDPIC. Penalties: criminal fines up to **CHF 250,000 against responsible individuals** — not entities (unusual; personal-liability regime). Tag note: shifts exposure analysis from corporate to officer level.  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **principles-based**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `default_posture:` **mixed**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_consent:` **opt-in-explicit** - Where consent is the justification, it must be express for sensitive data and for high-risk profiling by private persons. (FADP Art. 6(7)) `[VERIFY - Consent is not required as such; the explicitness rule bites only when consent is relied on.]`  
  <sub>from 2023-09-01 · [secondary](https://oercs.berkeley.edu/privacy/international-privacy-laws/switzerland-privacy-law), 2026-11-12</sub>
- `basis_model:` principles-based — processing permitted if proportionate to purpose; no GDPR-style enumerated bases (sourced diff table). High-risk profiling requires explicit consent or other justification. Sensitive PI requires justification. Tag: `PROCEDURAL`.  
  <sub>from 2023-09-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **proportionality+necessity**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `test_type:` proportionality. **Art. 6** — processing must be proportionate to the purpose; "effectively a data minimization requirement phrased as proportionality" (sourced). **Art. 7** privacy by design and by default (GDPR Art. 25 analog). P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2023-09-01 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Purpose-bound processing within the Art. 6 principles** (Art. 6)  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Within the Art. 6 proportionality principle (purpose-bound processing). P2. Tag: `PROCEDURAL` + `ARCH-SATISFIES`.  
  <sub>from 2023-09-01 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `categories:` **religious-beliefs, creed, political-opinions, trade-union-membership, health, racial-ethnic-origin, criminal-data, genetic, biometric**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_model:` prohibitive-list — **broader than GDPR Art. 9** (sourced): religious/ideological/political/trade-union views; health; intimate sphere; racial origin; **social-welfare measures**; **administrative and criminal proceedings/sanctions**; genetic data; biometric data uniquely identifying; **location data if revealing sensitive context**. Tag: `ARCH-DISSOLVES` where provable-not-disclosable; else `PROCEDURAL`.  
  <sub>from 2023-09-01 · `ARCH-DISSOLVES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, portability, objection** - Access (Art. 25), portability (Art. 28), correction and deletion (Art. 32), objection (Art. 30). (FADP Arts. 25, 28, 30, 32)  
  <sub>from 2023-09-01 · [secondary](https://onlinekommentar.ch/en/kommentare/dsg25), 2026-11-12</sub>
- `response_days:` **30** - Access information within 30 days, free of charge. The FDPIC found against a bank in January 2025 for late answers. (FADP Art. 25)  
  <sub>from 2023-09-01 · [secondary](https://www.mondaq.com/privacy-protection/1645580/what-privacy-rights-to-individuals-have-under-the-federal-act-on-data-protection-fadp), 2026-11-12</sub>
- **Art. 25 right of access** (web-verified 2026-07-17); further rights range `[UNVERIFIED — rectification/data-release anchors (Arts. 28/32); confirm]`. Response clock: *not located*. Tag: `PROCEDURAL`.  
  <sub>from 2023-09-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Personal data must be destroyed or anonymised as soon as it is no longer required for the purpose of processing. The FDPIC also reads a deletion request right out of this paragraph. (FADP Art. 6(4))  
  <sub>from 2023-09-01 · [secondary](https://prighter.com/resources/laws/swiss-fadp/fadp/articles/article-6), 2026-11-12</sub>
- Implicit in Art. 6 proportionality + Art. 7 by-default; dedicated anchor *not located* `[UNVERIFIED]`. P4. Tag: `ARCH-SATISFIES`.  
  <sub>from 2023-09-01 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **promptness-standard**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `clock_model:` promptness-standard — "as soon as possible" to FDPIC, **no fixed timeline** (sourced diff table). Tag: duty `PROCEDURAL`.  
  <sub>from 2023-09-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A9 - Children

- `age_source:` **none**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- *Not located* — no Switzerland row in children's table; no age threshold in source.  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Adequacy-based (mirrors GDPR model; CH itself holds EU adequacy). **Art. 16** — transfer only to states the Federal Council recognizes as adequate (list: Annex 1 DPO) · **Art. 17** — exceptions (consent, contract, overriding public interest, legal claims) — web-verified 2026-07-17. Tag: `PROCEDURAL`.  
  <sub>from 2023-09-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A11 - Security safeguards

- `standard:` **principles**  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Art. 7 technical/organisational measures + privacy-friendly defaults (sourced). **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2023-09-01 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** (FADP Art. 22(1))  
  <sub>from 2023-09-01 · [primary](https://www.edoeb.admin.ch/en/data-protection-impact-assessment), 2026-11-13</sub>
- `dpia_model:` mandatory-triggered — **Art. 22** DPIA where processing likely presents high risk to personality/fundamental rights (+ Ordinance Art. 14); **Art. 23** — consult FDPIC before proceeding where the DPIA shows unmitigable high residual risk; **Art. 23(4)** — appointing a DPO exempts from the FDPIC notification duty. *(Primary-source corrected 2026-07-05: the suite's "Art. 12 registration" claim conflated two provisions — Art. 12 is the **register of processing activities** (>250 employees or risky processing; parked for the v1.1 governance field), and the notification-unless-DPO mechanic is Art. 23(4).)* Tag: `PROCEDURAL`.  
  <sub>from 2023-09-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
