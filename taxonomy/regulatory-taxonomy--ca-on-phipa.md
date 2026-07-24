# Sectoral Record: Canada (Ontario) — PHIPA

| | |
|---|---|
| **Record** | `ca-on-phipa` · **Status:** SECTORAL-OVERLAY (S-profile v1.1) · **Current as of:** 2026-07-24 |
| **Instruments** | Personal Health Information Protection Act, S.O. 2004, c. 3, Sched. A · O. Reg. 329/04 (breach reporting, administrative penalties, network providers) |
| **Sources** | **No suite prose source** (Malaysia pattern): authored from statute knowledge + 2026-07-24 web verification (AMP regime + first penalty decision confirmed); unverified cells flagged per Design Contract rule 3 |
| **Enforcement watch** | **AMPs in force Jan 1 2024** (up to CAD 50,000 individuals / 500,000 organizations); **first AMPs issued Aug 2025 — PHIPA Decision 298** (physician ran 146 targeted EHR searches for newborn males to solicit for a private clinic): the IPC's progressive-enforcement posture now has teeth, and the fact pattern is *insider purpose-abuse of a shared EHR* — an access-control and audit-log failure, not a hack. Web-verified 2026-07-24 |

## S0 — Scope Trigger
**PHI × (health information custodian ∪ agent ∪ health-sector service provider).** Custodians (s. 3): practitioners, hospitals, pharmacies, labs, long-term-care homes, the ministry, others prescribed. **Agents** (s. 17) act for a custodian — the custodian remains liable. **Electronic service providers / health information network providers** (O. Reg. 329/04) carry their own duties `[UNVERIFIED — reg section anchors]` — **this is the trigger that pulls a health-tech SaaS into PHIPA without it ever being a custodian.** Non-custodian recipients are bound by recipient restrictions (s. 49).

## S1 — Enforcement
IPC Ontario (orders, Part VI). **AMPs since Jan 1 2024:** CAD 50k / 500k ceilings (verified). Offences (s. 72): fines up to CAD 200,000 (individuals) / 1,000,000 (organizations) + up to 1 year imprisonment, doubled by the 2020 amendments `[UNVERIFIED — current ceilings vs pre-2020]`. Damages action after final order/conviction; mental-anguish cap CAD 10,000 (s. 65) `[UNVERIFIED — anchor + cap]`.

## S2 — Obligation Spine
- **Circle-of-care implied consent** (ss. 18–20): custodians may assume implied consent for collection/use/disclosure **for providing health care**, within the circle; anything outside (marketing, research without REB waiver, fundraising beyond name/address) needs express consent.
- **Consent directives — the "lockbox"** (ss. 19–20, incl. s. 20(2)): the patient may withhold or withdraw consent for specific information or specific recipients, and the custodian must honor the restriction (with narrow override + mandatory "incomplete record" flag to the recipient). Part V.1 extends directives into the provincial EHR.
- **Dual minimization test** (s. 30): (1) do not collect/use/disclose PHI if **other information will serve the purpose**; (2) never **more than reasonably necessary** — statutory data-substitution *plus* proportionality.
- **De-identification exit:** "de-identify" is defined (s. 2) and de-identified information exits PHI scope; use of PHI to de-identify it is a permitted use `[UNVERIFIED — permitted-use anchor]`.
- **Electronic audit log** — custodians using electronic means must maintain, and provide to the IPC on request, an audit log of accesses (2020 amendments) `[UNVERIFIED — s. 10.1 anchor / in-force status of the audit-log provision]`.
- **Breach:** notify the **individual at the first reasonable opportunity** (s. 12(2)), including their right to complain to the IPC; **report to the IPC** in the circumstances prescribed by O. Reg. 329/04 (since 2017: use/disclosure without authority, stolen information, further use after breach, patterns, disciplinary events…); **annual breach statistics** to the IPC.

## S3 — Overlay Map (when S0 fires)
| Axis | Override |
|---|---|
| A2 | consent model becomes **circle-of-care implied + directive-qualified** — consent is granular, per-datum, per-recipient, and *revocable in flight*; the system must be able to segment and withhold (see tags) |
| A3 | test becomes the **s. 30 dual test** — data-substitution ("other information will serve") is harder than reasonableness and effectively mandates the P1/P3 remediations |
| A5 | all PHI is treated as sensitive — no internal tiering; safeguard ceiling applies to the whole record |
| A6 | access/correction under Part V, 30-day clock `[UNVERIFIED — clock anchor]`; correction duty has a professional-opinion carve-out |
| A8 | clock becomes **first-reasonable-opportunity** (individual) + prescribed-circumstances IPC report + annual statistics — no fixed regulator clock, but three distinct duties |
| A11 | hardens to prescriptive-leaning: audit log mandatory for electronic custodians; safeguards s. 12(1); secure handling/retention/disposal s. 13 |
| A12 | PIAs mandatory only for prescribed entities / network providers `[UNVERIFIED]`; for ordinary custodians a PIA is best-practice, not statute |

## S4 — Interactions
- **Displaces PIPEDA** for health information custodians' in-Ontario collection (federal exemption order, 2005 — substantially-similar mechanism) `[UNVERIFIED — SOR citation]`; PIPEDA re-attaches to cross-border commercial flows.
- Hospitals: FIPPA governs their non-PHI records; PHIPA prevails for PHI.
- The provincial layer composes: an Ontario clinic chain with AB/BC back-office staff runs PHIPA (patient data) + `--ca-ab-bc-pipa.md` (employee data) + PIPEDA (interprovincial flows) simultaneously — see the worked example (`examples/borealis-worked-example.md`).
- US comparison: same S-profile shape as HIPAA (`--us-hipaa.md`) but **consent-based, not authorization-based** — HIPAA permits without consent inside TPO; PHIPA *implies* consent and lets the patient revoke it (the lockbox). Do not port HIPAA assumptions.

## S5 — Defined Lists
PHI definition: s. 4(1)(a)–(g) — health/health-care history, provider identity, health number, substitute-decision-maker identity, payments/eligibility, donations, plus mixed-record capture (s. 4(3): identifying non-health info in a PHI record is PHI).

**Tags:** consent-directive capability + electronic audit log **`ARCH-MANDATES`** — the statute demands system properties (per-datum revocable disclosure control; tamper-evident access history); policy cannot comply, only the design can · s. 30 dual test + de-identification exit `ARCH-DISSOLVES` · safeguards `ARCH-SATISFIES` · breach duties, annual statistics, directive-override paperwork `PROCEDURAL`.
