# Record: Brazil - LGPD

> **GENERATED** from `taxonomy/data/br-lgpd.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `br-lgpd` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `br-lgpd` | Lei Geral de Proteção de Dados, Law No. 13,709/2018, as amended to Lei 15.352/2026; in force Sep 2020, sanctions Aug 2021 - Read in the Planalto compiled text as printed on 2026-04-27 and hosted on gov.br; the print cites Lei 15.352/2026 and MP 1.317/2025 | in force 2020-09-18 | 2026-11-14 ([source](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| EU-Brazil adequacy and ANPD transfer rules | EU and Brazil adopted mutual adequacy decisions on 2026-01-27; ANPD's own adequacy list not re-read | 2026-11-12 ([source](https://webiis08.mondaq.com/turkey/privacy-protection/1746760/two-minute-recap-data-protection-law-matters-around-the-globe-2026-january)) |

**Migrated 2026-11-12** from the prose record stamped 2026-07-17. Each axis's original prose is kept verbatim as a note; the typed cells above it are the normalized reading. Inline `[UNVERIFIED]` markers inside the notes are the original author's and still stand.

## A0 - Scope & applicability

- `extraterritorial:` **yes** - The offering and collection limbs reach processors outside Brazil. (LGPD Art. 3(II)-(III))  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `scope:` **Any processing carried out in Brazil, aimed at offering goods or services to or processing data of individuals in Brazil, or of data collected in Brazil** - Three alternative limbs, regardless of medium or of where the processor is based. (LGPD Art. 3)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- Extraterritorial (Art. 3): any processing of data of individuals in Brazil regardless of processor location — mirrors GDPR Art. 3. Thresholds/exemptions: *not located*.  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A1 - Enforcement

- `private_right_of_action:` **yes** - A controller or operator that causes patrimonial, moral, individual or collective damage by breaching the law must repair it; liability can be joint. (LGPD Art. 42)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `authority:` **Agência Nacional de Proteção de Dados (ANPD)** - The national data protection authority oversees compliance, issues regulations, applies sanctions and handles complaints. Lei 15.352/2026 made it a regulatory agency ('Agência'); the compiled text's Chapter IX heading and Art. 5 XIX carry the new name. (LGPD Arts. 5 XIX, 55-A, 55-J) `[VERIFY - The 2026 print still shows Art. 55-A with the old 'Autoridade' wording; the amending law itself was not read.]`  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `penalty_ceiling:` **2% of revenue in Brazil in the last year, excluding taxes, capped at BRL 50M per infraction** - Simple fine of up to 2% of revenue in Brazil in the last financial year, excluding taxes, capped at BRL 50 million per infraction; also warnings, daily fines, publication, blocking or deletion of data and suspension of activities. (LGPD Art. 52)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- ANPD. Penalties: up to BRL 50M per violation or 2% of Brazil revenue (capped BRL 50M per infraction). Private right of action: *not located*.  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **enumerated-bases** - Ten legal bases, including consent, legal obligation, contract, legitimate interest and credit protection. (LGPD Art. 7)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `default_posture:` **opt-in** - Consent is one of ten bases (Art. 7); where relied on it must be written or otherwise shown, for defined purposes, provable by the controller and revocable at any time; blanket authorisations are void. (LGPD Arts. 7, 8)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `sensitive_consent:` **opt-in-explicit** - Consent to process sensitive data must be specific and highlighted, for specific purposes; other bases without consent are listed. (LGPD Art. 11)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `basis_model:` enumerated-bases — **Art. 7 — ten enumerated bases, I–X (web-verified 2026-07-17)**: consent · legal/regulatory obligation · public-policy execution · research · contract performance · judicial/administrative/arbitral rights · protection of life/safety · health protection · legitimate interests · credit protection. Sensitive escalation: specific legal basis required — explicit consent or an Art. 11(II) ground. Children: specific consent from parent/guardian (Art. 14). Tag: `PROCEDURAL`.  
  <sub>from 2020-09-18 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A3 - Collection limitation

- `test_type:` **proportionality+necessity** - The necessity principle limits processing to the minimum needed for its purposes, covering data that is relevant, proportionate and not excessive. Recorded as the two-limb test because the article states both; previously recorded as necessity only. (LGPD Art. 6(III))  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `test_type:` necessity. **Art. 6(III)** — "limitação ao mínimo necessário para a realização de suas finalidades" (limitation to the minimum necessary for the purposes). Primary minimization hook; GDPR Art. 5(1)(c) analog. P-mapping: **P1**. Tag: `ARCH-DISSOLVES`.  
  <sub>from 2020-09-18 · P1 · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A4 - Purpose limitation

- `purpose_binding:` **Legitimate, explicit, informed purpose; further processing must be compatible with it** - Processing for legitimate, specific, explicit purposes made known to the data subject, with no later processing incompatible with them, and adequate to those purposes in context. (LGPD Art. 6(I)-(II))  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- Art. 6(I) purpose (legitimate, explicit, informed) + Art. 6(II) adequacy (compatible with disclosed purposes). P2. Tag: `PROCEDURAL` + `ARCH-SATISFIES` via separation/scoped identifiers.  
  <sub>from 2020-09-18 · P2 · `PROCEDURAL` · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Sensitive data may be processed only with specific, highlighted consent for specific purposes, or without consent where indispensable for listed purposes. (LGPD Art. 11)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `categories:` **racial-ethnic-origin, religious-beliefs, political-opinions, trade-union-membership, health, sexual-orientation, genetic, biometric** - Racial or ethnic origin, religious belief, political opinion, membership of a union or of a religious, philosophical or political organisation, health, sex life, and genetic or biometric data. (LGPD Art. 5(II))  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `sensitive_model:` prohibitive-list. Art. 5(II) + Art. 11: racial/ethnic origin; religious beliefs; political opinions; union membership; health / sexual life / sexual orientation; genetic/biometric data. CRITICAL tier always (sourced). Trigger: specific basis (explicit consent or Art. 11(II)). Tag: `ARCH-DISSOLVES` where attribute is proven not disclosed (ZKP/anonymous credentials); else `PROCEDURAL`.  
  <sub>from 2020-09-18 · `ARCH-DISSOLVES` · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, restriction, portability, objection, adm** - Confirmation and access; correction; anonymisation, blocking or deletion of unnecessary or unlawfully processed data; portability; deletion of data processed on consent; information on sharing and on refusing consent; revocation of consent (Art. 18); review of decisions taken solely by automated processing (Art. 20). Blocking is recorded as restriction. (LGPD Arts. 18, 20)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `response_days:` **15** - Confirmation or access in simplified form at once; a complete declaration within 15 days. (LGPD Art. 19)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- Access Art. 18(II) · rectification Art. 18(III) · anonymization/blocking/**deletion of unnecessary or excessive data** Art. 18(IV) (a minimization *right* — unique among modeled regimes) · erasure of consented data Art. 18(VI) · portability Art. 18(V) · **objection Art. 18 § 2** *(primary-source corrected 2026-07-05 — the suite rights matrix had duplicated Art. 18(II); § 2 grants opposition to processing on non-consent bases in case of noncompliance)* · ADM review Art. 20 · free access principle Art. 6(IV). Response clock: **15 days**, no extension listed (per rights matrix). Complaint: gov.br/anpd. Restriction / opt-out-of-sale / limit-sensitive / de-indexing: —. Tag: `PROCEDURAL`.  
  <sub>from 2020-09-18 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A7 - Retention & erasure

- `deletion_duty:` **self-executing** - Processing ends when the purpose is met or the data is no longer needed, and the data is then deleted, subject to listed exceptions such as legal obligations and research. (LGPD Arts. 15-16)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- Deletion right Art. 18(VI); prevention principle Art. 6(VIII). Storage limitation: **Art. 15** (termination events: purpose achieved / no longer necessary / period ended / revocation / ANPD order) + **Art. 16** (deletion after termination; four retention exceptions incl. legal obligation and anonymized research) — web-verified 2026-07-17. P4. Tag: `ARCH-SATISFIES` (TTL/crypto-erasure).  
  <sub>from 2020-09-18 · P4 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A8 - Breach notification

- `clock_model:` **fixed-clock** - The Act requires notice within a reasonable period set by the authority; the authority's regulation sets three business days from when the controller learns the incident affected personal data, to the ANPD and to the people affected, with a reasoned supplement within 20 business days. Small processing agents get double time. (LGPD Art. 48 §1; Resolution CD/ANPD No. 15/2024, Annex Arts. 6, 9)  
  <sub>from 2020-09-18 · [primary](https://sintse.tse.jus.br/documentos/2024/Abr/26/diario-oficial-da-uniao-secao-1/autoridade-nacional-de-protecao-de-dados-resolucao-no-15-de-24-de-abril-de-2024-aprova-o-regulamento), 2026-11-14</sub>
- `authority_deadline_hours:` **72** - Three business days to the ANPD, and to affected data subjects, from when the controller learns the incident affected personal data. Read in the Official Gazette of 26 April 2024 (DOU No. 81, s. 1, p. 114). (Resolution CD/ANPD No. 15 of 24 April 2024, Annex Arts. 6, 9) `[VERIFY - The clock is three business days, not 72 hours; 72 is the shortest it can be.]`  
  <sub>from 2020-09-18 · [primary](https://sintse.tse.jus.br/documentos/2024/Abr/26/diario-oficial-da-uniao-secao-1/autoridade-nacional-de-protecao-de-dados-resolucao-no-15-de-24-de-abril-de-2024-aprova-o-regulamento), 2026-11-14</sub>
- `clock_start:` **awareness** - From when the controller learns the incident affected personal data. (Resolution CD/ANPD No. 15 of 24 April 2024, Annex Arts. 6, 9)  
  <sub>from 2020-09-18 · [primary](https://sintse.tse.jus.br/documentos/2024/Abr/26/diario-oficial-da-uniao-secao-1/autoridade-nacional-de-protecao-de-dados-resolucao-no-15-de-24-de-abril-de-2024-aprova-o-regulamento), 2026-11-14</sub>
- `stage notification -> individuals` (trigger + **72 h**) - Three business days to the people affected, from when the controller learns the incident affected personal data. (Resolution CD/ANPD No. 15 of 24 April 2024, Annex Arts. 6, 9) `[VERIFY - The clock is three business days, not 72 hours; 72 is the shortest it can be.]`  
  <sub>from 2020-09-18 · [primary](https://sintse.tse.jus.br/documentos/2024/Abr/26/diario-oficial-da-uniao-secao-1/autoridade-nacional-de-protecao-de-dados-resolucao-no-15-de-24-de-abril-de-2024-aprova-o-regulamento), 2026-11-14</sub>
- `clock_model:` fixed-clock. Art. 48 + ANPD Resolution CD/ANPD No. 15/2023: **3 business days to ANPD; 5 business days to data subjects** (high-risk incidents). Threshold: significant risk to data subjects. Tag: duty `PROCEDURAL`; trigger surface shrinks with minimized holdings.  
  <sub>from 2020-09-18 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- `threshold:` **Relevant risk or damage: significant impact plus one of six criteria, large scale among them** - An incident may cause relevant risk or damage when it may significantly affect data subjects' interests and fundamental rights and also involves at least one of: sensitive data; data of children, adolescents or older people; financial data; authentication data; data under legal, judicial or professional secrecy; or data at large scale. (Resolution CD/ANPD No. 15/2024, Annex Art. 5)  
  <sub>from 2020-09-18 · [primary](https://sintse.tse.jus.br/documentos/2024/Abr/26/diario-oficial-da-uniao-secao-1/autoridade-nacional-de-protecao-de-dados-resolucao-no-15-de-24-de-abril-de-2024-aprova-o-regulamento), 2026-11-14</sub>
- `threshold_kind:` **risk-or-scale** - A harm test with a headcount limb (large scale) among the alternatives, so the clock reaches serious breaches whatever their size. (Resolution CD/ANPD No. 15/2024, Annex Art. 5)  
  <sub>from 2020-09-18 · [primary](https://sintse.tse.jus.br/documentos/2024/Abr/26/diario-oficial-da-uniao-secao-1/autoridade-nacional-de-protecao-de-dados-resolucao-no-15-de-24-de-abril-de-2024-aprova-o-regulamento), 2026-11-14</sub>

## A9 - Children

- `age_source:` **statutory** - The LGPD sets the consent rule; the age comes from another statute. (LGPD Art. 14) `[VERIFY - Lei 8.069/1990 Art. 2 not read.]`  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `child_age:` **12** - Children's data needs specific, highlighted consent from at least one parent or guardian; all minors' data must be processed in their best interest. The LGPD does not define 'criança'; under the Child and Adolescent Statute a child is under 12, and adolescents (12-17) carry no parental-consent rule here. (LGPD Art. 14) `[VERIFY - The age rests on the Child and Adolescent Statute (Lei 8.069/1990, Art. 2), not read; ECA Digital (Lei 15.211/2025) adds rules for minors online and was not read.]`  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- **Under 18** (Art. 14) — highest age threshold among modeled regimes. Specific parental/guardian consent; processing must serve the child's best interests; collecting data unnecessary to the service is prohibited. Operational rules: ANPD Resolution CD/ANPD No. 4/2023. Tag: `PROCEDURAL`.  
  <sub>from 2020-09-18 · `PROCEDURAL` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A10 - Cross-border transfer

- `transfer_model:` **adequacy+mechanisms** - Transfers to countries with adequate protection, or with safeguards such as specific or standard contractual clauses, global corporate rules or certifications; other routes include ANPD authorisation and specific, highlighted consent. (LGPD Art. 33)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `transfer_model:` adequacy+mechanisms. Art. 33: adequate-protection countries, or safeguards — SCCs (Art. 33(V)), BCRs (Art. 33(VII)). ANPD adequacy list: verify current as of use date (sourced instruction). Tag: `PROCEDURAL` + `ARCH-DISSOLVES` for data rendered non-personal pre-export.  
  <sub>from 2020-09-18 · `PROCEDURAL` · `ARCH-DISSOLVES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
- The EU and Brazil adopted mutual adequacy decisions on 2026-01-27: EU-Brazil flows no longer need SCCs.  
  <sub>from 2020-09-18 · [secondary](https://webiis08.mondaq.com/turkey/privacy-protection/1746760/two-minute-recap-data-protection-law-matters-around-the-globe-2026-january), 2026-11-12</sub>

## A11 - Security safeguards

- `standard:` **principles** - Processing agents must adopt technical and administrative security measures against unauthorised access and accidental or unlawful destruction, loss or alteration, from design onward. (LGPD Art. 46)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- Art. 46: technical and administrative measures against unauthorized access and accidental/unlawful destruction, loss, alteration, disclosure. Art. 6(VII) security principle. Principles-based. **P7**. Tag: `ARCH-SATISFIES`.  
  <sub>from 2020-09-18 · P7 · `ARCH-SATISFIES` · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>

## A12 - DPIA / PIA

- `dpia_model:` **risk-analysis-equivalent** - No general duty: the national authority may require a data protection impact report, including for sensitive data and processing on legitimate interest; controllers keep records of processing. (LGPD Arts. 10 §3, 37, 38)  
  <sub>from 2020-09-18 · [primary](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/L13709.pdf), 2026-11-14</sub>
- `dpia_model:` discretionary — **Art. 38**: ANPD may require DPIAs (RIPD); voluntary otherwise but expected (sourced: `skills/privacy-impact-assessment/SKILL.md` regime table — upgraded from [UNVERIFIED] 2026-07-04, see reconciliation log). No mandatory-trigger list; trigger conditions `[UNVERIFIED — confirm Art. 38 scope against primary source]`.  
  <sub>from 2020-09-18 · suite: `skills/data-minimization/references/regulatory-reference.md`, 2026-07-17</sub>
