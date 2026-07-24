# Worked Example: Borealis Health Technologies

**Fictional.** Borealis, its clinics, and every person and system here are invented for this walkthrough; any resemblance to a real organization is coincidental. The statutes, section numbers, and enforcement facts are real and carry the same verification status as the taxonomy records they cite. This is an illustration of the suite's method, not advice.

---

## The scenario

**Borealis Health Technologies Inc.** — a 40-person SaaS company, HQ in Montreal — sells booking, intake, and reminder software to physiotherapy and sports-medicine clinics. Current footprint:

- **Clinics in Ontario** (the product): Borealis hosts intake forms and appointment data for ~90 clinics. Patients are the clinics' patients, not Borealis's users.
- **Direct consumers in Quebec**: a B2C booking app where individuals find clinics and book directly.
- **Employees in Montreal, Calgary, and Vancouver** (HR data in one HRIS).
- **Stack**: single-region cloud (us-east-1 — note this now, it matters), Postgres, product analytics on raw events, optional stablecoin payment rail on Solana for clinic subscription fees.
- **Trigger for this exercise**: a rebuild of the intake pipeline — which, as a "technology project involving personal information," is exactly what makes the PIA mandatory before a line ships (Law 25 Art. 63.5).

The suite runs in this order: **jurisdiction floor → threat model → minimization audit → dissolution map → PIA → opsec pass**. Each step consumes the previous one.

---

## Step 1 — Which records fire (`taxonomy/regulatory-taxonomy.md`)

| Data population | Record(s) | Why |
|---|---|---|
| Ontario patients' intake + appointment data | `taxonomy/regulatory-taxonomy--ca-on-phipa.md` | **S0 analysis:** Borealis is not a health information custodian — the *clinics* are. Borealis is an **electronic service provider** to custodians, pulled into PHIPA by O. Reg. 329/04 with its own duties, and contractually bound as the custodians' agent-adjacent processor. This distinction drives the whole design: Borealis must *enable* the custodian's duties (lockbox, audit log) without acquiring PHI uses of its own. |
| Quebec consumer accounts | `taxonomy/regulatory-taxonomy--ca-pipeda-law25.md` | Law 25 for Quebec data subjects — the strictest omnibus layer in the stack (explicit consent for sensitive PI, Art. 63.5 PIA, Art. 17 outside-Quebec assessment, CAD 25M/4% ceiling). |
| Interprovincial + commercial flows | same record (PIPEDA limb) | Federal baseline: RROSH breach duty, Cl. 4.4.1 non-indiscriminate collection. |
| Calgary + Vancouver employees | `taxonomy/regulatory-taxonomy--ca-ab-bc-pipa.md` | Provincially-regulated employer → PIPEDA does not reach this HR data; the PIPAs' **employee-PI** regimes do (no-consent-with-notice, AB 45-day / BC 30-day access clocks, AB s. 34.1 breach duty / BC none). |
| Montreal employees | Law 25 (employee PI is in scope in Quebec) | |
| Stablecoin subscription rail | `taxonomy/regulatory-taxonomy--conflicts.md` **C8** | Clinic-to-Borealis B2B payments — low AML surface, but the rail's design should not foreclose the proof-of-innocence pattern (`skills/privacy-architecture/references/web3-privacy.md` §Regulatory-Compliant Privacy). |

**Floor derivation for the axes that bind here** (strictest-regime-wins, per `taxonomy/regulatory-taxonomy--floor.md`):

| Axis | Floor | Set by |
|---|---|---|
| A3 minimization | s. 30 dual test — *don't use identifying info if other info serves; never more than reasonably necessary* | PHIPA (harder than Law 25 necessity for the PHI population; apply suite-wide anyway — one pipeline, one standard) |
| A2 consent | circle-of-care implied **+ honor per-datum consent directives** (PHI) · explicit opt-in for sensitive PI (Quebec) | PHIPA + Law 25 |
| A6 rights clock | 30 days (Law 25/PIPEDA) — treat the PIPAs' 45 as slack, never the design target | Law 25 |
| A8 breach | individual notice at *first reasonable opportunity* (PHI, via the custodian) · CAI/OPC *promptly / as soon as feasible* · AB Commissioner *without unreasonable delay* — no fixed clock anywhere in this stack, which means the playbook, not a countdown, is the compliance artifact | composite |
| A10 transfer | **Art. 17 Law 25 assessment before PI leaves Quebec** — us-east-1 hosting fails closed until assessed; and PHI in a US region invites Archetype 6 analysis (below) | Law 25 |
| A12 | **PIA mandatory, before implementation** | Law 25 Art. 63.5 |

---

## Step 2 — Threat model (`skills/threat-model-privacy/SKILL.md`)

**Asset inventory (Phase 1), tiered:** intake answers (injury history, medications — PHI, CRITICAL) · appointment graph (patient×clinic×time — CRITICAL by inference: an appointment at a concussion clinic *is* health data) · consumer accounts (HIGH) · HR records incl. AB/BC employee PI (HIGH) · payment metadata incl. on-chain addresses (MODERATE, permanently public if on-chain) · analytics event stream (currently raw — tier inherits from its worst field).

**Adversaries (Phase 2, from `skills/threat-model-privacy/references/adversary-profiles.md`):**

- **Archetype 5 — Insider / Trusted Relationship** — *the priority adversary, and not hypothetically:* the first administrative monetary penalties under PHIPA (Decision 298, Aug 2025) were for a clinician running 146 targeted EHR searches to solicit patients. Borealis's equivalent: a clinic front-desk account, or a Borealis support engineer, browsing intake records. Mitigation is architectural: per-datum access scoping, an access audit log (PHIPA s. 10.1 — enacted, in force on proclamation, and already the IPC's enforcement evidence in Decision 298), and support tooling that surfaces *metadata about records, never record contents*.
- **Archetype 6 — Institutional / Legal** — cross-border compulsion: PHI + Quebec PI sitting in us-east-1 is within reach of US legal process (CLOUD Act) — this is what makes the A10 floor a *threat-model* finding, not just a compliance row. It is **likely** (ICD 203) that a Canadian-region migration plus field-level encryption with Canadian-held keys removes the practical compulsion surface for content, leaving only metadata exposure.
- **Archetype 2 — OSINT Aggregator** — the B2C app leaks clinic-affiliation signals (reviews, booking-slot availability) that compose into individual health inferences; see the opsec pass (Step 6).
- **Archetype 1 — Mass Credential Harvester** — commodity; passkeys for consumer auth, WebAuthn for clinic staff, no SMS.

**Attack chain worth writing down (Phase 3):** compromised clinic-staff credential → bulk export of intake history → extortion of patients. Every minimization decision in Step 3 shrinks this chain's payoff; that is the point of running the threat model *before* the schema audit.

---

## Step 3 — Minimization audit (`skills/data-minimization/SKILL.md`)

Field-level pass over the intake + events schema. Full vocabulary: P1–P7, remediation verbs per the skill.

| Field | Finding | Principle | Remediation |
|---|---|---|---|
| `intake.full_medical_history` (free text) | Collected for every visit type; a knee-strain booking does not need medication lists | P1 | **DROP** from default intake; condition-specific templates per clinic, custodian-controlled |
| `intake.health_card_number` | Collected by Borealis "for the clinic's billing" — Borealis never bills OHIP | P1 | **DROP** at Borealis; clinics collect it in their own billing system. (PHIPA s. 34(2): a non-custodian may collect/use health numbers only under enumerated limbs — chiefly provision of provincially funded health resources — and s. 34(3) bars disclosure except as required by law; for Borealis, holding it is pure liability) |
| `intake.date_of_birth` | Used only for age-appropriate exercise plans | P3 | **TRUNCATE** to birth year |
| `patient.email` (in events stream) | Raw email in analytics events for funnel joins | P5 | **HMAC** per-context (analytics key ≠ product key) — equality survives, cross-context linkage dies |
| `appointment.clinic_specialty × patient_id` | The inference asset from Step 2 | P6 | **SEPARATE** — booking service resolves specialty; analytics sees a coarse category |
| `events.*` (raw stream) | No retention bound; individual-level granularity for dashboard aggregates | P4, P7 | **ADD TTL** 90 days raw → **AGGREGATE** (differential privacy is overkill at 90 clinics; k-threshold suppression suffices — the skill's own escalation logic) |
| `consumer.device_fingerprint` | Collected "for fraud" with no fraud model in production | P1 | **DROP** (Cl. 4.4.1: indiscriminate collection) |
| `hr.emergency_contact`, `hr.sin` | Co-located with performance data in the HRIS | P6 | **SEPARATE** + **ENCRYPT**; AB/BC employee-PI notice text updated to name actual purposes (`taxonomy/regulatory-taxonomy--ca-ab-bc-pipa.md` A2) |
| `payments.wallet_address ↔ clinic_id` mapping | On-chain address linked to clinic identity in the same table as invoices | P6 | **SEPARATE**; fresh address per billing period (**SCOPE-REDUCE** applied on-chain — stealth-address pattern, `skills/privacy-architecture/references/web3-privacy.md` §Stealth Addresses) |
| `intake.consent_directive_flags` | *Missing entirely* — the schema cannot represent a lockbox | — | **ADD** (the one place the audit adds a field): per-datum, per-recipient directive flags + enforcement at the query layer. This is the `ARCH-MANDATES` cell from `taxonomy/regulatory-taxonomy--ca-on-phipa.md` S3/A2 made concrete |

Score before → after: 14 PII-bearing fields in the analytics path → 2 (both HMAC'd, TTL'd). The intake store shrinks to what a custodian's circle-of-care actually consumes.

---

## Step 4 — Dissolution map (`skills/privacy-architecture/references/regulatory-dissolution.md`)

What the Step-3 redesign does to the obligation register:

| Obligation | Record · axis | Tag | How discharged |
|---|---|---|---|
| PHIPA s. 30 dual test | `taxonomy/regulatory-taxonomy--ca-on-phipa.md` A3 | `ARCH-DISSOLVES` | Satisfied by construction post-audit — the schema *is* the compliance evidence |
| Breach trigger surface (RROSH / significant-harm / first-reasonable-opportunity) | all three records, A8 | `ARCH-DISSOLVES` (trigger) | Analytics path holds no identifiable PHI; a stolen events store is below every harm threshold in the stack — the breach *duty* remains PROCEDURAL for the intake store |
| Law 25 Art. 17 outside-Quebec assessment | `taxonomy/regulatory-taxonomy--ca-pipeda-law25.md` A10 | `ARCH-DISSOLVES` / `ARCH-SATISFIES` | Canadian-region primary + field-level encryption, Canadian-held keys; the assessment for residual US subprocessors shrinks to metadata |
| Consent-directive capability | `taxonomy/regulatory-taxonomy--ca-on-phipa.md` S3 | `ARCH-MANDATES` → **built** | Directive flags + query-layer enforcement + incomplete-record signal to recipients |
| Electronic audit log | `taxonomy/regulatory-taxonomy--ca-on-phipa.md` S2 | `ARCH-MANDATES` → **built** | Append-only access log, exposed to custodians — dischargeable the day s. 10.1 is proclaimed, and evidentiary for the IPC today |
| Safeguards (Cl. 4.7 / PIPA s. 34 / PHIPA s. 12) | all records, A11 | `ARCH-SATISFIES` | Encryption, tokenization, per-context HMAC (P7) |
| Consent UX, employee-PI notices, PIA paper, breach playbook, rights workflow | various | `PROCEDURAL` | The irreducible remainder — five workflows of paper, exactly as `taxonomy/regulatory-taxonomy--arch-rollup.md` predicts |

---

## Step 5 — PIA (`skills/privacy-impact-assessment/SKILL.md`, condensed)

Mandatory (Law 25 Art. 63.5 — new technology project; before implementation, retroactive is inadequate). The seven phases, compressed to what a reviewer needs:

1. **Scoping/necessity:** rebuild of intake pipeline; populations = ON patients, QC consumers, employees; necessity test passed per Step 3 (each retained field has a documented purpose).
2. **Processing description:** flows as per Step 1 table; subprocessors enumerated; us-east-1 → ca-central-1 migration is *inside* the project scope (doing the PIA first is what caught it).
3. **Risks (top 4):** insider browsing (Archetype 5 — high pre-mitigation) · cross-border compulsion (Archetype 6) · inference from booking metadata (Archetype 2) · custodian misconfiguration (clinic exports).
4. **Mitigations:** the Step-3/4 tables *are* the mitigation register — the PIA cites them rather than restating (source-of-truth rule).
5. **Rights assessment:** 30-day clock suite-wide; access requests for PHI route to the custodian (Borealis provides the export tooling); Law 25 portability (Art. 27) served by the same machine-readable export.
6. **Sign-off:** privacy officer (Law 25 requires one — designated, published) signs; residual risk = metadata exposure to subprocessors + custodian-side misuse, accepted with monitoring.
7. **Output + update duty:** PIA on file, available to CAI on request (consultation not required — no unmitigable high risk survived); re-open on material change (new subprocessor, new data category, AI features).

---

## Step 6 — Opsec pass (`skills/opsec-review/SKILL.md`)

One finding worth the pass: **published booking-slot availability is an inference channel** (Signal Category 3, Timing & Pattern). A clinic whose Tuesday concussion-protocol slots fill within an hour of a local junior-hockey game leaks individual-level health inference to anyone polling the public booking API. Remediation: rate-limit + coarsen public availability (show day-level, resolve exact slots post-auth) — **TRUNCATE** applied to an API, not a column, which is the point of running opsec *after* minimization: the schema was clean; the behavior still leaked.

---

## Outcome

Two sprints of architecture bought: the analytics breach surface dissolved, the Art. 17 assessment shrunk to metadata, both `ARCH-MANDATES` duties (lockbox, audit log) turned into product features the custodians need anyway — and the paper remainder is five known workflows, not an unbounded compliance program. **The taxonomy told us what binds; the architecture made most of it moot; the paper documents what's left.** That is the suite's thesis, run end-to-end on one fictional company.
