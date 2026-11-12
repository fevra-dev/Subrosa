# Record: China - PIPL

> **GENERATED** from `taxonomy/data/cn-pipl.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `cn-pipl` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `cn-pipl` | Personal Information Protection Law of the PRC, promulgated Aug 20 2021, effective Nov 1 2021 | in force 2021-11-01 | 2026-11-12 ([source](https://cdslegal.com/?p=242473)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Adjacent law: amended Cybersecurity Law | In force 2026-01-01; interplay with PIPL obligations not assessed | 2026-11-12 ([source](https://cdslegal.com/?p=242473)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `scope:` **Processing within China, and processing abroad to provide products or services to, or to analyse the behaviour of, individuals in China** (Art. 3)  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Extraterritorial (Art. 3), three limbs: processing within China; processing abroad to (a) provide products/services to individuals in China, (b) analyze/assess behavior of individuals in China, or (c) as otherwise required by law.  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - An individual may sue where a processor refuses a rights request; infringement liability is fault-presumed; procuratorates and consumer bodies may bring public-interest suits. (Arts. 50, 69, 70)  
  <sub>from 2021-11-01 · [secondary](https://prighter.com/resources/laws/chinese-pipl/articles/article-50), 2026-11-12</sub>
- `authority:` **Cyberspace Administration of China (CAC), with sector regulators**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `penalty_ceiling:` **RMB 50M or 5% of prior-year revenue; responsible individuals up to RMB 1M**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- CAC (primary) + MPS, SAMR, sector regulators. Penalties: up to RMB 50M or 5% of prior-year revenue; responsible individuals up to RMB 1M; business-license suspension/revocation for serious violations. Private right of action: *not located*.  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `default_posture:` **opt-in**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_consent:` **opt-in-explicit**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `basis_model:` enumerated-bases — Art. 13: consent; contract performance; legal obligation; public-health emergency; public interest; reasonable scope of already-disclosed PI; other bases per law. **No legitimate-interests basis** in the sourced list — a structural divergence from GDPR/LGPD/Thai PDPA. Sensitive escalation: **separate consent** + specific purpose + sufficient necessity (Arts. 28–32). Minors under 14: guardian consent + dedicated processing rules (Art. 31). Transparency duties: Art. 17 (identity, purpose, categories, retention period, rights). Tag: `PROCEDURAL`.  
  <sub>from 2021-11-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **minimum-necessary**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `test_type:` minimum-necessary + explicit excessive-collection prohibition. **Art. 6** (Chinese text sourced in reference file): clear and reasonable purpose; directly related to purpose; method with least impact on personal rights; collection limited to minimum scope; **excessive collection (过度收集) prohibited** — enforcement has cited apps collecting location/contacts beyond stated function. Extends to derived fields: generating behavioral profiles beyond stated purpose violates Art. 6 even with minimized inputs (`skills/data-minimization/SKILL.md` Step 2b rule 5). P-mapping: **P1** (stricter than GDPR, per source). Tag: `ARCH-DISSOLVES`.  
  <sub>from 2021-11-01 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Processing must be directly related to the purpose and use the method with least impact** (Art. 6)  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Art. 6 "directly related to the processing purpose" + least-impact-method requirement. P2. Tag: `PROCEDURAL` + `ARCH-SATISFIES`.  
  <sub>from 2021-11-01 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `categories:` **biometric, religious-beliefs, health, financial-account-credentials, precise-geolocation**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_model:` prohibitive-list (heightened-requirements form): biometric characteristics; religious beliefs; medical/health; financial accounts; whereabouts/location tracking; PI of minors under 14 (Arts. 28–32). Trigger: specific purpose + sufficient necessity + **separate consent** (distinct consent act, not bundled). Tag: `ARCH-DISSOLVES` where attribute provable-without-disclosure; else `PROCEDURAL`.  
  <sub>from 2021-11-01 · `ARCH-DISSOLVES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, objection, portability, adm**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `response_days:` **none** - No fixed period: the processor must act 'in a timely manner' and keep a convenient mechanism for requests. A 15-working-day figure circulates as practice from a recommended national standard; it is not in the Law. (Arts. 45, 46, 50)  
  <sub>from 2021-11-01 · [secondary](https://prighter.com/resources/laws/chinese-pipl/chapters/chapter-iv), 2026-11-12</sub>
- Access Art. 45 · rectification Art. 46 · erasure Art. 47 · objection Art. 44 · portability Art. 45 · ADM Art. 24 (per suite rights matrix). Response clock: *not located*. Guardian exercise on behalf of minors under 14 (per childrens-consent file). Tag: `PROCEDURAL`.  
  <sub>from 2021-11-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Retention-period disclosure duty (Art. 17); erasure right (Art. 47). Storage limitation: **Art. 19 — retention limited to the shortest period necessary for the processing purpose** (web-verified 2026-07-17). P4. Tag: `ARCH-SATISFIES`.  
  <sub>from 2021-11-01 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **promptness-standard**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `clock_model:` promptness-standard (immediacy). "Immediately" to both regulator and individuals; threshold: any breach of personal information (per `skills/consent-language/references/breach-notification.md`). Statutory anchor **Art. 57** (web-verified 2026-07-17): immediate remedial measures + notice to authorities and individuals (categories, cause, potential harm, remedial measures, contact); **individual notice waivable where remedial measures effectively avoid harm — unless the regulator orders notice** (the PIPL cousin of GDPR Art. 34(3)(a)). Tag: duty `PROCEDURAL`.  
  <sub>from 2021-11-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A9 - Children

- `age_source:` **statutory**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `child_age:` **14**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **Under 14** — minor PI is *sensitive* by definition (Art. 31): guardian consent, dedicated processing rules, disclosure directly to guardians, guardian identity verification (per childrens-consent file). Tag: `PROCEDURAL`.  
  <sub>from 2021-11-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **approval-based**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `transfer_model:` approval-based (strictest globally, sourced). Arts. 38–43 — one of: **CAC security assessment** (mandatory for CII operators; processors of 1M+ individuals' PI; or 100k+ individuals / 10k+ sensitive-PI individuals in the preceding year); CAC-recognized certification; **CAC Standard Contract** (eff. June 1 2023); other CAC-prescribed conditions. Art. 43 reciprocal countermeasures. **Sourced schema rule: if you cannot lawfully transfer it, don't collect it** — transfer feasibility constrains collection from day one. Tag: `PROCEDURAL` (mechanism) + `ARCH-DISSOLVES` where processing stays in-country or data is non-personal pre-export — the strongest business case in any regime for local-only/PSI/MPC designs (`skills/privacy-architecture/SKILL.md`).  
  <sub>from 2021-11-01 · `PROCEDURAL` · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A11 - Security safeguards

- `standard:` **principles**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **Art. 51** (web-verified 2026-07-17): internal management systems + operating procedures · **categorical management** · technical measures (encryption, de-identification) · access-authority limits + training · incident-response plans; safeguard adequacy is assessed inside the Art. 55/56 PIA (measures "lawful, effective, appropriate to risk"). **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2021-11-01 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered**  
  <sub>from 2021-11-01 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `dpia_model:` mandatory-triggered. **Art. 55** — PIA required *before*: processing sensitive PI; automated decision-making; entrusting processing / sharing / disclosure; providing PI overseas; other processing with major influence on individuals. **Art. 56** content: lawfulness/legitimacy/necessity of purpose and means; impact on rights + security risk; whether protection measures are lawful, effective, proportionate. **Records retained ≥ 3 years.** Tag: `PROCEDURAL`.  
  <sub>from 2021-11-01 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
