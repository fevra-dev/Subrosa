# Record: Canada — Alberta PIPA + British Columbia PIPA

| | |
|---|---|
| **Record** | `ca-ab-bc-pipa` |
| **Instruments** | Alberta Personal Information Protection Act, S.A. 2003, c. P-6.5 · British Columbia Personal Information Protection Act, S.B.C. 2003, c. 63 — near-twin statutes, both in force Jan 1 2004, both designated **substantially similar** to PIPEDA (intra-provincial commercial activity is exempted from PIPEDA Part 1 by federal exemption orders) `[UNVERIFIED — exemption-order SOR citations not confirmed against primary source]` |
| **Status / Tier** | SCAFFOLD / Tier 1 (home-market provincial layer) |
| **Schema** | v1.0 |
| **Current as of** | 2026-07-24 (authored; reform status + breach-duty divergence web-verified) |
| **Sources** | **No suite prose source** (Malaysia pattern): authored from statute knowledge + 2026-07-24 web verification; unverified cells flagged per Design Contract rule 3 |
| **Reform watch** | **Alberta:** Standing Committee on Resource Stewardship PIPA review — final report **Feb 2025, 12 recommendations** (OIPC-levied administrative penalties, children's-privacy provisions, de-identified/anonymized-data definitions, consent revisions, breach-harm assessment); government engagement ran Feb–Spring 2026; **amendment bill expected 2026, none introduced as of 2026-07-24**. **BC:** Special Committee (2021) recommended mandatory private-sector breach notification — **not acted on as of 2026-07-24**; public-sector FOIPPA got mandatory reporting Feb 1 2023 (context only). Web-verified 2026-07-24 |

**Design rule (practical role of this record):** for consumer data, the Law 25/GDPR floor already exceeds both PIPAs on every axis — these statutes bind when the federal/Quebec layer *doesn't*: **intra-provincial processing** in AB/BC and, above all, **employee personal information**, which PIPEDA does not reach for provincially-regulated employers. A Canadian practice serving AB/BC clients works in this record more often through HR systems than through product schemas.

---

## A0 — Scope & Applicability

- **Territorial:** private-sector organizations in respect of personal information collected/used/disclosed within the province. Federal works (banks, telecoms, airlines) remain PIPEDA-governed; cross-border/inter-provincial commercial flows remain PIPEDA-governed.
- **Covered entities:** BC — all organizations including non-profits · Alberta — non-profits only in respect of **commercial activity** (AB s. 56) `[UNVERIFIED — section anchor; committee Rec. re non-profit clarification pending]`. The AB/BC PIPAs are the only Canadian regimes with a first-class **employee personal information** category (AB "personal employee information"; BC "employee personal information").
- **Extraterritorial reach:** none asserted; provincial constitutional scope.

Tag: — (scope axes carry no obligation).

## A1 — Enforcement

| | Alberta | BC |
|---|---|---|
| Authority | OIPC Alberta (orders) | OIPC BC (orders) |
| Penalty ceiling | offence fines up to CAD 100,000 (organizations) — **no administrative penalties** (the Feb 2025 committee recommends adding OIPC-levied penalties) `[UNVERIFIED — s. 59 anchor]` | offence fines up to CAD 100,000 `[UNVERIFIED — s. 56 anchor]` |
| Private right of action | damages action after a Commissioner order/conviction becomes final (AB s. 60) `[UNVERIFIED — anchor]` | same structure (BC s. 57) `[UNVERIFIED — anchor]` |

## A2 — Lawful Basis & Consent Model

- `basis_model:` **consent-centric** — express, implied/deemed, or opt-out as appropriate (AB s. 8; BC ss. 6–9 incl. deemed consent by conduct).
- **Employee-PI carve-out (the structural divergence from PIPEDA):** collection/use/disclosure of employee personal information **without consent** where reasonable for establishing/managing/terminating the employment relationship, with **prior notice** to the individual (AB ss. 15/18/21; BC ss. 13/16/19).
- Withdrawal: permitted on reasonable notice, subject to legal/contractual restrictions (AB s. 9; BC s. 9).
- Sensitive escalation: none — no sensitive-category concept (see A5).

P-mapping: P1, P2. Tag: `PROCEDURAL` (consent/notice UX); the employee-PI notice duty is irreducibly procedural.

## A3 — Collection Limitation (minimization hook)

- `test_type:` **reasonableness** — the third distinct Canadian test wording:
  - AB s. 11: collect only for purposes that are **reasonable**, and only **to the extent reasonable** for meeting those purposes.
  - BC s. 11: collect only for purposes that a **reasonable person would consider appropriate in the circumstances**.
- No "non-indiscriminate" limb (contrast PIPEDA Cl. 4.4.1) — the reasonable-person standard does equivalent work with less textual bite.

P-mapping: **P1**. Tag: `ARCH-DISSOLVES` — same construction-satisfies logic as PIPEDA A3; a selective-disclosure schema passes any reasonableness review by construction.

## A4 — Purpose Limitation

- Use/disclosure only for purposes consistent with collection purposes or with fresh consent (AB ss. 16–17, 19–20; BC ss. 14–15, 17–18) `[UNVERIFIED — anchors]`.

P-mapping: P2, P4. Tag: `PROCEDURAL` (purpose documentation) + `ARCH-SATISFIES` via separation (P6) / scoped identifiers (P5).

## A5 — Sensitive Categories

- `sensitive_model:` **contextual — no closed list** (same posture as PIPEDA: safeguards and consent form scale with sensitivity; no enumerated categories in either statute).

P-mapping: P7. Tag: `ARCH-SATISFIES`.

## A6 — Data-Subject Rights

| Right | AB | BC |
|---|---|---|
| Access | s. 24 | s. 23 |
| Correction | s. 25 | s. 24 |
| Erasure / portability / objection / de-indexing / ADM | — | — |

- **Response clock: 45 days** (AB s. 28; BC s. 29), extensible — note the divergence from PIPEDA/Law 25's 30-day clock; a national rights-workflow should run on the 30-day floor and treat 45 as slack, never the reverse.

Tag: `PROCEDURAL` (rights workflow; scope shrinks with holdings — tagging rule 1).

## A7 — Retention & Erasure

- AB s. 35: destroy or **anonymize** once no longer reasonably required for legal or business purposes.
- BC s. 35: destroy when purpose no longer served; where PI was used to make a decision about the individual, **retain ≥ 1 year** so the individual can access it `[UNVERIFIED — exact limb wording]` — a statutory *minimum-retention* clause: TTL automation must encode the floor as well as the ceiling.

P-mapping: P4. Tag: `ARCH-SATISFIES` (TTL/crypto-erasure; AB names anonymization as a sanctioned exit).

## A8 — Breach Notification — **the divergence axis**

| | Alberta | BC |
|---|---|---|
| `clock_model:` | **promptness-standard** | **none** (voluntary; OIPC BC guidance only) |
| Duty | report to Commissioner **"without unreasonable delay"** where a reasonable person would consider a **real risk of significant harm** (s. 34.1, in force 2010 — Canada's first mandatory private-sector breach law); Commissioner may then **require** the organization to notify individuals (s. 37.1) | no statutory duty; Special Committee 2021 recommended adding one — outstanding |

- The AB two-step (regulator first, individuals on order) is structurally unusual — the regulator, not the organization, ultimately controls individual notification.

Tag: duty once triggered `PROCEDURAL`; trigger surface `ARCH-DISSOLVES` under minimized/commitment-only holdings (the significant-harm threshold is a function of what was held, same as PIPEDA RROSH).

## A9 — Children

- **No provisions in either statute** (no threshold, no parental-consent mechanism). Alberta committee Rec.: add children's-privacy obligations — watch item.

Tag: — (currently no obligation to tag).

## A10 — Cross-Border Transfer

- `transfer_model:` **accountability** — no transfer restrictions, no localization, no assessment duty in either statute; organizations remain responsible for PI processed by service providers. (Contrast Law 25 Art. 17; BC *public-sector* localization (former FOIPPA s. 30.1) was repealed in 2021 and never applied to PIPA — context only.)

P-mapping: P6. Tag: `PROCEDURAL` (contractual accountability).

## A11 — Security Safeguards

- Identical operative phrase in both: **"reasonable security arrangements"** against unauthorized access, collection, use, disclosure, copying, modification, disposal (AB s. 34; BC s. 34). Specificity: principles-based, no prescribed measures.

P-mapping: P7. Tag: `ARCH-SATISFIES`.

## A12 — DPIA / PIA

- `dpia_model:` **none** — no PIA duty in either statute (OIPC AB publishes voluntary PIA guidance for the *health* sector under HIA, a separate statute — not this record's scope).

Tag: — .

---

## Divergence Block — AB vs BC (the two clauses that matter)

1. **Breach:** AB mandatory (s. 34.1 regulator report + s. 37.1 ordered individual notice) · BC **none**. A two-province deployment inherits the AB duty for AB data subjects only — but running one breach playbook to the AB standard is the only sane design.
2. **Enforcement trajectory:** AB is one bill away from administrative penalties + children's provisions + de-identification definitions (Feb 2025 committee report); BC has no active reform vehicle. Re-check both at every quarterly sweep.

Shared posture vs PIPEDA: 45-day clock (vs 30) · employee-PI no-consent-with-notice regime (PIPEDA has none) · reasonableness test (vs necessity + non-indiscriminate) · otherwise materially aligned — which is what "substantially similar" means in practice.
