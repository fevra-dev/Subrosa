# Record: Brazil - LGPD

> **GENERATED** from `taxonomy/data/br-lgpd.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `br-lgpd` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `br-lgpd` | Lei Geral de Proteção de Dados, Law No. 13,709/2018 (as amended by Law 13,853/2019); in force Aug 2020, penalties Aug 2021 | in force 2020-09-18 | 2026-11-12 ([source](https://webiis08.mondaq.com/turkey/privacy-protection/1746760/two-minute-recap-data-protection-law-matters-around-the-globe-2026-january)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| EU-Brazil adequacy and ANPD transfer rules | EU and Brazil adopted mutual adequacy decisions on 2026-01-27; ANPD's own adequacy list not re-read | 2026-11-12 ([source](https://webiis08.mondaq.com/turkey/privacy-protection/1746760/two-minute-recap-data-protection-law-matters-around-the-globe-2026-january)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `scope:` **Any processing of personal data of individuals in Brazil, regardless of where the processor is** (Art. 3)  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Extraterritorial (Art. 3): any processing of data of individuals in Brazil regardless of processor location — mirrors GDPR Art. 3. Thresholds/exemptions: *not located*.  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - Individual claims for damages, and collective claims by consumer bodies and the Public Prosecutor. (Art. 42)  
  <sub>from 2020-09-18 · [secondary](https://resourcehub.bakermckenzie.com/en/resources/global-data-and-cyber-handbook/latin-america/brazil/topics/regulators-enforcement-priorities-and-penalties), 2026-11-12</sub>
- `authority:` **Autoridade Nacional de Proteção de Dados (ANPD)**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `penalty_ceiling:` **2% of revenue in Brazil in the last year, excluding taxes, capped at BRL 50M per infraction** (Art. 52(II))  
  <sub>from 2020-09-18 · [secondary](https://lgpd-brazil.info/chapter_08/article_52), 2026-11-12</sub>
- ANPD. Penalties: up to BRL 50M per violation or 2% of Brazil revenue (capped BRL 50M per infraction). Private right of action: *not located*.  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `default_posture:` **opt-in**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_consent:` **opt-in-explicit**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `basis_model:` enumerated-bases — **Art. 7 — ten enumerated bases, I–X (web-verified 2026-07-17)**: consent · legal/regulatory obligation · public-policy execution · research · contract performance · judicial/administrative/arbitral rights · protection of life/safety · health protection · legitimate interests · credit protection. Sensitive escalation: specific legal basis required — explicit consent or an Art. 11(II) ground. Children: specific consent from parent/guardian (Art. 14). Tag: `PROCEDURAL`.  
  <sub>from 2020-09-18 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **necessity**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `test_type:` necessity. **Art. 6(III)** — "limitação ao mínimo necessário para a realização de suas finalidades" (limitation to the minimum necessary for the purposes). Primary minimization hook; GDPR Art. 5(1)(c) analog. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2020-09-18 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Legitimate, explicit, informed purpose; further processing must be compatible with it** (Art. 6(I)-(II))  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Art. 6(I) purpose (legitimate, explicit, informed) + Art. 6(II) adequacy (compatible with disclosed purposes). P2. Tag: `PROCEDURAL` + `ARCH-SATISFIES` via separation/scoped identifiers.  
  <sub>from 2020-09-18 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `categories:` **racial-ethnic-origin, religious-beliefs, political-opinions, trade-union-membership, health, sexual-orientation, genetic, biometric**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `sensitive_model:` prohibitive-list. Art. 5(II) + Art. 11: racial/ethnic origin; religious beliefs; political opinions; union membership; health / sexual life / sexual orientation; genetic/biometric data. CRITICAL tier always (sourced). Trigger: specific basis (explicit consent or Art. 11(II)). Tag: `ARCH-DISSOLVES` where attribute is proven not disclosed (ZKP/anonymous credentials); else `PROCEDURAL`.  
  <sub>from 2020-09-18 · `ARCH-DISSOLVES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, portability, objection**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `response_days:` **15** - Confirmation in simplified form immediately; the full declaration within 15 days. (Art. 19) `[VERIFY - The 15 days is the access clock; no statutory period for the other rights was located.]`  
  <sub>from 2020-09-18 · [secondary](https://www.secureprivacy.ai/blog/lgpd-compliance-requirements), 2026-11-12</sub>
- Access Art. 18(II) · rectification Art. 18(III) · anonymization/blocking/**deletion of unnecessary or excessive data** Art. 18(IV) (a minimization *right* — unique among modeled regimes) · erasure of consented data Art. 18(VI) · portability Art. 18(V) · **objection Art. 18 § 2** *(primary-source corrected 2026-07-05 — the suite rights matrix had duplicated Art. 18(II); § 2 grants opposition to processing on non-consent bases in case of noncompliance)* · ADM review Art. 20 · free access principle Art. 6(IV). Response clock: **15 days**, no extension listed (per rights matrix). Complaint: gov.br/anpd. Restriction / opt-out-of-sale / limit-sensitive / de-indexing: —. Tag: `PROCEDURAL`.  
  <sub>from 2020-09-18 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Deletion right Art. 18(VI); prevention principle Art. 6(VIII). Storage limitation: **Art. 15** (termination events: purpose achieved / no longer necessary / period ended / revocation / ANPD order) + **Art. 16** (deletion after termination; four retention exceptions incl. legal obligation and anonymized research) — web-verified 2026-07-17. P4. Tag: `ARCH-SATISFIES` (TTL/crypto-erasure).  
  <sub>from 2020-09-18 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `authority_deadline_hours:` **72** - Three business days to the ANPD and to affected data subjects from when the controller learns the breach affected personal data. (Art. 48; Resolution CD/ANPD No. 15 of 24 April 2024) `[VERIFY - The clock is three business days, not 72 hours; 72 is the shortest it can be. The A8 note cites the resolution as '15/2023'; sources date it 2024.]`  
  <sub>from 2020-09-18 · [secondary](https://www.mattosfilho.com.br/en/unico/resolution-security-incident/), 2026-11-12</sub>
- `clock_model:` fixed-clock. Art. 48 + ANPD Resolution CD/ANPD No. 15/2023: **3 business days to ANPD; 5 business days to data subjects** (high-risk incidents). Threshold: significant risk to data subjects. Tag: duty `PROCEDURAL`; trigger surface shrinks with minimized holdings.  
  <sub>from 2020-09-18 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A9 - Children

- `age_source:` **statutory**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `child_age:` **18**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- **Under 18** (Art. 14) — highest age threshold among modeled regimes. Specific parental/guardian consent; processing must serve the child's best interests; collecting data unnecessary to the service is prohibited. Operational rules: ANPD Resolution CD/ANPD No. 4/2023. Tag: `PROCEDURAL`.  
  <sub>from 2020-09-18 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `transfer_model:` adequacy+mechanisms. Art. 33: adequate-protection countries, or safeguards — SCCs (Art. 33(V)), BCRs (Art. 33(VII)). ANPD adequacy list: verify current as of use date (sourced instruction). Tag: `PROCEDURAL` + `ARCH-DISSOLVES` for data rendered non-personal pre-export.  
  <sub>from 2020-09-18 · `PROCEDURAL` · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- The EU and Brazil adopted mutual adequacy decisions on 2026-01-27: EU-Brazil flows no longer need SCCs.  
  <sub>from 2020-09-18 · [secondary](https://webiis08.mondaq.com/turkey/privacy-protection/1746760/two-minute-recap-data-protection-law-matters-around-the-globe-2026-january), 2026-11-12</sub>

## A11 - Security safeguards

- `standard:` **principles**  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- Art. 46: technical and administrative measures against unauthorized access and accidental/unlawful destruction, loss, alteration, disclosure. Art. 6(VII) security principle. Principles-based. **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2020-09-18 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **risk-analysis-equivalent** `[UNVERIFIED - confirm against primary source]`  
  <sub>from 2020-09-18</sub>
- `dpia_model:` discretionary — **Art. 38**: ANPD may require DPIAs (RIPD); voluntary otherwise but expected (sourced: `skills/privacy-impact-assessment/SKILL.md` regime table — upgraded from [UNVERIFIED] 2026-07-04, see reconciliation log). No mandatory-trigger list; trigger conditions `[UNVERIFIED — confirm Art. 38 scope against primary source]`.  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
