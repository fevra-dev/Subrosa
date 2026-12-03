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

- `extraterritorial:` **yes** - Applies to circumstances that have effects in Switzerland, even if they were initiated abroad. (FADP Art. 3)  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- `scope:` **Private persons and federal bodies; processing in Switzerland or with effects in Switzerland** - Processing of natural persons' personal data by private persons and federal bodies; purely personal use is excluded. Read in the federal English translation of SR 235.1 (status 1 April 2025) on a university-hosted copy; English is not an official language of Switzerland. (FADP Art. 2)  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- Private persons and federal bodies; processing in Switzerland and processing with effects in Switzerland (extraterritorial, GDPR-like). **EU adequacy holds** — free EU↔CH flows (sourced).  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - A data subject may bring civil claims for breach of personality rights: correction, prohibition of processing or disclosure, deletion or destruction, a note that the data is disputed, and publication. Civil Code Arts. 28 ff. apply. (FADP Arts. 30-32)  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- `authority:` **Federal Data Protection and Information Commissioner (FDPIC)** - The Federal Data Protection and Information Commissioner supervises the application of federal data protection law. (FADP Art. 4)  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- `penalty_ceiling:` **Criminal fines up to CHF 250,000 against the responsible individual, not the entity** - Criminal fines of up to CHF 250,000 for listed offences, mostly on complaint, against the responsible individual. Where the fine would not exceed CHF 50,000 the authority may pursue the business instead. (FADP Arts. 60-64)  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- FDPIC. Penalties: criminal fines up to **CHF 250,000 against responsible individuals** — not entities (unusual; personal-liability regime). Tag note: shifts exposure analysis from corporate to officer level.  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **principles-based** - No list of legal bases for private persons: processing must follow the Art. 6 principles and must not unlawfully breach personality rights; a breach can be justified by consent, an overriding private or public interest, or law. (FADP Arts. 6, 30-31)  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- `default_posture:` **mixed** - Consent is one justification among several, not a general precondition; where it is relied on it must be voluntary, informed and specific. (FADP Arts. 6(6), 31)  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- `sensitive_consent:` **opt-in-explicit** - Where consent is relied on, it must be explicit for sensitive personal data, high-risk profiling by a private person and profiling by a federal body. (FADP Art. 6(7))  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- `basis_model:` principles-based — processing permitted if proportionate to purpose; no GDPR-style enumerated bases (sourced diff table). High-risk profiling requires explicit consent or other justification. Sensitive PI requires justification. Tag: `PROCEDURAL`.  
  <sub>from 2023-09-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **proportionality+necessity** - Processing must be carried out in good faith and be proportionate. Swiss law treats necessity as part of proportionality; the Act's own wording is 'proportionate', with a separate duty to destroy or anonymise data no longer needed. (FADP Art. 6(2), (4))  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- `test_type:` proportionality. **Art. 6** — processing must be proportionate to the purpose; "effectively a data minimization requirement phrased as proportionality" (sourced). **Art. 7** privacy by design and by default (GDPR Art. 25 analog). P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2023-09-01 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Purpose-bound processing within the Art. 6 principles** - Data may be collected only for a specific purpose the data subject can recognise, and further processing must be compatible with it. (FADP Art. 6(3))  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- Within the Art. 6 proportionality principle (purpose-bound processing). P2. Tag: `PROCEDURAL` + `ARCH-SATISFIES`.  
  <sub>from 2023-09-01 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** (FADP Arts. 5(c), 6(7), 30(2)(c))  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- `categories:` **religious-beliefs, creed, political-opinions, trade-union-membership, health, racial-ethnic-origin, criminal-data, genetic, biometric** - Religious, philosophical, political or trade union views or activities; health, the private sphere, race or ethnicity; genetic data; biometric data that uniquely identifies a person; administrative and criminal proceedings or sanctions; social assistance measures. The private sphere and social assistance have no vocabulary slug. (FADP Art. 5(c))  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- `sensitive_model:` prohibitive-list — **broader than GDPR Art. 9** (sourced): religious/ideological/political/trade-union views; health; intimate sphere; racial origin; **social-welfare measures**; **administrative and criminal proceedings/sanctions**; genetic data; biometric data uniquely identifying; **location data if revealing sensitive context**. Tag: `ARCH-DISSOLVES` where provable-not-disclosable; else `PROCEDURAL`.  
  <sub>from 2023-09-01 · `ARCH-DISSOLVES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, portability, objection, adm** - Information on whether and how one's data is processed (Art. 25); delivery or transfer of data in a conventional electronic format (Art. 28); correction, deletion and a prohibition on processing through the personality-rights claims, including an express objection (Arts. 30, 32); for decisions based solely on automated processing with legal or considerable adverse effect, notice, a chance to state one's view and human review (Art. 21). (FADP Arts. 21, 25, 28, 30, 32)  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- `response_days:` **30** - Information must in general be provided within 30 days, free of charge. (FADP Art. 25(6)-(7))  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- **Art. 25 right of access** (web-verified 2026-07-17); further rights range `[UNVERIFIED — rectification/data-release anchors (Arts. 28/32); confirm]`. Response clock: *not located*. Tag: `PROCEDURAL`.  
  <sub>from 2023-09-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Personal data must be destroyed or anonymised as soon as it is no longer needed for the purpose of processing. (FADP Art. 6(4))  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- Implicit in Art. 6 proportionality + Art. 7 by-default; dedicated anchor *not located* `[UNVERIFIED]`. P4. Tag: `ARCH-SATISFIES`.  
  <sub>from 2023-09-01 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **promptness-standard** - The controller must notify the Commissioner 'as quickly as possible' of a breach likely to lead to a high risk; processors notify the controller likewise. No hour count. (FADP Art. 24)  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- `clock_model:` promptness-standard — "as soon as possible" to FDPIC, **no fixed timeline** (sourced diff table). Tag: duty `PROCEDURAL`.  
  <sub>from 2023-09-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A9 - Children

- `age_source:` **none** - The Act contains no child-age rule; capacity follows general civil law. (FADP (whole Act))  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- *Not located* — no Switzerland row in children's table; no age threshold in source.  
  <sub>from 2023-09-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Disclosure abroad is allowed where the Federal Council has found adequate protection, or with safeguards such as a treaty, contractual clauses, standard clauses or binding corporate rules; exceptions include explicit consent and contract necessity. (FADP Arts. 16-17)  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- Adequacy-based (mirrors GDPR model; CH itself holds EU adequacy). **Art. 16** — transfer only to states the Federal Council recognizes as adequate (list: Annex 1 DPO) · **Art. 17** — exceptions (consent, contract, overriding public interest, legal claims) — web-verified 2026-07-17. Tag: `PROCEDURAL`.  
  <sub>from 2023-09-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A11 - Security safeguards

- `standard:` **principles** - Controllers and processors must ensure security through technical and organisational measures appropriate to the risk; the Federal Council sets minimum requirements. (FADP Art. 8)  
  <sub>from 2023-09-01 · [primary](https://bfadmin.cdbf.ch/Serveur/documents/7465), 2026-11-14</sub>
- Art. 7 technical/organisational measures + privacy-friendly defaults (sourced). **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2023-09-01 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** (FADP Art. 22(1))  
  <sub>from 2023-09-01 · [primary](https://www.edoeb.admin.ch/en/data-protection-impact-assessment), 2026-11-13</sub>
- `dpia_model:` mandatory-triggered — **Art. 22** DPIA where processing likely presents high risk to personality/fundamental rights (+ Ordinance Art. 14); **Art. 23** — consult FDPIC before proceeding where the DPIA shows unmitigable high residual risk; **Art. 23(4)** — appointing a DPO exempts from the FDPIC notification duty. *(Primary-source corrected 2026-07-05: the suite's "Art. 12 registration" claim conflated two provisions — Art. 12 is the **register of processing activities** (>250 employees or risky processing; parked for the v1.1 governance field), and the notification-unless-DPO mechanic is Art. 23(4).)* Tag: `PROCEDURAL`.  
  <sub>from 2023-09-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
