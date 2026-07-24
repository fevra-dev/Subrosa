# Sectoral Record: Canada (Ontario) — PHIPA

| | |
|---|---|
| **Record** | `ca-on-phipa` · **Status:** SECTORAL-OVERLAY (S-profile v1.1) · **Current as of:** 2026-07-24 |
| **Instruments** | Personal Health Information Protection Act, S.O. 2004, c. 3, Sched. A · O. Reg. 329/04 (breach reporting, administrative penalties, network providers). Statute anchors verified **verbatim against the CanLII/e-Laws consolidation current to Jan 1 2026** (e-Laws currency 2026-07-20; operator-supplied snapshot) |
| **Currency note** | **2025, c. 7, Sched. 6 (in force Jan 1 2026) — the digital-health-identifier wave:** PHI definition extended to the individual's digital health identifier (s. 4(1)(h)); the *prescribed organization* (provincial EHR operator) is treated as a custodian for EHR and DHI records (Part V.1 expansion); health-number use permitted for prescribed DHI activities (s. 34(2)(f)); FIPPA carved out for PHI held by the prescribed organization. A DHI-touching design is inside PHIPA scope by definition |
| **Sources** | **No suite prose source** (Malaysia pattern): authored from statute knowledge; **all section anchors verified 2026-07-24** against the IPC's PHIPA FAQ, IPC news releases, Justice Laws (SOR/2005-399), and firm analyses of the Mar 2020 amendments; one correction found on verification (s. 10.1 in-force status) logged in `.fable/reconciliation-log.md` |
| **Enforcement watch** | **AMPs in force Jan 1 2024** (up to CAD 50,000 individuals / 500,000 organizations); **first AMPs issued Aug 2025 — PHIPA Decision 298** (physician ran 146 targeted EHR searches for newborn males to solicit for a private clinic): the IPC's progressive-enforcement posture now has teeth, and the fact pattern is *insider purpose-abuse of a shared EHR* — an access-control and audit-log failure, not a hack. Web-verified 2026-07-24 |

## S0 — Scope Trigger
**PHI × (health information custodian ∪ agent ∪ health-sector service provider).** Custodians (s. 3): practitioners, hospitals, pharmacies, labs, long-term-care homes, the ministry, others prescribed. **Agents** (s. 17) act for a custodian — the custodian remains liable. **Electronic service providers / health information network providers** (O. Reg. 329/04 s. 6; HINPs — providers of network services enabling custodians to exchange PHI electronically — carry enumerated duties incl. a **written privacy impact assessment made available to custodians, s. 6(3)**) — **this is the trigger that pulls a health-tech SaaS into PHIPA without it ever being a custodian.** Non-custodian recipients are bound by recipient restrictions (s. 49).

## S1 — Enforcement
IPC Ontario (orders, Part VI). **AMPs since Jan 1 2024:** CAD 50k / 500k ceilings (verified). Offences (s. 72): fines up to CAD 200,000 and/or 1 year imprisonment (individuals) / 1,000,000 (organizations) — **doubled from 100k/500k by the Mar 25 2020 amendments** (verified). Damages (s. 65): action after a final order/conviction; up to CAD 10,000 for **mental anguish where the harm was caused by wilful or reckless conduct** (verified; s. 65 does not preclude common-law claims — *Hopkins v. Kay*, 2015 ONCA 112, codified 2020).

## S2 — Obligation Spine
- **Circle-of-care implied consent** (ss. 18–20): custodians may assume implied consent for collection/use/disclosure **for providing health care**, within the circle; anything outside (marketing, research without REB waiver, fundraising beyond name/address) needs express consent.
- **Consent directives — the "lockbox"** (ss. 19–20, incl. s. 20(2)): the patient may withhold or withdraw consent for specific information or specific recipients, and the custodian must honor the restriction (with narrow override + mandatory "incomplete record" flag to the recipient). Part V.1 extends directives into the provincial EHR.
- **Dual minimization test** (s. 30): (1) do not collect/use/disclose PHI if **other information will serve the purpose**; (2) never **more than reasonably necessary** — statutory data-substitution *plus* proportionality.
- **De-identification exit:** "de-identify" is defined (s. 2) and de-identified information exits PHI scope; using PHI "for the purpose of disposing of the information or modifying the information in order to conceal the identity of the individual" is a permitted use without consent (**s. 37(1)(f)**, verified).
- **Electronic audit log (s. 10.1, added Mar 2020 — CORRECTED on verification: enacted but NOT yet proclaimed in force).** Confirmed against the Jan 1 2026 consolidation: the section sits under the e-Laws *"on a day to be named by proclamation of the Lieutenant Governor"* note (2020, c. 5, Sched. 6, s. 3) — as do the **consumer electronic service provider** framework (s. 54.1; 2020, c. 5, Sched. 6, s. 10) and the amended "de-identify" definition (2020, c. 5, Sched. 6, s. 1(2)). When proclaimed, custodians handling PHI electronically must maintain, **audit and monitor** a log recording the type of PHI, date/time of access, who accessed it, and whose PHI it was. Design to it *now* regardless: PHIPA Decision 298's penalties were only possible because the shared-EHR audit trail existed — the log is already the enforcement evidence even before it is the statutory duty.
- **Breach:** notify the **individual at the first reasonable opportunity** (s. 12(2)), including their right to complain to the IPC; **report to the IPC** in the circumstances prescribed by O. Reg. 329/04 (since 2017: use/disclosure without authority, stolen information, further use after breach, patterns, disciplinary events…); **annual breach statistics** to the IPC.

## S3 — Overlay Map (when S0 fires)
| Axis | Override |
|---|---|
| A2 | consent model becomes **circle-of-care implied + directive-qualified** — consent is granular, per-datum, per-recipient, and *revocable in flight*; the system must be able to segment and withhold (see tags) |
| A3 | test becomes the **s. 30 dual test** — data-substitution ("other information will serve") is harder than reasonableness and effectively mandates the P1/P3 remediations |
| A5 | all PHI is treated as sensitive — no internal tiering; safeguard ceiling applies to the whole record |
| A6 | access/correction under Part V — **30-day** response (s. 54, verified), extensible; correction duty has a professional-opinion carve-out |
| A8 | clock becomes **first-reasonable-opportunity** (individual) + prescribed-circumstances IPC report + annual statistics — no fixed regulator clock, but three distinct duties |
| A11 | hardens to prescriptive-leaning: electronic audit log (s. 10.1 — on proclamation; build now, see S2); safeguards s. 12(1); secure handling/retention/disposal s. 13 |
| A12 | PIAs mandatory for **health information network providers** (O. Reg. 329/04 s. 6(3), verified — written PIA available to custodians); for ordinary custodians a PIA is best-practice, not statute |

## S4 — Interactions
- **Displaces PIPEDA** for health information custodians' in-Ontario collection/use/disclosure: **SOR/2005-399**, *Health Information Custodians in the Province of Ontario Exemption Order* (operative language verified verbatim against Justice Laws 2026-07-24); PIPEDA re-attaches to cross-border commercial flows.
- Hospitals: FIPPA governs their non-PHI records; PHIPA prevails for PHI.
- The provincial layer composes: an Ontario clinic chain with AB/BC back-office staff runs PHIPA (patient data) + `--ca-ab-bc-pipa.md` (employee data) + PIPEDA (interprovincial flows) simultaneously — see the worked example (`examples/borealis-worked-example.md`).
- US comparison: same S-profile shape as HIPAA (`--us-hipaa.md`) but **consent-based, not authorization-based** — HIPAA permits without consent inside TPO; PHIPA *implies* consent and lets the patient revoke it (the lockbox). Do not port HIPAA assumptions.

## S5 — Defined Lists
PHI definition: s. 4(1)(a)–(h) — health/health-care history, provider identity, health number, substitute-decision-maker identity, payments/eligibility, donations, **and (h) the individual's digital health identifier** (added 2025, c. 7, in force Jan 1 2026) — plus mixed-record capture (s. 4(3): identifying non-health info in a PHI record is PHI). Health-number handling by non-custodians: s. 34(2) enumerated collection/use limbs (provincially funded health resources; custodian-disclosed purposes; prescribed express-consent identity/linking (b.1); governing bodies; prescribed research/planning; EHR; DHI activities) and s. 34(3) **no disclosure except as required by law** — verified verbatim.

**Tags:** consent-directive capability (in force) + electronic audit log (s. 10.1 — enacted, on proclamation) **`ARCH-MANDATES`** — the statute demands system properties (per-datum revocable disclosure control; tamper-evident access history); policy cannot comply, only the design can · s. 30 dual test + s. 37(1)(f) de-identification exit `ARCH-DISSOLVES` · safeguards `ARCH-SATISFIES` · breach duties, annual statistics, directive-override paperwork `PROCEDURAL`.
