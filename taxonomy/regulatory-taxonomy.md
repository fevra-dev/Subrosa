---
name: regulatory-taxonomy
description: Normalized cross-jurisdiction regulatory mapping layer for the Subrosa privacy suite. One frozen axis set; one record file per jurisdiction. Use when answering any cross-jurisdiction compliance question ("who has a 72-hour breach clock", "which regimes treat geolocation as sensitive", "what age is a child in Brazil"), when adding a new jurisdiction to the suite, or when a downstream skill (consent-language, data-minimization, privacy-impact-assessment) needs a statutory citation. Records are the single source of truth; prose skills cite records.
---

# Regulatory Taxonomy — Master

**Schema: v1.1 — omnibus axes A0–A12 FROZEN 2026-07-04 (unchanged); sectoral overlay profile S0–S5 added 2026-07-05 (operator-approved).** Any change to A0–A12 requires a version bump, a change note here, and re-validation of every FULL record; the S-profile extends the schema without touching them.

**Regulatory status:** Records carry their own "current as of" date. This layer is for schema design, audit, and disclosure drafting — not legal advice. Verify effective dates and pending rulemakings against primary sources before advising in a regulated context.

---

## Design Contract

1. **One record per regime.** Each jurisdiction record is a standalone file (`regulatory-taxonomy--<iso>-<statute>.md`) populated against the axes below. Closely-coupled instruments share a record with a divergence block (EU GDPR + UK GDPR; PIPEDA + Quebec Law 25).
2. **Records are source of truth.** Downstream skills (consent-language, data-minimization, privacy-impact-assessment) cite records; they do not restate statutory facts. (Wiring of downstream skills is Phase 2 — until then the prose files remain authoritative where they conflict, and conflicts get logged, not silently resolved.)
3. **Citation floor.** Every cell is backed by a statutory citation verifiable against the suite's reference files, or carries `[UNVERIFIED — confirm against primary source]`. An empty cell marked *not located* is correct; a fabricated citation is a defect. Cells where the suite's own sources are suspected wrong carry `[VERIFY — <reason>]` and keep the sourced value.
4. **Omnibus scope + sectoral overlays.** Axes A0–A12 model omnibus data-protection regimes. Sectoral/single-purpose laws do not fit them without distortion — they use the **Sectoral Overlay Profile** below (v1.1, operator-approved 2026-07-05). Do not force a sectoral law into the omnibus template.

---

## Sectoral Overlay Profile (S0–S5) — v1.1

Sectoral laws are modeled as *modifiers on the omnibus baseline*, not parallel regimes. When a record's S0 trigger fires, its S3 overlay rewrites the affected omnibus-axis floors for that data/entity scope — which keeps the floor matrix and conflict register composable.

| Field | Content |
|---|---|
| S0 | **Scope trigger** — data type × entity class that pulls a system into the law |
| S1 | **Enforcement** — authority, penalties, private right of action |
| S2 | **Obligation spine** — the law's own core structure, in its own shape |
| S3 | **Overlay map** — which A-axes it hardens or overrides when triggered ("A8 → 60-day clock") |
| S4 | **Interactions** — preemption, carve-outs, layering with other laws |
| S5 | **Defined lists** — identifier/category lists the law itself defines (18 PHI, NPI, biometric identifiers) |

Enforcement-mode tags apply to S-cells exactly as to A-cells.

---

## The Axes (A0–A12)

Every record populates all thirteen axes. Each axis row carries: normalized value(s) → citation(s) → P-mapping (P1–P7 per `skills/data-minimization/SKILL.md`) → enforcement-mode tag.

| Axis | Name | Normalized field(s) |
|---|---|---|
| A0 | Scope & applicability | Territorial trigger · extraterritorial reach · covered entities · thresholds/exemptions |
| A1 | Enforcement | Authority · penalty ceiling · private right of action (Y/N) |
| A2 | Lawful basis & consent model | `basis_model:` enumerated-bases / consent-centric / notice-and-optout · default posture (opt-in/opt-out) · sensitive-data escalation |
| A3 | Collection limitation (minimization hook) | `test_type:` necessity / proportionality+necessity / reasonableness / minimum-necessary · operative statutory text |
| A4 | Purpose limitation | Binding rule · compatible-use standard |
| A5 | Sensitive categories | `sensitive_model:` prohibitive-list / contextual / rights-based-list · category list · processing trigger |
| A6 | Data-subject rights | Rights vector (access · rectification · erasure · restriction · portability · objection · ADM/profiling · opt-out-of-sale · limit-sensitive · de-indexing) · response clock + extension |
| A7 | Retention & erasure | Storage-limitation rule · deletion duty · immutability conflict note |
| A8 | Breach notification | `clock_model:` fixed-clock / promptness-standard / none · authority deadline · individual deadline · threshold |
| A9 | Children | Age threshold (statutory vs guidance) · consent mechanism |
| A10 | Cross-border transfer | `transfer_model:` adequacy+mechanisms / accountability / approval-based / localization · mechanisms |
| A11 | Security safeguards | Standard · specificity (principles vs prescriptive) |
| A12 | DPIA / PIA | `dpia_model:` mandatory-triggered / none / risk-analysis-equivalent · triggers · prior-consultation duty |

**P-mappings** use the suite's seven minimization principles exactly as defined in `skills/data-minimization/SKILL.md`: P1 Collection Limitation · P2 Purpose Specification & Binding · P3 Accuracy & Minimality of Precision · P4 Storage Limitation · P5 Identifier Minimality · P6 Separation of Concerns · P7 Cryptographic Minimization. Where an existing suite file already maps a provision to principles, that mapping is preserved verbatim.

---

## Enforcement-Mode Tags (the cypherpunk layer)

Each obligation is tagged for whether architecture or only process can satisfy it — this operationalizes the suite thesis (*compliance is a floor, selective disclosure is the ceiling*, `skills/privacy-suite/SKILL.md`) and bridges to `skills/privacy-architecture/SKILL.md`.

| Tag | Meaning | Example |
|---|---|---|
| `ARCH-DISSOLVES` | A selective-disclosure architecture renders the obligation moot for the data in question — the duty never attaches because identifiable data never exists in the relevant form | Breach notification for data held only as commitments; erasure via crypto-erasure/off-chain design |
| `ARCH-SATISFIES` | The duty attaches, but a technical measure discharges it | Encryption for safeguards mandates; automated TTL for retention limits; pseudonymization for minimization |
| `PROCEDURAL` | Irreducibly process/paper — only organizational action satisfies it | Notices, DPO designation, records of processing, regulator consultation, consent UX, board reporting |
| `ARCH-MANDATES` *(v1.1)* | The statute requires the architectural property itself — policy cannot comply, only the design can | AU APP 2 (must *offer* anonymity); DPDPA § 9 tracking ban; BIPA § 15(c) profit prohibition |

**Tagging rules:**
1. **The universal dissolution is assumed, not tagged.** Data never collected creates no duty under any regime (Hughes' transaction-necessity principle = P1). Tags describe obligations *for the data a system does hold* — otherwise every cell would read ARCH-DISSOLVES and the tag would carry no information.
2. **Split where the statute splits.** An axis can carry different tags per sub-obligation (e.g., A8: the notification *duty* is PROCEDURAL once triggered, but encryption safe-harbors make the *trigger* ARCH-SATISFIES).
3. Where a tag references a primitive, use the `skills/privacy-architecture/SKILL.md` vocabulary (ZKP, anonymous credentials, blind signatures, commitments, stealth addresses, PSI, HE, MPC, TEE, differential privacy).

---

## Record Statuses & Depth Definitions

| Status | Definition |
|---|---|
| `FULL` | All axes populated with normalized values, citations, P-mappings, and enforcement-mode tags; reconciled against every suite file that mentions the regime; divergence blocks complete |
| `SCAFFOLD` | All axes present; each has at minimum a normalized value + primary citation (or `[UNVERIFIED]`); tags applied; detail tables abbreviated |
| `STUB` | Record header + empty axes marked *not populated*, with pointers to any existing suite content |
| `SECTORAL-OVERLAY` | Modeled on the Sectoral Overlay Profile (S0–S5, v1.1) as a modifier on the omnibus baseline — never forced onto A0–A12 |

---

## Registry

| Record | File | Tier | Status |
|---|---|---|---|
| 🇨🇦 PIPEDA + Quebec Law 25 | `regulatory-taxonomy--ca-pipeda-law25.md` | 1 | structured (v2.0) — depth derived, see `tools/subrosa.py status` |
| 🇨🇦 Alberta PIPA + BC PIPA (provincial layer) | `regulatory-taxonomy--ca-ab-bc-pipa.md` | 1 | structured (v2.0) — depth derived, see `tools/subrosa.py status` |
| 🇪🇺 GDPR + 🇬🇧 UK GDPR | `regulatory-taxonomy--eu-gdpr-uk.md` | 1 | structured (v2.0) — depth derived, see `tools/subrosa.py status` |
| 🇺🇸 CCPA/CPRA (California) | `regulatory-taxonomy--us-ca-ccpa.md` | 1 | structured (v2.0) — depth derived, see `tools/subrosa.py status` |
| 🇧🇷 LGPD | `regulatory-taxonomy--br-lgpd.md` | 2 | structured (v2.0) — depth derived |
| 🇿🇦 POPIA | `regulatory-taxonomy--za-popia.md` | 2 | structured (v2.0) — depth derived |
| 🇨🇳 PIPL | `regulatory-taxonomy--cn-pipl.md` | 2 | structured (v2.0) — depth derived |
| 🇸🇬 PDPA (Singapore) | `regulatory-taxonomy--sg-pdpa.md` | 2 | structured (v2.0) — depth derived |
| 🇲🇾 PDPA (Malaysia) | `regulatory-taxonomy--my-pdpa.md` | 2 | structured (v2.0) — depth derived |
| 🇹🇭 PDPA (Thailand) | `regulatory-taxonomy--th-pdpa.md` | 2 | structured (v2.0) — depth derived |
| 🇦🇺 Privacy Act 1988 + APPs | `regulatory-taxonomy--au-apps.md` | 3a | structured (v2.0) — depth derived |
| 🇯🇵 APPI | `regulatory-taxonomy--jp-appi.md` | 3a | structured (v2.0) — depth derived, see `tools/subrosa.py status` |
| 🇮🇳 DPDPA (not in force) | `regulatory-taxonomy--in-dpdpa.md` | 3a | structured (v2.0) — depth derived |
| 🇨🇭 nFADP | `regulatory-taxonomy--ch-nfadp.md` | 3b | structured (v2.0) — depth derived |
| 🇰🇷 PIPA | `regulatory-taxonomy--kr-pipa.md` | 3b | structured (v2.0) — depth derived |
| 🇦🇪 PDPL (federal; DIFC/ADGM separate) | `regulatory-taxonomy--ae-pdpl.md` | 3b | structured (v2.0) — depth derived |
| 🇳🇬 NDPA | `regulatory-taxonomy--ng-ndpa.md` | 3b | structured (v2.0) — depth derived |
| 🇨🇱 Ley 21.719 (in force 2026-12-01; postponement bill pending) | `regulatory-taxonomy--cl-pdpl.md` | 3b | structured (v2.0) — depth derived |
| 🇻🇳 PDPL 91/2025/QH15 (re-authored 2026-07-05; predecessor `--vn-pdpd.md` retained as HISTORICAL) | `regulatory-taxonomy--vn-pdpl.md` | 3b | structured (v2.0) — depth derived |
| Long tail (AR 25.326, NZ Privacy Act, US states, SA/KE/ID — no suite source) | `regulatory-taxonomy--stubs.md` | 3c | STUB |
| 🇺🇸 HIPAA (health) | `regulatory-taxonomy--us-hipaa.md` | S | structured (v2.0, sectoral overlay) |
| 🇺🇸 GLBA / FTC Safeguards (financial) | `regulatory-taxonomy--us-glba.md` | S | structured (v2.0, sectoral overlay) |
| 🇺🇸 COPPA (children) | `regulatory-taxonomy--us-coppa.md` | S | structured (v2.0, sectoral overlay) |
| 🇺🇸 BIPA (Illinois biometrics) | `regulatory-taxonomy--us-il-bipa.md` | S | structured (v2.0, sectoral overlay) |
| 🇺🇸 FERPA (education) | `regulatory-taxonomy--us-ferpa.md` | S | structured (v2.0, sectoral overlay) |
| 🇪🇺 ePrivacy Directive | `regulatory-taxonomy--eu-eprivacy.md` | S | structured (v2.0, sectoral overlay) |
| 🇪🇺 NIS2 | `regulatory-taxonomy--eu-nis2.md` | S | structured (v2.0, sectoral overlay) |
| 🇪🇺 DORA | `regulatory-taxonomy--eu-dora.md` | S | structured (v2.0, sectoral overlay) |
| 🇪🇺 AI Act | `regulatory-taxonomy--eu-ai-act.md` | S | structured (v2.0, sectoral overlay) |
| 🇬🇧 Online Safety Act (age assurance) | `regulatory-taxonomy--uk-osa.md` | S | structured (v2.0, sectoral overlay) |
| 🇨🇦 PHIPA (Ontario health) | `regulatory-taxonomy--ca-on-phipa.md` | S | structured (v2.0, sectoral overlay) |

**Derived artifacts** (regenerate on any record change): `regulatory-taxonomy--floor-computed.md` — generated values (`tools/subrosa.py render`) · `regulatory-taxonomy--floor.md` — strictest-regime-wins design floor · `regulatory-taxonomy--conflicts.md` — cross-regime conflict register C1–C8 · `regulatory-taxonomy--arch-rollup.md` — architecture-vs-policy roll-up. Derived 2026-07-04 from Tier-1 + suite prose.

---

## Cross-Jurisdiction Quick Index (Phase-2 seed)

Compact answers to the motivating queries. Full strictest-wins derivation happens in Phase 2; this index is regenerated whenever a record changes.

**Breach clocks (regulator):** GDPR/UK 72h fixed · Quebec Law 25 **promptly** *(primary-source corrected 2026-07-05 — suite's prior 72h claim was wrong)* · LGPD 3 business days (ANPD Res. 15/2023) · Singapore PDPA 3 calendar days · Thailand PDPA 72h · PIPL "immediately" · PIPEDA "as soon as feasible" (RROSH) · Alberta PIPA "without unreasonable delay" (s. 34.1; individuals only on Commissioner order) · **BC PIPA none** (voluntary) · POPIA "as soon as reasonably possible" · CCPA none (civil action only). Source: `skills/consent-language/references/breach-notification.md` + reconciliation log.

**Children's ages:** US 13 (COPPA) · EU 16 default, member-state floor 13 · UK 13 (+AADC to 18) · Canada 13 (OPC guidance, non-statutory) · Brazil 18 · China 14 · South Africa 18 · Australia 15 (guidance). Source: `skills/consent-language/references/childrens-consent.md`.

**Sensitive-data consent posture:** opt-in/explicit — GDPR Art. 9, Law 25 Art. 12 PPIPS, PIPL Arts. 28–32 (separate consent), LGPD Art. 11, APPI Art. 17(2) · rights-based limit — CCPA § 1798.121 · contextual, no closed list — PIPEDA (sensitivity scales safeguards, Cl. 4.7.1).

**Minimization test wording:** necessity (3-limb) — GDPR Art. 5(1)(c) · necessity + non-indiscriminate — PIPEDA Cl. 4.4.1 · reasonably-necessary-and-proportionate — CCPA § 1798.100(c) *(anchor corrected 2026-07-17)* · minimum-necessary + excessive-collection prohibition — PIPL Art. 6 · reasonable-person — Singapore PDPA s. 18.

**DPIA mandatory:** GDPR Art. 35(3) triggers + EDPB 09/2022 two-of-nine · Quebec Law 25 Art. 63.5 (any risky tech project, before implementation) · PIPL Art. 55 (sensitive PI, ADM, entrustment/sharing, export) · CCPA: CPPA risk-assessment regs **in force Jan 1 2026** (pre-2026 activities assessed by Dec 31 2027; first filings Apr 1 2028) — verified 2026-07-17. Source: `skills/privacy-impact-assessment/references/dpia-triggers.md`.

---

## Freeze Record — v1.0

Frozen 2026-07-04 after the axis set survived three structurally distinct regime types without special-casing:

| Stress | Regime | What it forced |
|---|---|---|
| Civil-law enumerated-basis necessity regime | GDPR | A2 `enumerated-bases`; A5 `prohibitive-list`; A8 `fixed-clock`; A12 `mandatory-triggered` |
| Common-law consent-centric reasonableness regime | PIPEDA (+ Law 25 overlay) | A2 `consent-centric` with no enumerated basis list; A5 `contextual` with **no closed category list**; A8 `promptness-standard`; A9 guidance-age (non-statutory); overlay mechanism for sub-national divergence |
| US notice-and-opt-out proportionality regime | CCPA/CPRA | A2 `notice-and-optout` with **no lawful-basis concept at all**; A5 `rights-based-list`; A6 rights that exist nowhere else (opt-out-of-sale, limit-sensitive); A8 `clock_model: none` |

Every axis accommodates all three via its enumerated field values; no axis is null for any of the three; no regime required a bespoke axis. The overlay/divergence-block mechanism handles sub-national and post-Brexit forks without new axes.

**Change control:** post-freeze changes append here (date · change · reason · records re-validated). The Sectoral Overlay Profile (S0–S5, v1.1, added 2026-07-05) extends this file without altering A0–A12.

---

## Currency Protocol (added 2026-07-05, motivated by the Vietnam supersession)

Statute rot is the failure mode of a hand-curated legal reference. Rules:

1. **Every record carries `current as of`** in its header; a record older than **one quarter** is stale for advisory use until re-checked.
2. **Quarterly currency sweep:** web-check each record's reform-watch items, enforcement developments, and instrument status; update `current as of` even when nothing changed (the date is the evidence the check ran).
3. **Supersession trigger:** on any signal that an instrument is replaced or amended (new law enacted, commencement order, implementing regulation), the record gets a banner *immediately* — before re-authoring — so no downstream artifact consumes it silently. Precedent: `vn-pdpd` → `vn-pdpl` (PDPL 91/2025 caught in the 2026-07-05 sweep); Malaysia A1727 three-phase commencement.
4. **Derived artifacts regenerate** (floor, conflicts, arch-rollup, quick index) after any currency change that touches a floor-setting or conflict-party cell.
5. **Known standing watches** *(swept 2026-07-17)*: CA federal reform (C-27 died on prorogation Jan 6 2025; successor expected from the 45th Parliament; C-15 data-mobility amendment to PIPEDA, Feb 2026) · DPDPA phase-in (Rules notified Nov 14 2025; core duties May 13 2027) · ePrivacy Regulation (stalled) · CPPA regs enforcement posture (in force Jan 1 2026; ADMT compliance Jan 1 2027; first filings Apr 1 2028) · **EU AI Act Digital Omnibus fold-in** (OJ publication; substantive amendments pending in `eu-ai-act` S-record) · VN Decree 53 localization interplay · DIFC/ADGM records. *Resolved:* MY CBPDT Guidelines contents (reviewed 2026-07-17).

- **2026-07-04 — v1.0 review (no schema change).** Axes re-validated against all nine populated records: no nulls, no bespoke axes, enums absorbed all three structural outliers. Gaps logged for **v1.1**: (1) governance-roles field under A1 — DPO/representative/records-of-processing/registration (Law 25 privacy officer, MY 2024 DPO; GDPR Arts. 30/37 and PIPL Art. 52 `[UNVERIFIED — not in suite sources]`); (2) direct-marketing sub-field under A2 (POPIA § 69, SG PDPA Part IX DNC; ePrivacy Art. 13 is sectoral). Neither blocks the derived artifacts — both are pure-PROCEDURAL classes; bundle with the sectoral variant profile.
- **2026-11-12 — schema v2.0 structured-cell encoding (ADR-0004, Proposed). Axes A0–A12 unchanged.** `taxonomy/schema.toml` types the frozen axes; a migrated record lives in `taxonomy/data/<id>.toml` and its page here is generated. Reason: three records were wrong on the day they were stamped current (JP Act No. 56 of 2026; CA Bills C-15 and C-36) because a cell held one value and `Current as of` was an unsupported date. Records migrated and re-validated: `jp-appi`, `ca-pipeda-law25`, `eu-gdpr-uk`, `us-ca-ccpa` (all of Tier 1). **Enum changes needing operator approval:** A10 `transfer_model` gains `none`; A5 `categories` gains a controlled vocabulary. The Tier-1 fold reproduces `--floor.md` on every comparable row. `jp-appi` and `ca-pipeda-law25` now derive as SCAFFOLD, not FULL — required cells are *not located* (JP: A1 private right of action, A6 response clock; CA: A1 PIPEDA penalty ceiling and private right of action). Derived artifacts (floor, conflicts, arch-rollup) stay hand-authored until Tier 1 is structured.
- **2026-11-12 — sectoral overlay profile encoded (ADR-0004 rule 8).** S0 → `[trigger]`; S1 → A1 cells; S2/S5 → sectoral axes; **S3 → ordinary cells on A0–A12**, folded only when the overlay fires; S4 → `[[interaction]]`, recorded but not folded. Overlays migrated: `us-hipaa`, `us-coppa`, `us-il-bipa`, `ca-on-phipa`. **Needs operator approval:** the A3 strictness order (`minimum-necessary` ranked between `necessity` and `proportionality+necessity`). Sweep tooling added: `tools/subrosa.py sweep`, `.github/workflows/currency.yml`, `.fable/04-currency-sweep.md`.
- **2026-11-12 — second migration pass: 16 of 30 records structured.** Added `ca-ab-bc-pipa` and the seven remaining overlays (`uk-osa`, `eu-eprivacy`, `eu-nis2`, `eu-dora`, `eu-ai-act`, `us-glba`, `us-ferpa`). Canada, the EU/UK, the US records and Japan are now all structured. **Operator approved the A3 strictness order.** New cell state `absent = true` ("the regime has no such rule"). Still prose: Tier 2 (`br-lgpd`, `za-popia`, `cn-pipl`, `sg-pdpa`, `th-pdpa`, `my-pdpa`) and Tier 3 (`au-apps`, `in-dpdpa`, `ch-nfadp`, `kr-pipa`, `ae-pdpl`, `ng-ndpa`, `vn-pdpl`). US state omnibus laws remain a stub.
- **2026-11-12 — third migration pass: every live record is structured (30).** Tier 2 and Tier 3 converted with their axis prose kept verbatim as notes and typed cells added; eight of them (`ae-pdpl`, `au-apps`, `ch-nfadp`, `my-pdpa`, `ng-ndpa`, `sg-pdpa`, `th-pdpa`, `za-popia`) were **not** re-checked and derive as stale. New record `us-states` (Virginia-model base, ten state variants; built from a secondary comparison table). **Operator approved** `transfer_model: none` and the A5 category vocabulary. **Needs approval:** `basis_model` gains `principles-based` (for `ch-nfadp`). Japan's article numbers confirmed against the current translation. `vn-pdpd` stays as a historical prose page.
- **2026-11-12 — finishing pass on the eight stale records.** All 30 records now derive as current. `ae-pdpl` corrected (Executive Regulations never issued; penalty and breach-clock cells withdrawn). Four of the eight checks are weak and say so in their watch findings.
- **2026-11-13 — Tier 2–3 fill and computed floor.** Sourced cells added to `au-apps`, `sg-pdpa`, `th-pdpa`, `za-popia`, `ch-nfadp`, `ng-ndpa`, `my-pdpa` (private right of action, response clocks, scope, children's ages, transfer and DPIA models). `basis_model: principles-based` approved by the operator. New generated page `regulatory-taxonomy--floor-computed.md` (floor with and without overlays, tag roll-up), checked by `render --check`; the hand-written floor, conflicts and roll-up pages carry dated review banners and defer to it for values.
- **2026-11-13 — seven Tier 2–3 records reach FULL.** `au-apps`, `sg-pdpa`, `th-pdpa`, `za-popia`, `ch-nfadp`, `ng-ndpa`, `my-pdpa` now answer all 18 required fields (13 FULL, 6 SCAFFOLD, 11 overlays). Scope, authority, penalty ceiling and purpose binding were lifted into typed cells from each record's own notes at the notes' evidence grade. Malaysia's 21-day access clock now sets the A6 response floor.
- **2026-11-13 — remaining Tier 2–3 records.** `br-lgpd`, `kr-pipa`, `cn-pipl`, `vn-pdpl` reach FULL (17 FULL, 2 SCAFFOLD, 11 overlays). `ae-pdpl` stops at 15/18: private right of action, response clock and children's age cannot be answered while the Executive Regulations are unissued. **`in-dpdpa` corrected:** its substantive cells (A2–A12) moved to a `phase3` instrument commencing 2027-05-13, so they are pending and no longer fold. A6 response floor is now 10 days (Vietnam, Korea). Korea's breach cells updated to the 72-hour rule; Korea's penalty ceiling to the 10% tier in force 2026-09-11.
- **2026-11-13 — primary-source pass on floor-setters; provenance, scope, export.** 13 of 16 floor fields now have a setter read against the statute or regulator text this session (GDPR consolidated text, CCPA statute as published by the CPPA, Vietnam Decree 356, Swiss FDPIC, Thai PDPA s. 20). Still short: A5.categories and A6.rights (the CCPA-only members) and A9.child_age (Thailand, flagged). New commands `scope` and `export`; the computed floor page gains an Evidence column.
- **2026-11-13 — typed conflict register, crate links, diff.** `taxonomy/conflicts.toml` is now the source for the conflict register and `regulatory-taxonomy--conflicts.md` is generated from it (prose unchanged; party lists derived from cells). Crates declare what they serve in `Cargo.toml`. New commands `conflicts` and `diff`. Derived-party finding: `ae-pdpl` is a transfer-control party to C3, which the hand-written entry did not list.
- **2026-11-13 — sub-national places; contributor path.** `ca-on-phipa` is confined to Ontario and `us-il-bipa` to Illinois (`trigger.within`); they no longer fire for other provinces or states. Market codes `on` and `il` added. `CONTRIBUTING.md`, pull-request and issue templates, and a `new` command that scaffolds a record.
- **2026-11-13 — US states base read against the Virginia statute; operator decisions.** Nineteen base cells of `us-states` now cite the Code of Virginia (§§ 59.1-575 to 59.1-584) read on the Commonwealth's own site. ADR-0004 accepted. `transfer_model` gains `filing` (Vietnam). Contributor terms set to inbound = outbound with a DCO sign-off.
- **2026-11-13 — state variants read against statute: Texas, Connecticut, Maryland (official texts), Colorado (reproduction).** Corrections: Maryland's general minimisation test is `proportionality+necessity`, not `minimum-necessary` (the strict test is for sensitive data only); Connecticut moved to `proportionality+necessity` on 2026-07-01 and widened its scope and sensitive-data list; Texas has no numeric threshold. Two more regimes now co-set the A3 floor.
- **2026-11-13 — remaining six state variants read against statute.** Official texts: Minnesota, New Jersey (as enacted), Iowa, Utah (rights and enforcement), Florida (definitions). Oregon from a reproduction. Corrections: Iowa answers in 90 days, not the base's 45, and has no minimisation or purpose-limitation duty; Utah gained a correction right on 2026-07-01; Minnesota has a self-executing retention limit; Florida reaches only businesses over USD 1 billion that meet a second test. Engine fix: a variant cell marked absent now removes the inherited base value.
- **2026-11-13 — the four state laws signed in 2026.** Oklahoma (SB 546, in force 2027-01-01), Louisiana (SB 386, 2027-01-01), Alabama (HB 351, 2027-05-01) and Vermont (S.71, 2028-01-01) are variants of `us-states` tied to their own instruments, so they stay out of the fold until they commence. Thresholds, cure periods and penalty ceilings recorded from secondary sources; none of the acts read.
- **2026-11-13 — Digital Omnibus (data track) substance recorded as proposed cells.** Status unchanged: Council mandate 2026-10-21, no Parliament position, nothing in force. Recorded: the 96-hour, high-risk-only breach rule both institutions support; the personal-data definition change the Council dropped; AI development on legitimate interest; cookie rules staying in ePrivacy Art. 5(3). Proposed cells never fold.
- **2026-11-13 — Oregon resolved; Kentucky and Rhode Island added.** Oregon's enrolled HB 2008 bans targeted advertising, profiling and sale for under-16s and the sale of precise geolocation data (child age 16). Kentucky and Rhode Island, both in force since 2026-01-01, are variants `ky` and `ri`; Kentucky's 2027 rule on automatic content recognition data is recorded as pending.
- **2026-11-13 — three of the four 2026 state acts read.** Louisiana and Vermont from the legislatures' enrolled texts, Alabama from a scanned enrolled copy (flagged); Oklahoma's official text could not be fetched. Vermont will join the two-limb minimisation group and the under-18 group when it takes effect on 2028-01-01; Louisiana's thresholds are alternatives with no targeting limb. Nothing folds into the floor before each act's in-force date.
- **2026-11-13 — Oklahoma read; Rhode Island and Connecticut gaps closed.** Oklahoma's cells are primary. Rhode Island has no general minimisation or purpose-limitation duty in the sections read and no longer inherits the base test. Connecticut's amended assessment and minors sections were read.
- **2026-11-14 — Kentucky and Colorado.** Kentucky's remaining sections read on the Legislature's site; all cells primary. Colorado's minors' rules read in the official session law; its controller-duties section remains secondary.
- **2026-11-14 — Utah and Florida.** Utah has no minimisation or purpose-limitation duty and no longer inherits the base's; Florida's rights, duties and enforcement read.
- **2026-11-14 — New Jersey's 2026 amendment read; California sensitive list rechecked.** New Jersey bans the sale of sensitive data outright. California's list was read in a reproduction: gender identity removed, three categories noted as lacking slugs.
- **2026-11-14 — California regulations read in full.** The Agency's 11 CCR text (effective 2026-01-01) now anchors California's sensitive list, right to limit, rights, response times, under-16 rules and risk assessments. The Civil Code text itself is still unread.
- **2026-11-14 — Thailand's child age settled; Korea's Act read.** Thailand's 20 now rests on the Civil and Commercial Code. Korea's rights and private action are primary; its 10-day response figure still depends on the unread Enforcement Decree.
- **2026-11-14 — California statute read.** The Civil Code text now anchors California's scope, enforcement, private action, minimisation, purpose, retention, security and rights cells.
- **2026-11-14 — every floor field now has a primary setter.** Japan's and the EU's sensitive lists and Quebec's rights read in official texts.
- **2026-11-14 — Switzerland, Vietnam and Brazil read.** Switzerland and Vietnam are now mostly primary. Brazil was read in an older official compilation and is flagged throughout; its minimisation test is now recorded as two-limb.
- **2026-11-14 — Australia, South Africa and Singapore read.** Australia and South Africa are now largely primary; Singapore partly. South Africa is recorded as reaching responsible parties abroad that use means in the Republic.
- **2026-11-14 — federal Canada and the US overlays read.** PIPEDA's Schedule 1 and key sections, HIPAA breach notification, the GLBA Safeguards Rule, the COPPA Rule and the FERPA regulations read in official texts. Two corrections: PIPEDA's breach factors and the GLBA disposal cite.
- **2026-11-14 — Illinois, HIPAA security, India and Malaysia read.** BIPA fully primary. India's Act and Malaysia's Act read; both leave their breach-clock hours to subordinate instruments that were not read. Malaysia is recorded as reaching controllers abroad that use equipment in Malaysia.
- **2026-11-14 — HIPAA Privacy Rule read; Ontario PHIPA blocked.** Minimum necessary and the safe-harbor identifiers read in the 2018 annual CFR edition and flagged for version. Ontario's e-Laws site could not be fetched.
- **2026-11-14 — Ontario PHIPA read.** The Act read from an e-Laws download of the 2026-01-01 consolidation; identifier list corrected for s. 4(1)(c.1). O. Reg. 329/04 still unread.
- **2026-11-14 — O. Reg. 329/04 read.** Penalty maxima, breach-report circumstances, annual statistics and network-provider duties now primary; vendor-duties note added.
- **2026-11-14 — PIPEDA current text, Quebec PPIPS and BC PIPA read.** Version doubts on PIPEDA removed; Quebec response time and PIA cells corrected. Alberta PIPA still unread.
- **2026-11-14 — India's DPDP Rules and Malaysia's breach guideline read.** Both 72-hour clocks confirmed from copies of the official documents; Malaysia's clock start is ambiguous in the guideline itself.
- **2026-11-14 — Nigeria read.** NDPA 2023 and GAID 2025: two penalty tiers, no fixed response period (cell now absent), deletion self-executing.
- **2026-11-14 — Alberta PIPA, India's e-Gazette Rules and Malaysia's Malay guideline read from operator copies.** Canada now fully read; India's and Malaysia's copy flags removed.
- **2026-11-14 — Canada finalised.** Globe24h read for PIPEDA's reach; Bill C-36 read at first reading; Bill C-15 enacted but not in force; AB/BC PIPA now marked extraterritorial on the Clearview decisions.
- **2026-11-14 — GDPR and UK read.** GDPR record 30 cells primary; UK regulator now the Information Commission; DUAA transfers, ADM, complaints and storage-and-access read on legislation.gov.uk.
- **2026-11-14 — AI Act, NIS2, DORA and ePrivacy read.** AI Act fully primary from the EUR-Lex consolidation of 2026-07-27; the other three from reproductions of the official texts, flagged.
- **2026-11-14 — China read.** PIPL and three CAC instruments on cac.gov.cn; transfer bands updated to 2024; the 2025 incident measures' 4-hour clock moves the A8 hours floor from 72 to 4.
- **2026-11-14 — China's 2025 Regulations and amended Cybersecurity Law read.** Notes added; no floor change.
- **2026-11-14 — Korea read.** KLRI translation and law.go.kr Decree; basis model corrected to enumerated bases; breach threshold and possible-leak notice added.
- **2026-11-14 — Thailand read** (unofficial English translation, flagged). Deletion duty corrected to self-executing.
- **2026-11-14 — Singapore read** (archived copy of the official 2020 Revised Edition). Values confirmed; breach-threshold cell added; Schedules and Regulations still unread.
- **2026-11-14 — UAE read** (official English text). Basis model, sensitive consent and categories, deletion duty and transfer model corrected; ae-pdpl leaves conflict C3; Executive Regulations still unissued.
- **2026-11-14 — Breach floor split into two tiers** (operator-approved). Thresholds typed as any / risk / risk-or-scale / scale on 16 cells; size-limited clocks (China 4 h, GLBA) carry `condition = "scale"` and fold into a conditional tier. A8 baseline 72 hours; 4 hours above a size threshold. Export format 1.2.
- **2026-11-14 — Japan read** (official translations of the Act and Enforcement Rules). 20 of 27 cells primary; penalty ceiling restated; breach clock confirmed.
- **2026-11-14 — Brazil re-read** (Planalto compilation printed 2026-04-27, on gov.br). 17 of 24 cells primary; child age corrected to 12 (flagged); authority now Agência.
- **2026-11-14 — Gaps closed: Singapore breach regulations (500 people), UK GDPR Art. 8 (13, new power to change within 13-16); Korea still flagged (law.go.kr down).**
- **2026-11-14 — Design calls applied** (operator-approved). `governance-trigger-list` sensitive model (UAE); new `A10.transfer_assessment` field; C4 matches Quebec, China and Vietnam; four doubts removed.
- **2026-11-14 — Japan Act No. 56 of 2026 and Singapore PDP Regulations read** (operator-supplied official documents). Japan surcharge corrected (benefit received, no turnover percentage); Japan 25 of 27 primary; Singapore transfer mechanisms primary. C4 broadened to Quebec, China and Vietnam.
- **2026-11-14 — Browsing site rebuilt around plain questions.** `index.html` answers eleven questions from `taxonomy/questions.toml` (summaries checked against the data); `reference.html` keeps the full atlas.
- **2026-11-14 — Map added to the browsing site.** Answers shaded by place in one indigo ramp, ordered by each question's `deeper` list (checked); `taxonomy/places.toml` and Natural Earth outlines in `taxonomy/geo/map.json`.
- **2026-11-14 — Place pages.** Tapping any place on a map opens every law in force there; sectoral laws placed via `[also]` in `taxonomy/places.toml`.
- **2026-11-14 — Thailand read in Thai** (Royal Gazette text). 35 of 37 readings primary; lawful basis corrected to consent-centric (s. 24); amending bill watched.
- **2026-11-14 — Nigeria read in the Official Gazette.** 35 of 37 readings primary; sensitive-data consent and portability wording corrected; migrated notes rewritten.
- **2026-11-14 — Six US states recorded** (Delaware, New Hampshire, Nebraska, Tennessee, Indiana, Montana); all 19 Virginia-model states now on file. Delaware's 2027 amendment recorded as pending.
- **2026-11-14 — Thailand and Nigeria flags closed.** Nigeria's child age read in the Child's Rights Act (s. 277); Thailand's 2026 access-request notification recorded (secondary).
- **2026-11-14 — Original-language excerpts.** 36 readings (Japan, Thailand, Switzerland, Quebec) quote their provision in the enacted language; the site's Original text switch shows them.
- **2026-11-14 — Original text extended.** 68 readings in eight languages: Brazil, China, the UAE (Arabic, right to left) and Vietnam's decree added.
- **2026-11-14 — Reader tools.** Search, a printable one-page brief per country (Markdown, HTML, CSV), compare two countries, CSV downloads, a glossary and a keyboard-operable map.
- **2026-11-14 — Australia and South Africa read in the official text.** Both 35 of 35 primary. Australia's lawful-basis model corrected to principles-based; South Africa's access deadline corrected to 'a reasonable time' and its impact-assessment duty (Regulations 2018, reg. 4) recorded.
- **2026-11-14 — official-text pass on eleven records.** US federal acts, UK Online Safety Act, Brazil's breach rule, Malaysia, Vietnam (Law 91 in the Official Gazette), UAE, ePrivacy, CCPA and the US states base. Corrections: GLBA sets no penalty amount; the Online Safety Act has no special categories.
- **2026-11-15 — Chile added; state items closed.** Ley 21.719 read in the Diario Oficial: 30 cells, all primary, in force 2026-12-01 unless the postponement to 2027-10-15 is enacted first. Montana has no cure period (MCA 2025); New Jersey's P.L.2025, c.367 and Connecticut's Public Act 26-64 read.
- **2026-11-15 — EU overlays read in the Official Journal; state doubts closed.** ePrivacy, NIS2 and DORA (with its reporting RTS) re-read in official copies: EU doubts from 27 to 1. Florida, Rhode Island, Louisiana and Oregon doubts closed or narrowed.
- **2026-11-15 — Alabama checked against the Legislature's copy.** The engrossed bill matches the enrolled scan on every recorded reading; its opt-out-signal duty was removed in the Senate.
- **2026-11-15 — Alabama read in the enrolled act.** All six readings confirmed; doubts removed. The Senate dropped the opt-out-signal duty and added political-organisation and electric-provider exemptions.
- **2026-11-15 — change feed.** Atom and JSON Feed of corrections, new readings, commencements and watch items, each with its evidence grade and checked date (`subrosa.py feed`; `taxonomy/changes.toml`).
