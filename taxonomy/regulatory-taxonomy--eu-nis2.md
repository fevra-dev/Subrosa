# Sectoral Record: EU - NIS2 Directive

> **GENERATED** from `taxonomy/data/eu-nis2.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `eu-nis2` · **Schema:** v2.0 (sectoral overlay S0-S5, ADR-0004) |
| **Current as of** | 2026-11-12 (derived: oldest instrument/watch check) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `nis2` | Directive (EU) 2022/2555 (NIS2; repeals NIS1) - transposition deadline 2024-10-17; 23 of 27 member states transposed as of May 2026 | enacted 2022-12-14 · in force 2024-10-18 | 2026-11-12 ([source](https://www.legiscope.com/blog/nis2-enforcement-tracker-2026.html)) |
| `nis2-amendments` | Proposed NIS2 amendments - Digital Omnibus (COM(2025) 837) and the 2026-01-20 cybersecurity package - single entry point for incident reporting, operated by ENISA, to apply 18 months after the Omnibus enters into force | introduced 2025-11-19 | 2026-11-12 ([source](https://www.reedsmith.com/our-insights/blogs/viewpoints/102mmrn/proposed-amendments-to-nis2-recently-implemented-and-already-subject-to-change/)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Remaining member-state transpositions and first national enforcement | Four member states outstanding in May 2026; Luxembourg's law in force 2026-05-10; first fines reported in five member states | 2026-11-12 ([source](https://passwork.pro/blog/nis2-latest-news-may-2026/)) |

**Not a privacy law** - a cybersecurity law that meets privacy at logging, security measures and board accountability. Registered because its mandates are the counterparty in conflict C2 (logging vs storage limitation); the resolution is field-level minimization of PI in security telemetry, with tiered TTLs.

**Migration note (2026-11-12):** as of May 2026, 23 of 27 member states had transposed; four had not. Two sets of amendments are *proposed* (the Digital Omnibus single entry point for incident reports, and the January 2026 cybersecurity package). The NIS Cooperation Group adopted common incident-report templates on 2026-05-26.

## S0 - Scope trigger

**Data:** critical-infrastructure · **Where:** eu

**Essential entities** (energy, transport, banking, financial-market infrastructure, health, water, digital infrastructure, ICT service management, public administration, space), **important entities** (postal, waste, chemicals, food, manufacturing, digital providers, research), and DNS, TLD, cloud, CDN, data-centre and trust-service providers. Obligations bite through each member state's transposition law.

## S1 - Enforcement

- `authority:` **National competent authorities and CSIRTs** - National competent authorities supervise: essential entities ex ante (on-site inspections, off-site supervision, regular and targeted audits), important entities only ex post, on evidence of non-compliance. CSIRTs receive incident notifications. Management bodies approve and oversee the Art. 21 measures and can be held liable for infringements (Art. 20(1)). (Arts. 20(1), 23(1), 32-33)  
  <sub>from 2024-10-18 · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>
- `penalty_ceiling:` **Essential entities: EUR 10M or 2% of global turnover; important entities: EUR 7M or 1.4%** - Maxima Member States must provide of at least: EUR 10M or 2% of worldwide annual turnover (essential entities) and EUR 7M or 1.4% (important entities), whichever is higher, for breaches of Arts. 21 or 23. National laws may go higher. (Art. 34(4)-(5))  
  <sub>from 2024-10-18 · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>
- `admin_penalties:` **yes** (Art. 34)  
  <sub>from 2024-10-18 · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>

## S2 - Obligation spine

- **Art. 21 minimum measures (all-hazards):** risk analysis and security policies; incident handling; business continuity, backup, disaster recovery and crisis management; supply-chain security; security in acquisition, development and maintenance, including vulnerability handling and disclosure; assessing effectiveness; cyber hygiene and training; cryptography and, where appropriate, encryption; HR security, access control and asset management; MFA or continuous authentication and secured communications where appropriate (Art. 21(2)(j)). (Art. 21(2)(a)-(j))  
  <sub>from 2024-10-18 · `ARCH-SATISFIES` · `PROCEDURAL` · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>

## S3 - Overlay map (values imposed when S0 fires)

- **A7** Security-log retention mandates make NIS2 a party to conflict C2. Minimizing PI in security telemetry keeps the mandated logs out of GDPR trouble.  
  <sub>from 2024-10-18 · `ARCH-SATISFIES` when log fields are minimized and TTLs are tiered by sensitivity · suite: `taxonomy/regulatory-taxonomy--conflicts.md`, 2026-07-05</sub>
- **A8** `clock_model:` **fixed-clock** - Notify the CSIRT or competent authority without undue delay of significant incidents; notifying does not itself increase liability. Incident clocks run in parallel with GDPR's personal-data-breach clock: one event can trip both on different triggers. (Art. 23(1), (4))  
  <sub>from 2024-10-18 · `PROCEDURAL` · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>
- **A8** `authority_deadline_hours:` **24** - Early warning within 24 hours of becoming aware; incident notification within 72 hours; intermediate report on request; final report within one month of the incident notification (or progress report then, and final report a month after handling, for ongoing incidents). (Art. 23(4)(a)-(e))  
  <sub>from 2024-10-18 · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>
- **A8** `threshold:` **Significant incident** - Significant: has caused or can cause severe operational disruption or financial loss to the entity, or has affected or can affect others by causing considerable material or non-material damage. (Art. 23(3))  
  <sub>from 2024-10-18 · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>
- **A8** `threshold_kind:` **risk** - The test is harm or risk; no headcount limb decides whether a breach is notifiable. (Art. 23(3))  
  <sub>from 2024-10-18 · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>
- **A8** Would route notifications through a single EU reporting channel operated by ENISA, which forwards them to the competent authority.  
  <sub>**proposed** (nis2-amendments, not law) · [secondary](https://www.reedsmith.com/our-insights/blogs/viewpoints/102mmrn/proposed-amendments-to-nis2-recently-implemented-and-already-subject-to-change/), 2026-11-12</sub>
- **A8** `clock_start:` **awareness** - The early warning and the incident notification both count from becoming aware of the significant incident. (Art. 23(4)(a)-(b))  
  <sub>from 2024-10-18 · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>
- **A8** `stage early-warning -> authority` (trigger + **24 h**) - Early warning to the CSIRT or competent authority, saying whether the incident is suspected to be unlawful or malicious, or could have a cross-border impact. (Art. 23(4)(a))  
  <sub>from 2024-10-18 · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>
- **A8** `stage notification -> authority` (trigger + **72 h**) - Incident notification updating the early warning, with an initial assessment of severity and impact. (Art. 23(4)(b), (d))  
  <sub>from 2024-10-18 · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>
- **A8** `stage final -> authority` (notification + **672 h**) - Final report not later than one month after the incident notification. Recorded as 28 days, the shortest a month can be; an incident still running then needs a progress report instead, and the final report within one month of handling it. (Art. 23(4)(d), (e))  
  <sub>from 2024-10-18 · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>
- **A11** `standard:` **prescriptive** - The Art. 21(2) list is a mandated minimum, including MFA where appropriate, cryptography policies and supply-chain security; Implementing Regulation (EU) 2024/2690 specifies technical requirements for digital-infrastructure and digital-provider entities (not read). (Art. 21(2))  
  <sub>from 2024-10-18 · P7 · `ARCH-SATISFIES` · [primary](https://nccert.pl/files/DPE_UE_2022_2555_14_12_2022r_en.pdf), 2026-11-15</sub>

## S4 - Interactions

- **conflicts** - Conflict C2 in `regulatory-taxonomy--conflicts.md`: logging mandates vs storage limitation.
- **exempts** `eu-dora` - DORA is understood to be *lex specialis* for financial entities - the standard rule, not stated in suite sources.

## S5 - Defined lists

- `identifiers:` **energy, transport, banking, financial-market-infrastructure, health, water, digital-infrastructure, ict-service-management, public-administration, space, postal, waste, chemicals, food, manufacturing, digital-providers, research** - Annex I (high criticality): energy; transport; banking; financial market infrastructures; health; drinking water; waste water; digital infrastructure; ICT service management (B2B); public administration; space. Annex II (other critical): postal and courier; waste management; chemicals; food; manufacturing; digital providers; research. Medium-sized and larger entities by default (Art. 2(1)); essential versus important by Art. 3. (Arts. 2(1), 3; Annexes I-II)  
  <sub>from 2024-10-18 · [primary](https://www.mof.gov.cy/mof/iccs.nsf/D6FD273EF89759CEC2258948003621CA/$file/OJ_L_2022_333_FULL_EN_TXT.pdf), 2026-11-15</sub>
