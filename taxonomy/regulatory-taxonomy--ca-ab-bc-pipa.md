# Record: Canada — Alberta PIPA + British Columbia PIPA

| | |
|---|---|
| **Record** | `ca-ab-bc-pipa` |
| **Instruments** | Alberta Personal Information Protection Act, S.A. 2003, c. P-6.5 · British Columbia Personal Information Protection Act, S.B.C. 2003, c. 63 — near-twin statutes, both in force Jan 1 2004, both designated **substantially similar** to PIPEDA — organizations other than federal works are exempt from PIPEDA Part 1 for intra-provincial collection/use/disclosure (**SOR/2004-219** Alberta · **SOR/2004-220** BC; operative language verified verbatim against Justice Laws 2026-07-24) |
| **Status / Tier** | SCAFFOLD / Tier 1 (home-market provincial layer) |
| **Schema** | v1.0 |
| **Current as of** | 2026-07-24 (authored; **all section anchors primary-source verified same day** — AB King's Printer consolidation, bclaws.gov.bc.ca, Justice Laws) |
| **Sources** | **No suite prose source** (Malaysia pattern): authored against primary statute text (AB King's Printer PDF; bclaws current consolidation) + OIPC AB materials; corrections found during verification logged in `.fable/reconciliation-log.md` |
| **Reform watch** | **Alberta:** Standing Committee on Resource Stewardship PIPA review — final report **Feb 2025, 12 recommendations** (OIPC-levied administrative penalties, children's-privacy provisions, de-identified/anonymized-data definitions, consent revisions, breach-harm assessment); government engagement ran Feb–Spring 2026; **amendment bill expected 2026, none introduced as of 2026-07-24**. **BC:** Special Committee (2021) recommended mandatory private-sector breach notification — **not acted on as of 2026-07-24**; public-sector FOIPPA got mandatory reporting Feb 1 2023 (context only). Web-verified 2026-07-24 |

**Design rule (practical role of this record):** for consumer data, the Law 25/GDPR floor already exceeds both PIPAs on every axis — these statutes bind when the federal/Quebec layer *doesn't*: **intra-provincial processing** in AB/BC and, above all, **employee personal information**, which PIPEDA does not reach for provincially-regulated employers. A Canadian practice serving AB/BC clients works in this record more often through HR systems than through product schemas.

---

## A0 — Scope & Applicability

- **Territorial:** private-sector organizations in respect of personal information collected/used/disclosed within the province. Federal works (banks, telecoms, airlines) remain PIPEDA-governed; cross-border/inter-provincial commercial flows remain PIPEDA-governed.
- **Covered entities:** BC — all organizations including non-profits · Alberta — non-profits only in respect of **commercial activity** (s. 56(1): expressly includes selling/bartering/leasing membership, donor, or fundraising lists, and operating private schools or private post-secondary institutions; the Feb 2025 committee recommends clarifying non-profit obligations). The AB/BC PIPAs are the only Canadian regimes with a first-class **employee personal information** category (AB "personal employee information"; BC "employee personal information").
- **Extraterritorial reach:** none asserted; provincial constitutional scope.

Tag: — (scope axes carry no obligation).

## A1 — Enforcement

| | Alberta | BC |
|---|---|---|
| Authority | OIPC Alberta (orders) | OIPC BC (orders) |
| Penalty ceiling | offence fines: CAD 10,000 individuals / 100,000 organizations (s. 59) — **no administrative penalties** (the Feb 2025 committee recommends adding OIPC-levied penalties) | offence fines: CAD 10,000 individuals / 100,000 "person other than an individual" (s. 56) |
| Private right of action | damages for loss or injury after a Commissioner order becomes final (s. 60(1)) | "damages for actual harm" after a final order or conviction (s. 57) |

## A2 — Lawful Basis & Consent Model

- `basis_model:` **consent-centric** — express, implied/deemed, or opt-out as appropriate (AB s. 8; BC ss. 6–9 incl. deemed consent by conduct).
- **Employee-PI carve-out (the structural divergence from PIPEDA):** collection/use/disclosure of employee personal information **without consent** where reasonable for establishing/managing/terminating the employment relationship, with **prior notice** to the individual (AB ss. 15/18/21; BC ss. 13/16/19 — the notification limbs are ss. 13(3)/16(3)/19(3)).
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

- AB: use only for **reasonable purposes** and only to the **reasonable extent** for those purposes (s. 16(1)–(2)); disclosure has the identical two-limb shape (s. 19(1)–(2)); without-consent grounds enumerated (ss. 17, 20). BC: use ss. 14–15; disclosure ss. 17–18 — same structure, reasonable-person wording. Verified against statute text.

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

- **Response clocks diverge** *(corrected on primary-source verification 2026-07-24 — first draft said 45 for both)*: AB **45 days** (s. 28; extension s. 31) · BC **30 days** (s. 29(1); extension up to 30 more, s. 31). A national rights-workflow runs on the 30-day floor; AB's 45 is slack, never the design target.

Tag: `PROCEDURAL` (rights workflow; scope shrinks with holdings — tagging rule 1).

## A7 — Retention & Erasure

- AB s. 35(1)–(2): retain only as long as **reasonably required for legal or business purposes**; then, within a reasonable period, destroy the records or **"render the personal information non-identifying"** — anonymization as a statutory alternative to destruction.
- BC s. 35(1)–(2): where PI is **used to make a decision that directly affects the individual, retain it ≥ 1 year after using it**; otherwise destroy documents (or remove the means of association with individuals) "as soon as it is reasonable to assume" the collection purpose is no longer served and retention is no longer necessary for legal or business purposes — a statutory *minimum-retention* clause: TTL automation must encode the floor as well as the ceiling. Verified verbatim.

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

- `transfer_model:` **accountability** — no transfer restriction, localization, or assessment duty in either statute; organizations remain responsible for PI processed by service providers.
- **Alberta adds an outbound-notification duty (s. 13.1 — found on verification):** an organization using a service provider **outside Canada** to collect PI (s. 13.1(1)), or transferring PI to one (s. 13.1(2)), must notify the individual — notice, not restriction. BC has no equivalent. (BC *public-sector* localization, former FOIPPA s. 30.1, was repealed in 2021 and never applied to PIPA — context only.)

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

Shared posture vs PIPEDA: employee-PI no-consent-with-notice regime (PIPEDA has none) · reasonableness test (vs necessity + non-indiscriminate) · AB-only extras: the 45-day access clock (BC matches PIPEDA's 30) and the s. 13.1 outbound-service-provider notice · otherwise materially aligned — which is what "substantially similar" means in practice.
