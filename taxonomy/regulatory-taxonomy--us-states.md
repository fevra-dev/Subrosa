# Record: United States - state comprehensive privacy laws (Virginia model)

> **GENERATED** from `taxonomy/data/us-states.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `us-states` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-11-13 (derived: oldest instrument/watch check) |
| **Variants** | `md` Maryland Online Data Privacy Act (2025-10-01) · `ut` Utah Consumer Privacy Act (2023-12-31) · `ia` Iowa Consumer Data Protection Act (2025-01-01) · `ct` Connecticut Data Privacy Act (2023-07-01; amended 2026-07-01) · `co` Colorado Privacy Act (2023-07-01) · `fl` Florida Digital Bill of Rights (2024-07-01) · `mn` Minnesota Consumer Data Privacy Act (2025-07-31) · `nj` New Jersey Data Privacy Act (2025-01-15) · `tx` Texas Data Privacy and Security Act (2024-07-01) · `or` Oregon Consumer Privacy Act (2024-07-01) · `ky` Kentucky Consumer Data Protection Act (2026-01-01) · `ri` Rhode Island Data Transparency and Privacy Protection Act (2026-01-01) · `de` Delaware Personal Data Privacy Act (2025-01-01) · `nh` New Hampshire Expectation of Privacy Act, RSA 507-H (2025-01-01) · `ne` Nebraska Data Privacy Act (2025-01-01) · `tn` Tennessee Information Protection Act (2025-07-01) · `in` Indiana Consumer Data Protection Act (2026-01-01) · `mt` Montana Consumer Data Privacy Act (2024-10-01; amended 2025-10-01) · `ok` Oklahoma Consumer Data Privacy Act (2027-01-01) *(not yet in force)* · `la` Louisiana Data Privacy Act (2027-01-01) *(not yet in force)* · `al` Alabama Personal Data Protection Act (2027-05-01) *(not yet in force)* · `vt` Vermont Data Privacy and Online Surveillance Act (2028-01-01) *(not yet in force)* |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `va-model` | Virginia Consumer Data Protection Act and the state laws modelled on it (19 in effect besides California) | in force 2023-01-01 | 2026-11-13 ([source](https://law.lis.virginia.gov/vacode/title59.1/chapter53/)) |
| `de-2027` | Delaware 85 Del. Laws c. 463 (amends 6 Del. C. ch. 12D) | in force 2027-01-01 | 2026-11-14 ([source](https://delcode.delaware.gov/title6/c012d/index.html)) |
| `ky-acr-2026` | Kentucky 2026 Acts ch. 118 (amends KRS 367.3617: automatic content recognition data) | in force 2027-07-01 | 2026-11-13 ([source](https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=58309)) |
| `ok-2026` | Oklahoma Consumer Data Privacy Act (SB 546) | enacted 2026-03-20 · in force 2027-01-01 | 2026-11-13 ([source](https://www.oklegislature.gov/cf_pdf/2025-26%20AMENDMENTS/Amendment%20and%20Engr/SB546%20HASB%20AND%20ENGR.PDF)) |
| `al-2026` | Alabama Personal Data Protection Act (HB 351) | enacted 2026-04-17 · in force 2027-05-01 | 2026-11-13 ([source](https://www.hinshawlaw.com/en/insights/privacy-cyber-and-ai-decoded-alert/hot-topics-in-data-privacy-staying-cool-and-compliant-this-summer)) |
| `la-2026` | Louisiana Data Privacy Act (SB 386, Act 502) | enacted 2026-05-29 · in force 2027-01-01 | 2026-11-13 ([source](https://www.legis.la.gov/legis/ViewDocument.aspx?d=1480202)) |
| `vt-2026` | Vermont Data Privacy and Online Surveillance Act (S.71, Act 145) | enacted 2026-06-16 · in force 2028-01-01 | 2026-11-13 ([source](https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT145/ACT145%20As%20Enacted.pdf)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Content of the four laws enacted in 2026 (OK, LA, AL, VT), and of Kentucky and Rhode Island | Signing dates, effective dates, thresholds, cure periods and penalty ceilings recorded from secondary sources as variants ok, la, al, vt (pending until in force). Louisiana and Vermont were then read on the legislatures' sites and Alabama from a scanned enrolled copy; Oklahoma was then read from the adopted House amendment supplied by the operator. Kentucky and Rhode Island are now variants ky and ri, partly read on the official sites. | 2026-11-13 ([source](https://www.regwatch.io/blog/us-state-privacy-laws-tracker)) |

One record for the state omnibus laws other than California (which has its own record, `us-ca-ccpa`). The **base cells are the Virginia model** that most states copied; each **variant** carries only where that state departs from it. A state with no variant below follows the base closely on the typed fields.

**Roster (in effect, with effective date and whether a universal opt-out signal must be honoured):** Virginia 2023-01-01 (no) · Colorado 2023-07-01 (yes) · Connecticut 2023-07-01 (yes; major amendments 2026-07-01) · Utah 2023-12-31 (no) · Texas 2024-07-01 (yes) · Oregon 2024-07-01 (yes) · Florida 2024-07-01 (no) · Montana 2024-10-01 (yes) · Delaware 2025-01-01 (yes) · Iowa 2025-01-01 (no) · Nebraska 2025-01-01 (yes) · New Hampshire 2025-01-01 (yes) · New Jersey 2025-01-15 (yes) · Tennessee 2025-07-01 (no) · Minnesota 2025-07-31 (yes) · Maryland 2025-10-01 (yes) · Indiana, Kentucky, Rhode Island 2026-01-01. **Enacted in 2026, not yet in effect:** Oklahoma and Louisiana 2027-01-01, Alabama 2027-05-01, Vermont 2028-01-01.

**Limits of this record (2026-11-12):** built from one secondary comparison table plus general knowledge of the Virginia model, not from the statutes. Kentucky, Rhode Island and the four 2026 laws are listed but not characterized. Thresholds, exemptions and cure periods are in notes, not typed cells. Treat every base cell marked unverified as a prompt to read the statute.

## A0 - Scope & applicability

- `scope:` **Controllers doing business in the state or targeting its residents, above a volume threshold (Virginia: 100,000 consumers, or 25,000 with over 50% of revenue from data sales)** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Persons that conduct business in the Commonwealth or target its residents, above a consumer-count threshold (100,000 consumers a year is the first limb). (Va. Code § 59.1-576(A))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/title59.1/chapter53/section59.1-576/), 2026-11-13</sub>
- `extraterritorial:` **yes** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. The targeting limb reaches businesses outside the state. (Va. Code § 59.1-576(A))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/title59.1/chapter53/section59.1-576/), 2026-11-13</sub>
- [tx] `scope:` **Any business serving Texas residents that is not an SBA small business; no numeric threshold** - No consumer-count or revenue threshold. Applies to a person that conducts business in Texas or produces a product or service consumed by Texas residents, processes or sells personal data, and is not a small business as defined by the US Small Business Administration. (Tex. Bus. & Com. Code § 541.002)  
  <sub>from 2023-01-01 · [primary](https://tcss.legis.texas.gov/resources/BC/pdf/BC.541.pdf), 2026-11-13</sub>
- [tx] Read against the official chapter text. Matches the base on every other typed field: Attorney General exclusive (§ 541.151), 30-day cure (§ 541.154), up to USD 7,500 per violation (§ 541.155), no private right of action (§ 541.156); 45 days plus one 45-day extension (§ 541.052); minimisation, security, sensitive-data consent and COPPA for a known child (§ 541.101); five assessment triggers (§ 541.105); child under 13 (§ 541.001). (Tex. Bus. & Com. Code ch. 541)  
  <sub>from 2023-01-01 · [primary](https://tcss.legis.texas.gov/resources/BC/pdf/BC.541.pdf), 2026-11-13</sub>
- [ct] `scope:` **35,000 consumers, or any processing of sensitive data, or offering personal data for sale** - Thresholds lowered on 2026-07-01: 35,000 consumers (payment-only data excluded) replaces 100,000, and the 25,000-plus-revenue limb is gone. Two groups are covered regardless of volume: persons that control or process sensitive data, and persons that offer personal data for sale. (Conn. Gen. Stat. § 42-516 (as amended effective 2026-07-01))  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>
- [co] Controller duties read against a reproduction of the 2023 code: purpose specification (2), minimisation to what is adequate, relevant and reasonably necessary (3), no secondary use without consent (4), duty of care (5), consent for sensitive data and a parent's consent for a known child (7). Matches the base on those fields. (C.R.S. § 6-1-1308) `[VERIFY - Not the official publication. Rechecked on 2026-11-14 against a second reproduction dated 2026, whose history shows one later change, to subsection (7) in 2025; the wording of (2) to (4) is unchanged.]`  
  <sub>from 2023-01-01 · [secondary](https://colorado.public.law/statutes/crs_6-1-1308), 2026-11-13</sub>
- [mn] Read against the Revisor's official chapter text. Matches the base on scope thresholds (100,000 consumers, or 25,000 plus over 25% of revenue from sales; § 325M.12), sensitive-data consent and minimisation wording (§ 325M.16 subd. 2), 45 days plus 45 (§ 325M.14 subd. 4), Attorney General enforcement, USD 7,500 per violation and no private action (§ 325M.20). A known child is under 13 (§ 325M.11). (Minn. Stat. §§ 325M.11-325M.20)  
  <sub>from 2023-01-01 · [primary](https://www.revisor.mn.gov/statutes/cite/325M/pdf), 2026-11-13</sub>
- [nj] Read against the session law as enacted (P.L.2023, c.266). Matches the base on minimisation, purpose and security wording and sensitive-data consent (C.56:8-166.12), rights (C.56:8-166.10) and 45 days plus 45 (C.56:8-166.7). Scope: 100,000 consumers, or 25,000 plus any revenue or discount from selling data (C.56:8-166.5). Effective 2025-01-15. (N.J.S.A. 56:8-166.4 et seq.) `[VERIFY - The enacted text was read, not the current compilation. P.L.2026 c.25 was read on 2026-11-14; P.L.2025 c.367 was not.]`  
  <sub>from 2023-01-01 · [primary](https://pub.njleg.gov/Bills/2022/PL23/266_.HTM), 2026-11-13</sub>
- [or] Controller duties read from a reproduction showing the text operative from 2026-01-01: minimisation to what is adequate, relevant and reasonably necessary; security tied to the state's information-security statute (ORS 646A.622); consent revocable within 15 days; sensitive-data consent; an opt-out signal must be honoured. Matches the base on those fields. (ORS 646A.578)  
  <sub>from 2023-01-01 · [secondary](https://oregon.public.law/statutes/ors_646a.578), 2026-11-13</sub>
- [ia] `scope:` **100,000 consumers, or 25,000 plus over 50% of revenue from data sales** - 100,000 consumers, or 25,000 consumers plus over 50% of gross revenue from selling personal data (the base uses 25%). (Iowa Code § 715D.2(1))  
  <sub>from 2023-01-01 · [primary](https://www.legis.iowa.gov/docs/code/2026/715D.html), 2026-11-13</sub>
- [fl] `scope:` **Businesses over USD 1 billion in global revenue that also meet an advertising, smart-speaker or app-store test** - A controller must have more than USD 1 billion in global gross annual revenue and also derive at least half of it from online advertising, or run a voice-activated smart-speaker service, or run an app store with at least 250,000 applications. Most businesses are outside the Act; a separate section on selling sensitive data reaches further. (Fla. Stat. § 501.702(9))  
  <sub>from 2023-01-01 · [primary](https://m.flsenate.gov/Statutes/501.702), 2026-11-13</sub>
- [fl] Definitions read on the Senate's statute site: sensitive data matches the base list (§ 501.702(31)); consent excludes acceptance of broad terms and agreement obtained through dark patterns (§ 501.702(7)). The rights, duties and enforcement sections were read on 2026-11-14; see the A1 to A12 cells. (Fla. Stat. § 501.702)  
  <sub>from 2023-01-01 · [primary](https://m.flsenate.gov/Statutes/501.702), 2026-11-13</sub>
- [ok] `scope:` **100,000 consumers, or 25,000 plus over 50% of revenue from data sales** - A controller or processor that conducts business in Oklahoma or targets its residents and, in a calendar year, controls or processes the personal data of at least 100,000 consumers, or of at least 25,000 while deriving over 50% of gross revenue from selling personal data. Read in the House amendment the Senate adopted on 2026-03-16, from a copy the operator supplied. (SB 546 (2026), § 15(A) (75A O.S. § 314))  
  <sub>from 2027-01-01 · [primary](https://www.oklegislature.gov/cf_pdf/2025-26%20AMENDMENTS/Amendment%20and%20Engr/SB546%20HASB%20AND%20ENGR.PDF), 2026-11-13</sub>
- [al] `scope:` **25,000 consumers, or over 25% of revenue from data sales** - Persons doing business in Alabama that control or process the personal data of more than 25,000 consumers, or derive more than 25% of gross revenue from selling personal data. Exempt: a business with fewer than 500 employees, or a nonprofit with fewer than 100, that does not sell personal data. (Ala. Act 2026-552 (HB 351), §§ 3, 4(a)(7)-(8)) `[VERIFY - Read from a scanned copy of the enrolled act on a non-official host, with OCR errors; not compared with the Legislature's copy.]`  
  <sub>from 2027-05-01 · [primary](https://curepossession.com/wp-content/uploads/2026/04/Alabama-HB351-2026.pdf), 2026-11-13</sub>
- [la] `scope:` **Doing business in the state and any of: revenue over USD 25M; data of 75,000 consumers, households or devices; 50% of revenue from selling personal information** - Applies to a person that does business in the state and meets one or more of three tests: annual gross revenue over USD 25 million; buying, receiving, selling or sharing the personal information of 75,000 or more consumers, households or devices; or 50% or more of annual revenue from selling consumers' personal information. The tests are alternatives. There is no 'targets residents' limb. (La. R.S. 51:1780.2(A) (SB 386 enrolled, Act 502))  
  <sub>from 2027-01-01 · [primary](https://www.legis.la.gov/legis/ViewDocument.aspx?d=1480202), 2026-11-13</sub>
- [vt] `scope:` **35,000 consumers, or sensitive data of 3,000, or offering for sale the data of 3,000** - Measured on the preceding year: personal data of 35,000 consumers, or sensitive data of 3,000, or offering for sale the data of 3,000. The consumer health data provisions carry no threshold. (9 V.S.A. § 2415b(a)-(b) (2026 Act 145))  
  <sub>from 2028-01-01 · [primary](https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT145/ACT145%20As%20Enacted.pdf), 2026-11-13</sub>
- [ky] Controller duties read on the Legislature's site: minimisation to what is adequate, relevant and reasonably necessary, purpose limitation, security, non-discrimination, consent for sensitive data and COPPA for a known child. Matches the base. In force since 2026-01-01. (KRS 367.3617(1))  
  <sub>from 2023-01-01 · [primary](https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=55839), 2026-11-13</sub>
- [ri] `scope:` **35,000 customers, or 10,000 plus over 20% of revenue from data sales** - For-profit entities doing business in or targeting Rhode Island that in the preceding year handled data of 35,000 customers (payment-only data excluded), or 10,000 customers with over 20% of revenue from selling personal data. (R.I. Gen. Laws § 6-48.1-4(a))  
  <sub>from 2023-01-01 · [primary](https://webserver.rilegislature.gov/Statutes/TITLE6/6-48.1/6-48.1-4.htm), 2026-11-13</sub>
- [ky] `scope:` **100,000 consumers, or 25,000 plus over 50% of revenue from data sales** - Persons that conduct business in Kentucky or target its residents and, in a calendar year, control or process the personal data of at least 100,000 consumers, or of at least 25,000 while deriving over 50% of gross revenue from selling personal data. Same as the base. (KRS 367.3613(1))  
  <sub>from 2023-01-01 · [primary](https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=56648), 2026-11-14</sub>
- [de] `scope:` **35,000 consumers, or 10,000 plus over 20% of revenue from data sales; nonprofits covered** - Persons doing business in Delaware or targeting its residents that in the preceding year handled the personal data of 35,000 consumers (payment-only data excluded), or of 10,000 while deriving over 20% of gross revenue from selling personal data. There is no general nonprofit exemption; only nonprofits dedicated to preventing insurance crime are excluded. (6 Del. C. § 12D-103)  
  <sub>from 2023-01-01 until 2027-01-01 · [primary](https://delcode.delaware.gov/title6/c012d/index.html), 2026-11-14</sub>
- [de] Read on the official Delaware Code site. Matches the base on rights (plus a list of the categories of third parties data went to), 45 days plus 45, appeals in 60 days, minimisation to what is adequate, relevant and reasonably necessary, sensitive-data consent, and assessments for heightened-risk processing (for controllers of 100,000 consumers, from 2025-07-01). Sensitive data adds pregnancy, sex life, transgender or nonbinary status and citizenship or immigration status. Consent is needed to sell, or target ads with, the data of a consumer known to be 13 to 17. An opt-out preference signal must be honoured from 2026-01-01. In force since 2025-01-01. (6 Del. C. §§ 12D-102 to 12D-108)  
  <sub>from 2023-01-01 · [primary](https://delcode.delaware.gov/title6/c012d/index.html), 2026-11-14</sub>
- [de] `scope:` **10,000 consumers, or 5,000 plus over 20% of revenue from data sales; also third parties that acquire personal data from a controller** - From 2027-01-01 the thresholds drop to 10,000 consumers, or 5,000 with over 20% of revenue from selling personal data, and a third limb covers third parties that acquire personal data from a controller. Further exemptions are added for insurers, banks and some registered securities professionals. (6 Del. C. § 12D-103 (effective 2027-01-01))  
  <sub>from 2027-01-01 · [primary](https://delcode.delaware.gov/title6/c012d/index.html), 2026-11-14</sub>
- [de] From 2027-01-01: sensitive data adds neural data, financial account and log-in credentials, government ID numbers and inferences revealing a sensitive category; minimisation becomes 'reasonably necessary and proportional'; consumers may ask for the specific third parties data went to; assessments apply from 50,000 consumers and cover profiling for significant automated decisions. (6 Del. C. §§ 12D-102, 12D-104, 12D-106, 12D-108 (effective 2027-01-01))  
  <sub>from 2027-01-01 · [primary](https://delcode.delaware.gov/title6/c012d/index.html), 2026-11-14</sub>
- [nh] `scope:` **35,000 consumers, or 10,000 plus over 25% of revenue from data sales** - Persons conducting business in New Hampshire or targeting its residents that in a one-year period controlled or processed the personal data of 35,000 unique consumers (payment-only data excluded), or of 10,000 while deriving over 25% of gross revenue from selling personal data. (RSA 507-H:2)  
  <sub>from 2023-01-01 · [primary](https://gc.nh.gov/rsa/html/LII/507-H/507-H-mrg.htm), 2026-11-14</sub>
- [nh] Read on the General Court's site. Matches the base on rights, 45 days plus 45, minimisation to what is adequate, relevant and reasonably necessary, sensitive-data consent and COPPA for a known child, and assessments for heightened-risk processing (activities after 2024-07-01). An opt-out preference signal must be honoured from 2025-01-01. In force since 2025-01-01. (RSA 507-H:1, :4, :6, :8)  
  <sub>from 2023-01-01 · [primary](https://gc.nh.gov/rsa/html/LII/507-H/507-H-mrg.htm), 2026-11-14</sub>
- [ne] `scope:` **Any business serving Nebraska residents that is not a small business under the federal Small Business Act; no numeric threshold** - Applies to a person that conducts business in Nebraska or produces products or services consumed by its residents, processes or sells personal data, and is not a small business as defined under the federal Small Business Act. A small business must still get prior consent before selling sensitive data. (Neb. Rev. Stat. §§ 87-1103, 87-1118 (LB 1074 §§ 3, 18))  
  <sub>from 2023-01-01 · [primary](https://nebraskalegislature.gov/FloorDocs/108/PDF/Slip/LB1074.pdf), 2026-11-14</sub>
- [ne] Read in the slip law (LB 1074, 2024). Matches the base on rights, 45 days plus one 45-day extension, minimisation to what is adequate, relevant and reasonably necessary, sensitive-data consent and COPPA for a known child, and assessments for heightened-risk processing. A child is under 13. In force since 2025-01-01. (Neb. Rev. Stat. §§ 87-1102, 87-1107, 87-1108, 87-1112, 87-1116)  
  <sub>from 2023-01-01 · [primary](https://nebraskalegislature.gov/FloorDocs/108/PDF/Slip/LB1074.pdf), 2026-11-14</sub>
- [tn] `scope:` **Revenue over USD 25M and either 175,000 consumers, or 25,000 plus over 50% of revenue from data sales** - Persons doing business in Tennessee or targeting its residents that exceed USD 25 million in revenue and, in a calendar year, control or process the personal information of 175,000 consumers, or of 25,000 while deriving over 50% of gross revenue from selling personal information. (Tenn. Code Ann. § 47-18-3202) `[VERIFY - Read in a scanned copy of the signed Public Chapter 408 on LegiScan; the Secretary of State's copy could not be fetched and the codified Tennessee Code was not compared.]`  
  <sub>from 2023-01-01 · [primary](https://legiscan.com/TN/text/SB0073/id/2817209/Tennessee-2023-SB0073-Chaptered.pdf), 2026-11-14</sub>
- [tn] Matches the base on rights (free twice a year), 45 days plus 45, minimisation to what is adequate, relevant and reasonably necessary, sensitive-data consent and COPPA for a known child, and assessments for heightened-risk processing (activities from 2024-07-01). A child is under 13. In force since 2025-07-01. (Tenn. Code Ann. §§ 47-18-3201, 47-18-3203, 47-18-3204, 47-18-3206) `[VERIFY - Read in a scanned copy of the signed Public Chapter 408 on LegiScan; the Secretary of State's copy could not be fetched and the codified Tennessee Code was not compared.]`  
  <sub>from 2023-01-01 · [primary](https://legiscan.com/TN/text/SB0073/id/2817209/Tennessee-2023-SB0073-Chaptered.pdf), 2026-11-14</sub>
- [in] `scope:` **100,000 consumers, or 25,000 plus over 50% of revenue from data sales** - Persons doing business in Indiana or targeting its residents that in a calendar year control or process the personal data of 100,000 Indiana consumers, or of 25,000 while deriving over 50% of gross revenue from selling personal data. Nonprofits are exempt. Same as the base. (IC 24-15-1-1) `[VERIFY - Read in the Senate Enrolled Act as hosted by a law firm; the Indiana General Assembly's copy could not be fetched and the codified text was not compared.]`  
  <sub>from 2023-01-01 · [primary](https://www.troutman.com/images/content/3/3/337710/Indiana-SB-5-2023.05.01.pdf), 2026-11-14</sub>
- [in] Matches the base on 45 days plus 45, appeals in 60 days, minimisation to what is adequate, relevant and reasonably necessary, sensitive-data consent and COPPA for a known child, and assessments for heightened-risk processing (activities after 2025-12-31). One difference: the controller may meet an access request with a copy or a representative summary, at most once in 12 months. A child is under 13. In force since 2026-01-01. (IC 24-15-2, 24-15-3, 24-15-4-1, 24-15-6) `[VERIFY - Read in the Senate Enrolled Act as hosted by a law firm; the Indiana General Assembly's copy could not be fetched and the codified text was not compared.]`  
  <sub>from 2023-01-01 · [primary](https://www.troutman.com/images/content/3/3/337710/Indiana-SB-5-2023.05.01.pdf), 2026-11-14</sub>
- [mt] `scope:` **25,000 consumers, or 15,000 plus over 25% of revenue from data sales; minors' rules apply regardless** - Persons conducting business in Montana or targeting its residents that control or process the personal data of 25,000 consumers (payment-only data excluded), or of 15,000 while deriving over 25% of gross revenue from selling personal data. The rules for minors apply to any such person regardless of the thresholds. There is no general nonprofit exemption. Thresholds as amended from 2025-10-01 (formerly 50,000 and 25,000). (Mont. Code Ann. § 30-14-2803, as amended by 2025 Mont. Laws ch. 567 (SB 297))  
  <sub>from 2023-01-01 · [primary](https://archive.legmt.gov/content/Sessions/69th/Contractor_index/CH0567.pdf), 2026-11-14</sub>
- [mt] Read in the enrolled SB 297 (2025 Mont. Laws ch. 567). Matches the base on rights (free once a year), 45 days plus 45, appeals in 60 days, minimisation to what is adequate, relevant and reasonably necessary, sensitive-data consent and COPPA for a known child. In force since 2024-10-01; amended from 2025-10-01. (Mont. Code Ann. §§ 30-14-2808, 30-14-2812)  
  <sub>from 2023-01-01 · [primary](https://archive.legmt.gov/content/Sessions/69th/Contractor_index/CH0567.pdf), 2026-11-14</sub>

## A1 - Enforcement

- `authority:` **State attorney general (exclusively, in most states)** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. The Attorney General has exclusive enforcement authority. (Va. Code § 59.1-584(A))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-584/), 2026-11-13</sub>
- `penalty_ceiling:` **Civil penalties per violation set by each state (Virginia: up to USD 7,500)** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Up to USD 7,500 per violation, after a 30-day cure period. (Va. Code § 59.1-584(B)-(C))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-584/), 2026-11-13</sub>
- `private_right_of_action:` **no** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. The chapter creates no private right of action and cannot ground one under another law. (Va. Code § 59.1-584(E))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-584/), 2026-11-13</sub>
- [ct] Attorney General only. A violation is an unfair trade practice under the state consumer-protection statute. The mandatory 60-day cure ended 2024-12-31; since then the Attorney General decides whether to offer one. No private right of action. (Conn. Gen. Stat. § 42-525) `[VERIFY - § 42-525 is not among the sections the 2026 Supplement amends, so the version read stands as of 2026-01-01; acts of the 2026 session were not checked.]`  
  <sub>from 2023-01-01 · [primary](https://prdext2.cga.ct.gov/current/pub/chap_743jj.htm), 2026-11-13</sub>
- [mn] The 30-day warning-letter cure period expired on 2026-01-31; the Attorney General may now sue without one. (Minn. Stat. § 325M.20(a))  
  <sub>from 2023-01-01 · [primary](https://www.revisor.mn.gov/statutes/cite/325M/pdf), 2026-11-13</sub>
- [nj] Attorney General exclusively; a violation is an unlawful practice under the Consumer Fraud Act; no private right of action. The 30-day cure applied only for the first 18 months and has lapsed. The Division of Consumer Affairs has rulemaking power. (N.J.S.A. 56:8-166.17 to 56:8-166.19)  
  <sub>from 2023-01-01 · [primary](https://pub.njleg.gov/Bills/2022/PL23/266_.HTM), 2026-11-13</sub>
- [ia] Attorney General exclusively; a 90-day cure period with no sunset; up to USD 7,500 per violation; no private right of action. (Iowa Code § 715D.8)  
  <sub>from 2023-01-01 · [primary](https://www.legis.iowa.gov/docs/code/2026/715D.html), 2026-11-13</sub>
- [ut] Attorney General exclusively, and only on referral from the Division of Consumer Protection; 30-day cure; up to USD 7,500 per violation plus the consumer's actual damages, recovered by the Attorney General. (Utah Code § 13-61-402)  
  <sub>from 2023-01-01 · [primary](https://le.utah.gov/xcode/Title13/Chapter61/C13-61-S402_2022050420231231.pdf), 2026-11-13</sub>
- [ok] `penalty_ceiling:` **USD 7,500 per violation** - Attorney General only. Written notice at least 30 days before an action; no action if the violation is cured and a written statement given. After that, up to USD 7,500 per violation, plus fees. The cure step has no end date. No private right of action. (SB 546 (2026), §§ 13-14 (75A O.S. §§ 312-313))  
  <sub>from 2027-01-01 · [primary](https://www.oklegislature.gov/cf_pdf/2025-26%20AMENDMENTS/Amendment%20and%20Engr/SB546%20HASB%20AND%20ENGR.PDF), 2026-11-13</sub>
- [al] `penalty_ceiling:` **USD 15,000 per violation** - Attorney General only. After a notice of violation the controller has 45 days to cure; a court may then assess up to USD 15,000 per violation. No private right of action appears. (Ala. Act 2026-552, § 11) `[VERIFY - Read from a scanned copy of the enrolled act on a non-official host, with OCR errors; not compared with the Legislature's copy.]`  
  <sub>from 2027-05-01 · [primary](https://curepossession.com/wp-content/uploads/2026/04/Alabama-HB351-2026.pdf), 2026-11-13</sub>
- [la] Attorney General. A violation is an unfair or deceptive trade practice under R.S. 51:1401 ff., with the private rights of action of R.S. 51:1409 and 1409.1 excluded. The chapter states no penalty amount of its own. A 30-day notice-and-cure step applies only from 2027-01-01 to 2027-07-31. (La. R.S. 51:1780.5) `[VERIFY - The penalty amounts sit in the unfair trade practices law, which was not read.]`  
  <sub>from 2027-01-01 · [primary](https://www.legis.la.gov/legis/ViewDocument.aspx?d=1480202), 2026-11-13</sub>
- [vt] `penalty_ceiling:` **USD 10,000 per violation** - The act sets no amount; a violation is a violation of the Consumer Protection Act, enforced by the Attorney General under 9 V.S.A. ch. 63, subch. 1. (9 V.S.A. § 2415j(a)) `[VERIFY - The amount comes from one low-authority summary; Act 145 was read and states none. Chapter 63 was not read.]`  
  <sub>from 2028-01-01 · [secondary](https://www.osano.com/articles/data-privacy-laws), 2026-11-13</sub>
- [ky] Rights, response times, assessments and enforcement were read on the Legislature's site on 2026-11-14; see the A1, A6 and A12 cells. (KRS 367.3615, 367.3621, 367.3627)  
  <sub>from 2023-01-01 · [primary](https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=55844), 2026-11-14</sub>
- [ri] `penalty_ceiling:` **USD 100 to 500 per intentional disclosure, plus deceptive-trade-practice remedies** - A violation is a deceptive trade practice. Intentional disclosure in violation of the chapter, or to an entity formed to evade it, carries USD 100 to 500 per disclosure. Attorney General only; no private right of action; no cure period appears in the section. (R.I. Gen. Laws § 6-48.1-8)  
  <sub>from 2023-01-01 · [primary](https://webserver.rilegislature.gov/Statutes/TITLE6/6-48.1/6-48.1-8.htm), 2026-11-13</sub>
- [vt] Attorney General only; the act gives no basis for a private action. Where cure is possible, a 60-day cure after notice runs from 2028-01-01 to 2029-06-30. (9 V.S.A. § 2415j(a); 2026 Act 145, Secs. 2-3)  
  <sub>from 2028-01-01 · [primary](https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT145/ACT145%20As%20Enacted.pdf), 2026-11-13</sub>
- [ky] `penalty_ceiling:` **USD 7,500 per violation** - Attorney General has exclusive authority. Thirty days' written notice; no action for damages if the violation is cured and a written statement given. After that, up to USD 7,500 for each continued violation, plus expenses. The cure step has no end date. No private right of action. (KRS 367.3627)  
  <sub>from 2023-01-01 · [primary](https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=55844), 2026-11-14</sub>
- [fl] `penalty_ceiling:` **USD 50,000 per violation, tripled in listed cases** - Department of Legal Affairs only, as an unfair and deceptive trade practice. Up to USD 50,000 per violation, which may be tripled for violations involving a known child, failure to delete or correct, or continued sale after an opt-out. The Department may grant a 45-day cure at its discretion, never for child-related violations. No private cause of action. (Fla. Stat. § 501.72 (2025))  
  <sub>from 2023-01-01 · [primary](https://www.flsenate.gov/Laws/Statutes/2025/501.72), 2026-11-14</sub>
- [de] `penalty_ceiling:` **USD 10,000 per wilful violation** - The Department of Justice enforces alone. A violation is an unlawful practice under the Consumer Fraud Act (§ 2513), carrying a civil penalty of up to USD 10,000 for each wilful violation (§ 2522(b)). The mandatory 60-day cure ran through 2025-12-31; since then the Department decides whether to offer one. No private right of action. (6 Del. C. §§ 12D-111, 2522(b))  
  <sub>from 2023-01-01 · [primary](https://delcode.delaware.gov/title6/c012d/index.html), 2026-11-14</sub>
- [nh] `penalty_ceiling:` **USD 10,000 per violation** - The Attorney General enforces alone. A violation is an unfair or deceptive act under RSA 358-A:2, for which a court may award the state up to USD 10,000 per violation (RSA 358-A:4, III(b)). The mandatory 60-day cure ran through 2025-12-31; from 2026 the Attorney General decides whether to offer one, weighing listed factors. No private right of action. (RSA 507-H:11; RSA 358-A:4, III(b))  
  <sub>from 2023-01-01 · [primary](https://gc.nh.gov/rsa/html/LII/507-H/507-H-mrg.htm), 2026-11-14</sub>
- [ne] `penalty_ceiling:` **USD 7,500 per violation** - The Attorney General enforces alone. Written notice at least 30 days before an action; no action if the violation is cured and a written statement given. After that, up to USD 7,500 per violation, plus fees. No private right of action. (Neb. Rev. Stat. §§ 87-1119, 87-1122, 87-1124, 87-1125)  
  <sub>from 2023-01-01 · [primary](https://nebraskalegislature.gov/FloorDocs/108/PDF/Slip/LB1074.pdf), 2026-11-14</sub>
- [tn] `penalty_ceiling:` **USD 7,500 per violation, trebled for wilful or knowing violations** - The Attorney General and Reporter enforces alone. Sixty days' written notice; no action if the violation is cured and an express written statement given; no end date is stated. After that, up to USD 7,500 per violation, and the court may award treble damages for a wilful or knowing violation. A written privacy program reasonably conforming to the NIST Privacy Framework is an affirmative defence. No private right of action, including class actions. (Tenn. Code Ann. §§ 47-18-3212, 47-18-3213) `[VERIFY - Read in a scanned copy of the signed Public Chapter 408 on LegiScan; the Secretary of State's copy could not be fetched and the codified Tennessee Code was not compared.]`  
  <sub>from 2023-01-01 · [primary](https://legiscan.com/TN/text/SB0073/id/2817209/Tennessee-2023-SB0073-Chaptered.pdf), 2026-11-14</sub>
- [in] `penalty_ceiling:` **USD 7,500 per violation** - The Attorney General enforces alone. Thirty days' written notice; no action if the violation is cured and a written statement given; no end date is stated. After that, up to USD 7,500 per violation, plus an injunction and fees. No private right of action. (IC 24-15-10) `[VERIFY - Read in the Senate Enrolled Act as hosted by a law firm; the Indiana General Assembly's copy could not be fetched and the codified text was not compared.]`  
  <sub>from 2023-01-01 · [primary](https://www.troutman.com/images/content/3/3/337710/Indiana-SB-5-2023.05.01.pdf), 2026-11-14</sub>
- [mt] `penalty_ceiling:` **USD 7,500 per violation** - The Attorney General enforces alone. Up to USD 7,500 per violation, plus fees and investigative costs. No private right of action. (Mont. Code Ann. § 30-14-2817, as amended by 2025 Mont. Laws ch. 567 (SB 297)) `[VERIFY - Whether SB 297 ended the 60-day cure on 2025-10-01 (as law-firm summaries report) or kept it (the Act also repeals the 2023 sunset of the cure) could not be settled from the enrolled text as extracted, which loses strikethrough.]`  
  <sub>from 2023-01-01 · [primary](https://archive.legmt.gov/content/Sessions/69th/Contractor_index/CH0567.pdf), 2026-11-14</sub>

## A2 - Lawful basis & consent model

- `basis_model:` **notice-and-optout**  
  <sub>from 2023-01-01 · `PROCEDURAL` · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- `default_posture:` **opt-out** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Opt out of targeted advertising, sale, and profiling with legal or similarly significant effects. (Va. Code § 59.1-577(A)(5))  
  <sub>from 2023-01-01 · `ARCH-SATISFIES` when the opt-out signal is honoured by a technical control · [primary](https://law.lis.virginia.gov/vacode/59.1-577), 2026-11-13</sub>
- `sensitive_consent:` **opt-in-explicit** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. No processing of sensitive data without consent; a known child's data follows COPPA. (Va. Code § 59.1-578(A)(5))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-578), 2026-11-13</sub>
- [ut] `sensitive_consent:` **opt-out** - Clear notice and an opportunity to opt out before processing sensitive data; a known child's data follows COPPA. Read on the Legislature's code site. (Utah Code § 13-61-302(3))  
  <sub>from 2023-01-01 · [primary](https://le.utah.gov/xcode/Title13/Chapter61/C13-61-S302_2022050420231231.html), 2026-11-14</sub>
- [ia] `sensitive_consent:` **opt-out** - Clear notice and an opportunity to opt out before processing sensitive data; opt-in consent is not required. A known child's sensitive data follows COPPA. (Iowa Code § 715D.4(2))  
  <sub>from 2023-01-01 · [primary](https://www.legis.iowa.gov/docs/code/2026/715D.html), 2026-11-13</sub>
- [md] Sensitive data may be collected, processed or shared only where strictly necessary for the requested product or service; consent does not widen that. Selling sensitive data is prohibited with no exception. Consent must be as easy to revoke as to give, and processing stops within 30 days of revocation. (Md. Code, Com. Law § 14-4707(a)(1)-(2), (b)(1)(iii), (b)(2))  
  <sub>from 2023-01-01 · [primary](https://mgaleg.maryland.gov/2026RS/Statute_Web/gcl/14-4707.pdf), 2026-11-13</sub>
- [tx] A small business exempt from the chapter still may not sell sensitive personal data without the consumer's prior consent; the chapter's civil penalty applies. A controller that sells sensitive or biometric data must post a specific notice saying so. (Tex. Bus. & Com. Code §§ 541.107, 541.102(b)-(c))  
  <sub>from 2023-01-01 · [primary](https://tcss.legis.texas.gov/resources/BC/pdf/BC.541.pdf), 2026-11-13</sub>
- [ct] Selling sensitive data without consent is prohibited from 2026-07-01. Privacy notices must disclose use of personal data to train large language models. (Conn. Gen. Stat. § 42-520 (as amended effective 2026-07-01)) `[VERIFY - The amended wording on processing sensitive data ties it to reasonable necessity as well as consent; the exact consent rule was not resolved from the text read.]`  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>
- [mn] A small business outside the Act still may not sell a consumer's sensitive data without prior consent. Consent revocation must be honoured within 15 days. (Minn. Stat. §§ 325M.17, 325M.16 subd. 2(e))  
  <sub>from 2023-01-01 · [primary](https://www.revisor.mn.gov/statutes/cite/325M/pdf), 2026-11-13</sub>
- [nj] Since 2026-06-30 a controller may not sell sensitive data. The ban has no consent exception and binds every person or entity regardless of how many consumers' data it handles, so it reaches businesses below the act's thresholds. Data brokers and data collectors may not sell or license sensitive data either, subject to listed sector exemptions. USD 50,000 per record. Broker registration starts 270 days after enactment. Consent must be as easy to revoke as to give, with processing stopped within 15 days. (P.L.2026, c.25, §§ 1-5, 8 (amending C.56:8-166.12))  
  <sub>from 2023-01-01 · [primary](https://pub.njleg.gov/Bills/2026/AL26/25_.HTM), 2026-11-14</sub>
- [la] Sensitive data may not be processed without the consumer's consent. A person covered by the 50%-of-revenue test also needs prior consent to sell sensitive data, and a controller selling sensitive or biometric data must post a set notice. (La. R.S. 51:1780.4(A)(2)(d), (B)(2)-(3), (P)(1))  
  <sub>from 2027-01-01 · [primary](https://www.legis.la.gov/legis/ViewDocument.aspx?d=1480202), 2026-11-13</sub>
- [or] Sale of precise geolocation data (within 1,750 feet) is prohibited outright, with no consent exception. (ORS 646A.578(2)(d)(B), as amended by HB 2008 (2025), enrolled)  
  <sub>from 2023-01-01 · [primary](https://apps.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/HB2008), 2026-11-13</sub>
- [ky] From 2027-07-01 a controller may not collect automatic content recognition data without the consumer's consent. (KRS 367.3617(1)(f), as amended by 2026 Ky. Acts ch. 118)  
  <sub>from 2027-07-01 · [primary](https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=58309), 2026-11-13</sub>
- [vt] Sensitive data needs consent and must be reasonably necessary to the purpose of collection; selling it also needs consent. Consent excludes acceptance of broad terms and agreement obtained through dark patterns. Revocation must be as easy as consent, with processing stopped within 15 days. (9 V.S.A. §§ 2415a(b)(7), 2415e(a)(4), (a)(6))  
  <sub>from 2028-01-01 · [primary](https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT145/ACT145%20As%20Enacted.pdf), 2026-11-13</sub>
- [ok] Sensitive data needs the consumer's consent; a known child's sensitive data follows COPPA. 'Sale' covers exchange for monetary consideration only. (SB 546 (2026), §§ 1(28), 7(B)(4))  
  <sub>from 2027-01-01 · [primary](https://www.oklegislature.gov/cf_pdf/2025-26%20AMENDMENTS/Amendment%20and%20Engr/SB546%20HASB%20AND%20ENGR.PDF), 2026-11-13</sub>
- [fl] Sensitive data needs consent; for a known child aged 13 to 17 the child's own affirmative authorisation, and under 13 COPPA compliance. Selling sensitive data needs consent, and a controller that sells sensitive or biometric data must post a set notice. (Fla. Stat. §§ 501.71(2)(d), 501.711(2)-(3), 501.715(1)) `[VERIFY - Read in the session law as enacted (ch. 2023-201); later amendments to this section were not checked.]`  
  <sub>from 2023-01-01 · [primary](https://laws.flrules.org/2023/201), 2026-11-14</sub>

## A3 - Collection limitation

- `test_type:` **necessity** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Collection limited to what is adequate, relevant and reasonably necessary for the disclosed purposes. (Va. Code § 59.1-578(A)(1))  
  <sub>from 2023-01-01 · P1 · `ARCH-DISSOLVES` · [primary](https://law.lis.virginia.gov/vacode/59.1-578), 2026-11-13</sub>
- [md] `test_type:` **proportionality+necessity** - Collection limited to what is reasonably necessary and proportionate to provide or maintain a specific product or service the consumer requested. Sensitive data has the stricter rule: only where strictly necessary for that product or service. (Md. Code, Com. Law § 14-4707(b)(1)(i), (a)(1))  
  <sub>from 2023-01-01 · [primary](https://mgaleg.maryland.gov/2026RS/Statute_Web/gcl/14-4707.pdf), 2026-11-13</sub>
- [ct] `test_type:` **proportionality+necessity** - The standard changed on 2026-07-01 from 'adequate, relevant and reasonably necessary' to 'reasonably necessary and proportionate'. (Conn. Gen. Stat. § 42-520(a)(1) (as amended effective 2026-07-01))  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>
- [ri] `test_type:` **none** - No general data-minimisation duty in the sections read; necessity limits apply only to processing under § 6-48.1-7's permitted purposes. (R.I. Gen. Laws §§ 6-48.1-4 to 6-48.1-8) `[VERIFY - § 6-48.1-3 (information sharing practices) was not read; it is a notice section, but a duty could sit there.]`  
  <sub>from 2023-01-01 · [primary](https://webserver.rilegislature.gov/Statutes/TITLE6/6-48.1/6-48.1-7.htm), 2026-11-13</sub>
- [ut] `test_type:` **none** - Despite its heading, the section sets no data-minimisation duty: it covers the privacy notice, security, sensitive data, non-discrimination and waivers only. (Utah Code § 13-61-302)  
  <sub>from 2023-01-01 · [primary](https://le.utah.gov/xcode/Title13/Chapter61/C13-61-S302_2022050420231231.html), 2026-11-14</sub>
- [ia] `test_type:` **none** - The chapter has no general data-minimisation duty. Necessity limits appear only for data processed under the exemptions in § 715D.7. (Iowa Code § 715D.4)  
  <sub>from 2023-01-01 · [primary](https://www.legis.iowa.gov/docs/code/2026/715D.html), 2026-11-13</sub>
- [ri] Sections 6-48.1-4 to 6-48.1-8 were read. None sets a general data-minimisation or purpose-limitation duty. The only necessity and proportionality wording, § 6-48.1-7(s), covers data processed under that section's permitted purposes. (R.I. Gen. Laws §§ 6-48.1-4 to 6-48.1-8)  
  <sub>from 2023-01-01 · [primary](https://webserver.rilegislature.gov/Statutes/TITLE6/6-48.1/6-48.1-7.htm), 2026-11-13</sub>
- [la] Collection is limited to what is adequate, relevant and reasonably necessary for the disclosed purposes. Matches the base. (La. R.S. 51:1780.4(A)(1)(a))  
  <sub>from 2027-01-01 · [primary](https://www.legis.la.gov/legis/ViewDocument.aspx?d=1480202), 2026-11-13</sub>
- [vt] `test_type:` **proportionality+necessity** - Collection is limited to what is reasonably necessary and proportionate to the disclosed purposes. No 'strictly necessary' tier. (9 V.S.A. § 2415e(a)(1))  
  <sub>from 2028-01-01 · [primary](https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT145/ACT145%20As%20Enacted.pdf), 2026-11-13</sub>
- [al] Collection is limited to what is adequate, relevant and reasonably necessary. Matches the base. (Ala. Act 2026-552, § 7(a)(1)) `[VERIFY - Read from a scanned copy of the enrolled act on a non-official host, with OCR errors; not compared with the Legislature's copy.]`  
  <sub>from 2027-05-01 · [primary](https://curepossession.com/wp-content/uploads/2026/04/Alabama-HB351-2026.pdf), 2026-11-13</sub>
- [ok] Collection is limited to what is adequate, relevant and reasonably necessary for the disclosed purposes. Matches the base. (SB 546 (2026), § 7(A)(1) (75A O.S. § 306))  
  <sub>from 2027-01-01 · [primary](https://www.oklegislature.gov/cf_pdf/2025-26%20AMENDMENTS/Amendment%20and%20Engr/SB546%20HASB%20AND%20ENGR.PDF), 2026-11-13</sub>
- [fl] Collection is limited to what is adequate, relevant and reasonably necessary for the disclosed purposes; no incompatible further processing without consent. Matches the base. (Fla. Stat. § 501.71(1)(a), (2)(a)) `[VERIFY - Read in the session law as enacted (ch. 2023-201); later amendments to this section were not checked.]`  
  <sub>from 2023-01-01 · [primary](https://laws.flrules.org/2023/201), 2026-11-14</sub>

## A4 - Purpose limitation

- `purpose_binding:` **No processing for purposes incompatible with those disclosed without consent** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. No processing for purposes neither reasonably necessary to nor compatible with the disclosed purposes without consent. (Va. Code § 59.1-578(A)(2))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-578), 2026-11-13</sub>
- [ri] `purpose_binding:` **none** - No general purpose-limitation duty in the sections read. (R.I. Gen. Laws §§ 6-48.1-4 to 6-48.1-8) `[VERIFY - § 6-48.1-3 (information sharing practices) was not read; it is a notice section, but a duty could sit there.]`  
  <sub>from 2023-01-01 · [primary](https://webserver.rilegislature.gov/Statutes/TITLE6/6-48.1/6-48.1-7.htm), 2026-11-13</sub>
- [ut] `purpose_binding:` **none** - The section requires purposes to be disclosed in the notice but sets no purpose-limitation or secondary-use duty. (Utah Code § 13-61-302)  
  <sub>from 2023-01-01 · [primary](https://le.utah.gov/xcode/Title13/Chapter61/C13-61-S302_2022050420231231.html), 2026-11-14</sub>
- [ia] `purpose_binding:` **none** - The chapter has no general purpose-limitation duty. (Iowa Code § 715D.4)  
  <sub>from 2023-01-01 · [primary](https://www.legis.iowa.gov/docs/code/2026/715D.html), 2026-11-13</sub>

## A5 - Sensitive categories

- `sensitive_model:` **prohibitive-list** - Consent-escalation form.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- `categories:` **racial-ethnic-origin, religious-beliefs, health, sexual-orientation, genetic, biometric, precise-geolocation** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Also covers citizenship or immigration status and personal data collected from a known child; neither has a slug in the controlled vocabulary. (Va. Code § 59.1-575)  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-575), 2026-11-13</sub>
- [nj] `categories:` **racial-ethnic-origin, religious-beliefs, health, sexual-orientation, gender-identity, genetic, biometric, precise-geolocation, financial-account-credentials** - Adds financial account information and transgender or non-binary status to the base list. Also covers sex life, citizenship or immigration status and a known child's data, which have no vocabulary slug. (N.J.S.A. 56:8-166.4)  
  <sub>from 2023-01-01 · [primary](https://pub.njleg.gov/Bills/2022/PL23/266_.HTM), 2026-11-13</sub>
- [ct] `categories:` **racial-ethnic-origin, religious-beliefs, health, disability, sexual-orientation, gender-identity, genetic, biometric, precise-geolocation, crime-victim-status, financial-account-credentials, government-id-numbers** - Amended list. Also covers sex life, citizenship or immigration status, consumer health data, a known child's data, and neural data; none has a vocabulary slug. (Conn. Gen. Stat. § 42-515 (as amended effective 2026-07-01))  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>
- [la] Sensitive data: racial or ethnic origin, religious beliefs, mental or physical health diagnosis, sexuality, citizenship or immigration status, genetic or biometric data used to identify, a known child's data, precise geolocation. The vocabulary has no slug for citizenship or immigration status or for a known child's data, so the base list stands. (La. R.S. 51:1780.1(29))  
  <sub>from 2027-01-01 · [primary](https://www.legis.la.gov/legis/ViewDocument.aspx?d=1480202), 2026-11-13</sub>
- [vt] `categories:` **racial-ethnic-origin, religious-beliefs, health, disability, sexual-orientation, gender-identity, genetic, biometric, precise-geolocation, financial-account-credentials, government-id-numbers** - Also covers sex life, citizenship or immigration status, consumer health data, neural data and a child's data, for which the vocabulary has no slug. (9 V.S.A. § 2415a(b)(47))  
  <sub>from 2028-01-01 · [primary](https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT145/ACT145%20As%20Enacted.pdf), 2026-11-13</sub>
- [ok] Sensitive data: racial or ethnic origin, religious beliefs, mental or physical health diagnosis, sexual orientation, citizenship or immigration status, genetic or biometric data used to identify, a known child's data, precise geolocation. Matches the base list apart from the two categories the vocabulary has no slug for. (SB 546 (2026), § 1(29))  
  <sub>from 2027-01-01 · [primary](https://www.oklegislature.gov/cf_pdf/2025-26%20AMENDMENTS/Amendment%20and%20Engr/SB546%20HASB%20AND%20ENGR.PDF), 2026-11-13</sub>

## A6 - Data-subject rights

- `rights:` **access, rectification, erasure, portability, opt-out-of-sale, adm** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Access, correction, deletion, portability, and opt-out of targeted advertising, sale and significant-effect profiling. `adm` stands for the profiling opt-out; the targeted-advertising opt-out has no slug. (Va. Code § 59.1-577(A))  
  <sub>from 2023-01-01 · `PROCEDURAL` · [primary](https://law.lis.virginia.gov/vacode/59.1-577), 2026-11-13</sub>
- [ia] `rights:` **access, erasure, portability, opt-out-of-sale** - Access, deletion of data the consumer provided, portability, opt-out of sale. No correction right and no profiling opt-out; the targeted-advertising opt-out is a disclosure duty (§ 715D.4(6)), not a listed right. (Iowa Code § 715D.3(1))  
  <sub>from 2023-01-01 · [primary](https://www.legis.iowa.gov/docs/code/2026/715D.html), 2026-11-13</sub>
- [ut] `rights:` **access, rectification, erasure, portability, opt-out-of-sale** - Confirmation and access, deletion of data the consumer provided, portability, correction (in the section as effective 2026-07-01), and opt-out of targeted advertising and sale. No profiling opt-out. (Utah Code § 13-61-201 (effective 2026-07-01))  
  <sub>from 2023-01-01 · [primary](https://le.utah.gov/xcode/Title13/Chapter61/C13-61-S201_2026070120250507.html), 2026-11-13</sub>
- [mn] Two rights beyond the base: to question the result of profiling, learn the reasons, review the data used and have the decision re-evaluated after correction; and to obtain a list of the specific third parties the data was disclosed to. An opt-out preference signal must be honoured. Appeals: 45 days, extendable by 60. (Minn. Stat. § 325M.14 subd. 1(g)-(h), 3, 5)  
  <sub>from 2023-01-01 · [primary](https://www.revisor.mn.gov/statutes/cite/325M/pdf), 2026-11-13</sub>
- [or] Consumers may obtain the specific third parties their data went to. From 2026: no selling of under-16s' data.  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- `response_days:` **45** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. 45 days, extendable once by 45 with notice and reasons. Appeals answered within 60 days. (Va. Code § 59.1-577(B)(1))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-577), 2026-11-13</sub>
- [tx] A consumer may opt out of targeted advertising and sale through an authorised agent, including a browser setting, extension or global device setting, which the controller must honour if it can verify identity and authority. (Tex. Bus. & Com. Code § 541.055(e))  
  <sub>from 2023-01-01 · [primary](https://tcss.legis.texas.gov/resources/BC/pdf/BC.541.pdf), 2026-11-13</sub>
- [ct] Two rights added on 2026-07-01: to question the result of profiling and learn the reasons (with correction and re-evaluation for housing decisions), and to obtain the list of third parties to which the controller sold personal data. An opt-out preference signal must be honoured since 2025-01-01. (Conn. Gen. Stat. §§ 42-518, 42-520(e) (as amended effective 2026-07-01))  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>
- [md] Adds a right to the categories of third parties that received the consumer's data. Response within 45 days, one 45-day extension; appeals answered within 60 days. Same as the base otherwise. (Md. Code, Com. Law § 14-4705(b), (e), (f))  
  <sub>from 2023-01-01 · [primary](https://mgaleg.maryland.gov/2026RS/Statute_Web/gcl/14-4705.pdf), 2026-11-13</sub>
- [ia] `response_days:` **90** - 90 days, extendable once by 45. The base's 45 days does not apply in Iowa. Appeals answered within 60 days. (Iowa Code § 715D.3(2)(a), (3))  
  <sub>from 2023-01-01 · [primary](https://www.legis.iowa.gov/docs/code/2026/715D.html), 2026-11-13</sub>
- [ok] Base rights. Response within 45 days, one 45-day extension, appeals answered within 60 days. The text contains no opt-out preference signal duty and no right to withdraw consent. Assessments must be made available to the Attorney General on request. (SB 546 (2026), §§ 2-4, 10)  
  <sub>from 2027-01-01 · [primary](https://www.oklegislature.gov/cf_pdf/2025-26%20AMENDMENTS/Amendment%20and%20Engr/SB546%20HASB%20AND%20ENGR.PDF), 2026-11-13</sub>
- [al] Base rights. Response within 45 days with one 45-day extension. No appeal process appears. An opt-out preference signal is mentioned only to settle a conflict with a consumer's controller-specific settings; no duty to honour one is stated. (Ala. Act 2026-552, §§ 5, 6(c)(1)) `[VERIFY - Read from a scanned copy of the enrolled act on a non-official host, with OCR errors; not compared with the Legislature's copy.]`  
  <sub>from 2027-05-01 · [primary](https://curepossession.com/wp-content/uploads/2026/04/Alabama-HB351-2026.pdf), 2026-11-13</sub>
- [vt] Base rights plus a list of third parties to which data was sold and rights to question significant automated decisions. Response within 45 days, one 45-day extension, appeals answered within 60 days. An opt-out preference signal must be honoured. (9 V.S.A. §§ 2415d, 2415e(d))  
  <sub>from 2028-01-01 · [primary](https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT145/ACT145%20As%20Enacted.pdf), 2026-11-13</sub>
- [la] Rights: confirm and access, correct, delete, portable copy, opt out of targeted advertising, sale and certain profiling. Response by the 45th day, one 45-day extension, appeal answered by the 60th day, free twice a year. No duty to honour an opt-out signal is stated; an authorised agent may opt a consumer out through a global device or browser setting. (La. R.S. 51:1780.3)  
  <sub>from 2027-01-01 · [primary](https://www.legis.la.gov/legis/ViewDocument.aspx?d=1480202), 2026-11-13</sub>
- [ri] Rights match the base: confirm and access, correct, delete, portable copy, opt out of targeted advertising, sale and solely automated significant-decision profiling. Response within 45 days, one 45-day extension, appeals answered within 60 days, free once every 12 months. No opt-out preference signal duty appears. (R.I. Gen. Laws §§ 6-48.1-5(e), 6-48.1-6(b))  
  <sub>from 2023-01-01 · [primary](https://webserver.rilegislature.gov/Statutes/TITLE6/6-48.1/6-48.1-6.htm), 2026-11-13</sub>
- [ky] Base rights: confirm and access, correct, delete, portable copy, opt out of targeted advertising, sale and significant-decision profiling. Response within 45 days, one 45-day extension, appeals answered within 60 days, free twice a year. No opt-out preference signal duty appears. (KRS 367.3615)  
  <sub>from 2023-01-01 · [primary](https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=55838), 2026-11-14</sub>
- [fl] Base rights plus opt-outs from the collection or processing of sensitive data, including precise geolocation, and from collection through voice or facial recognition. Response within 45 days with one extension of only 15 days; appeals answered within 60 days. Devices may not be used for surveillance when not in active use without express authorisation. (Fla. Stat. §§ 501.705-501.707) `[VERIFY - Read in the session law as enacted (ch. 2023-201); later amendments to this section were not checked.]`  
  <sub>from 2023-01-01 · [primary](https://laws.flrules.org/2023/201), 2026-11-14</sub>

## A7 - Retention & erasure

- `deletion_duty:` **on-request** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Deletion is a consumer right exercised on request. (Va. Code § 59.1-577(A)(3))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-577), 2026-11-13</sub>
- [mn] `deletion_duty:` **self-executing** - Personal data that is no longer relevant and reasonably necessary may not be retained, unless the law requires it. Deletion on request also applies. (Minn. Stat. § 325M.16 subd. 2(g))  
  <sub>from 2023-01-01 · [primary](https://www.revisor.mn.gov/statutes/cite/325M/pdf), 2026-11-13</sub>
- [fl] Personal data must be deleted once the purpose is met, the contract ends, or two years after the consumer's last interaction, subject to listed exceptions. (Fla. Stat. § 501.719(3)) `[VERIFY - Read in the session law as enacted (ch. 2023-201); later amendments to this section were not checked.]`  
  <sub>from 2023-01-01 · [primary](https://laws.flrules.org/2023/201), 2026-11-14</sub>

## A8 - Breach notification

- `clock_model:` **none** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. The chapter has no breach-notification duty; the controller duties in § 59.1-578 were read and the section list checked. Breach notice lives in each state's separate breach statute, which this record does not model. (Va. Code Title 59.1 ch. 53 (sections 575-585))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/title59.1/chapter53/), 2026-11-13</sub>

## A9 - Children

- `age_source:` **statutory** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. A child is a person under 13; processing follows COPPA. A 2026 section adds duties for social media platforms toward minors (§ 59.1-577.1), not folded here. (Va. Code §§ 59.1-575, 59.1-578(A)(5))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-575), 2026-11-13</sub>
- `child_age:` **13** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Child: under 13. (Va. Code § 59.1-575)  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/59.1-575), 2026-11-13</sub>
- [md] `child_age:` **18** - No targeted advertising to, and no sale of the data of, a consumer the controller knew or should have known is under 18. (Md. Code, Com. Law § 14-4707(a)(4)-(5))  
  <sub>from 2023-01-01 · [primary](https://mgaleg.maryland.gov/2026RS/Statute_Web/gcl/14-4707.pdf), 2026-11-13</sub>
- [ct] `child_age:` **18** - A minor is a consumer under 18. A controller that knows or wilfully disregards that a consumer is a minor may not process the minor's data for targeted advertising or sale, must keep processing and retention to what is reasonably necessary for the service, and may collect precise geolocation only where strictly necessary. Read in the version effective 2026-07-01. (Conn. Gen. Stat. §§ 42-529, 42-529a(b) (as amended effective 2026-07-01))  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>
- [fl] `child_age:` **18** - A child is a person under 18. (Fla. Stat. § 501.702(6))  
  <sub>from 2023-01-01 · [primary](https://m.flsenate.gov/Statutes/501.702), 2026-11-13</sub>
- [co] A minor is a consumer under 18. A controller that actually knows or wilfully disregards that a user is a minor needs consent (the minor's, or a parent's for a child) for targeted advertising, sale, significant-decision profiling, undisclosed purposes and retention beyond what the service needs, and owes a duty of reasonable care. These sections apply to controllers of any size. A 60-day cure applies until its repeal on 2026-12-31. This is a consent rule, not a prohibition, so child_age stays at the base's 13. (C.R.S. §§ 6-1-1303(16.5), 6-1-1304(1)(b), 6-1-1308.5, 6-1-1311(1)(d)(II) (2024 Colo. Sess. Laws ch. 296))  
  <sub>from 2023-01-01 · [primary](https://content.leg.colorado.gov/sites/default/files/documents/2024A/bills/sl/2024a_sl_296.pdf), 2026-11-14</sub>
- [mn] No targeted advertising to, or sale of the data of, a consumer the controller knows is 13 to 16 without consent. (Minn. Stat. § 325M.16 subd. 2(f))  
  <sub>from 2023-01-01 · [primary](https://www.revisor.mn.gov/statutes/cite/325M/pdf), 2026-11-13</sub>
- [nj] Consent is needed for targeted advertising, sale or significant-effect profiling of a consumer the controller knows, or wilfully disregards, is at least 13 and under 17. (N.J.S.A. 56:8-166.12)  
  <sub>from 2023-01-01 · [primary](https://pub.njleg.gov/Bills/2022/PL23/266_.HTM), 2026-11-13</sub>
- [or] Superseded reading: a reproduction of ORS 646A.578 still showed a consent rule for ages 13 to 15. The enrolled HB 2008 replaces it with the under-16 prohibitions recorded in child_age. (ORS 646A.578(2)(c))  
  <sub>from 2023-01-01 · [primary](https://apps.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/HB2008), 2026-11-13</sub>
- [or] `child_age:` **16** - A controller may not process personal data for targeted advertising or significant-decision profiling, or sell it, where it has actual knowledge that, or wilfully disregards whether, the consumer is under 16. These are prohibitions; the earlier consent rule for ages 13 to 15 was struck. (ORS 646A.578(2)(c)-(d), as amended by HB 2008 (2025), enrolled) `[VERIFY - The enrolled bill was read; its operative date (reported as 2026-01-01) is not in the text read.]`  
  <sub>from 2023-01-01 · [primary](https://apps.oregonlegislature.gov/liz/2025R1/Downloads/MeasureDocument/HB2008), 2026-11-13</sub>
- [la] A child is under 13. The act has no separate rule for ages 13 to 17. (La. R.S. 51:1780.1(5), (17))  
  <sub>from 2027-01-01 · [primary](https://www.legis.la.gov/legis/ViewDocument.aspx?d=1480202), 2026-11-13</sub>
- [vt] `child_age:` **18** - A minor is a consumer under 18. Where the controller knows or wilfully disregards that a consumer is 13 to 17, it may not process their data for targeted advertising or sell it. A child (under 13) follows COPPA. (9 V.S.A. §§ 2415a(b)(5), (30), 2415e(a))  
  <sub>from 2028-01-01 · [primary](https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT145/ACT145%20As%20Enacted.pdf), 2026-11-13</sub>
- [al] A child is under 13. For a consumer the controller actually knows is 13 to 15, targeted advertising and sale need the consumer's consent. This is a consent rule, not a prohibition, so child_age stays at the base's 13. (Ala. Act 2026-552, §§ 2(4), 7(b)(4)) `[VERIFY - Read from a scanned copy of the enrolled act on a non-official host, with OCR errors; not compared with the Legislature's copy.]`  
  <sub>from 2027-05-01 · [primary](https://curepossession.com/wp-content/uploads/2026/04/Alabama-HB351-2026.pdf), 2026-11-13</sub>
- [ok] A child is under 13; a parent or guardian exercises a known child's rights. No rule for older minors. (SB 546 (2026), §§ 1(5), 2(A))  
  <sub>from 2027-01-01 · [primary](https://www.oklegislature.gov/cf_pdf/2025-26%20AMENDMENTS/Amendment%20and%20Engr/SB546%20HASB%20AND%20ENGR.PDF), 2026-11-13</sub>
- [mt] A controller that knows, or wilfully disregards, that a consumer is under 18 must use reasonable care to avoid a heightened risk of harm, and without consent may not use the minor's data for targeted advertising, sale or significant profiling, use design features meant to extend use, or collect precise geolocation outside set conditions; a parent consents for a child under 13. Consent is also needed to sell, or target ads with, the data of a consumer known to be 13 to 15. Services posing a heightened risk to minors need assessments from 2025-10-01. (Mont. Code Ann. §§ 30-14-2812(2)(d), 30-14-2818, 30-14-2819, as enacted by 2025 Mont. Laws ch. 567 (SB 297))  
  <sub>from 2023-01-01 · [primary](https://archive.legmt.gov/content/Sessions/69th/Contractor_index/CH0567.pdf), 2026-11-14</sub>

## A10 - Cross-border transfer

- `transfer_model:` **none** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. No cross-border transfer rule appears in the chapter's section list or in the controller duties read. (Va. Code Title 59.1 ch. 53 (sections 575-585))  
  <sub>from 2023-01-01 · [primary](https://law.lis.virginia.gov/vacode/title59.1/chapter53/), 2026-11-13</sub>

## A11 - Security safeguards

- `standard:` **principles** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Reasonable administrative, technical and physical security practices appropriate to the volume and nature of the data. (Va. Code § 59.1-578(A)(3))  
  <sub>from 2023-01-01 · P7 · `ARCH-SATISFIES` · [primary](https://law.lis.virginia.gov/vacode/59.1-578), 2026-11-13</sub>
- [mn] The security duty expressly includes maintaining an inventory of the data. Controllers must also document their privacy policies and name the responsible individual. (Minn. Stat. §§ 325M.16 subd. 2(c), 325M.18(a))  
  <sub>from 2023-01-01 · [primary](https://www.revisor.mn.gov/statutes/cite/325M/pdf), 2026-11-13</sub>

## A12 - DPIA / PIA

- `dpia_model:` **mandatory-triggered** - Read for Virginia, the model statute; the other states are recorded as variants where they differ. Assessment required for targeted advertising, sale, risky profiling, sensitive data, and other heightened-risk processing. (Va. Code § 59.1-580(A))  
  <sub>from 2023-01-01 · `PROCEDURAL` · [primary](https://law.lis.virginia.gov/vacode/59.1-580), 2026-11-13</sub>
- [ut] `dpia_model:` **none**  
  <sub>from 2023-01-01 · [secondary](https://www.enzuzo.com/blog/us-state-privacy-laws), 2026-11-12</sub>
- [ia] `dpia_model:` **none** - No data protection assessment is required anywhere in the chapter. (Iowa Code ch. 715D)  
  <sub>from 2023-01-01 · [primary](https://www.legis.iowa.gov/docs/code/2026/715D.html), 2026-11-13</sub>
- [al] `dpia_model:` **none** - No data protection assessment duty appears in the enrolled text. (Ala. Act 2026-552) `[VERIFY - Read from a scanned copy of the enrolled act on a non-official host, with OCR errors; not compared with the Legislature's copy.]`  
  <sub>from 2027-05-01 · [primary](https://curepossession.com/wp-content/uploads/2026/04/Alabama-HB351-2026.pdf), 2026-11-13</sub>
- [la] Assessments for targeted advertising, sale, risky profiling, sensitive data and heightened-risk processing, for activities from 2027-01-01. Matches the base model. (La. R.S. 51:1780.4(E))  
  <sub>from 2027-01-01 · [primary](https://www.legis.la.gov/legis/ViewDocument.aspx?d=1480202), 2026-11-13</sub>
- [vt] Assessments for targeted advertising, sale, risky profiling and sensitive data, plus impact assessments for significant-decision profiling, for activities created from 2028-01-01. Matches the base model. (9 V.S.A. § 2415g)  
  <sub>from 2028-01-01 · [primary](https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT145/ACT145%20As%20Enacted.pdf), 2026-11-13</sub>
- [ok] Assessments for targeted advertising, sale, risky profiling, sensitive data and heightened-risk processing, for activities starting on or after 2027-01-01. Matches the base model. (SB 546 (2026), § 10 (75A O.S. § 309))  
  <sub>from 2027-01-01 · [primary](https://www.oklegislature.gov/cf_pdf/2025-26%20AMENDMENTS/Amendment%20and%20Engr/SB546%20HASB%20AND%20ENGR.PDF), 2026-11-13</sub>
- [ri] Assessments for targeted advertising, sale, risky profiling and sensitive data, for activities created after 2026-01-01. Matches the base model. (R.I. Gen. Laws § 6-48.1-7(e), (i))  
  <sub>from 2023-01-01 · [primary](https://webserver.rilegislature.gov/Statutes/TITLE6/6-48.1/6-48.1-7.htm), 2026-11-13</sub>
- [ct] Amended § 42-522 read: assessments for targeted advertising, sale, risky profiling and sensitive data, plus impact assessments for profiling behind decisions with legal or similarly significant effect, for processing created on or after 2026-08-01. (Conn. Gen. Stat. § 42-522 (as amended effective 2026-07-01))  
  <sub>from 2023-01-01 · [primary](https://prdext3.cga.ct.gov/2026/sup/chap_743jj.htm), 2026-11-13</sub>
- [ky] Impact assessments for targeted advertising, sale, risky profiling, sensitive data and heightened-risk processing, for activities created on or after 2026-06-01. Matches the base model. (KRS 367.3621)  
  <sub>from 2023-01-01 · [primary](https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=56649), 2026-11-14</sub>
- [co] Separate assessments are required for online services offered to known minors that pose a heightened risk of harm, for processing created after 2025-10-01. (C.R.S. § 6-1-1309.5)  
  <sub>from 2023-01-01 · [primary](https://content.leg.colorado.gov/sites/default/files/documents/2024A/bills/sl/2024a_sl_296.pdf), 2026-11-14</sub>
- [fl] Assessments for targeted advertising, sale, risky profiling, sensitive data and heightened-risk processing, for activities generated on or after 2023-07-01. Matches the base model. (Fla. Stat. § 501.713) `[VERIFY - Read in the session law as enacted (ch. 2023-201); later amendments to this section were not checked.]`  
  <sub>from 2023-01-01 · [primary](https://laws.flrules.org/2023/201), 2026-11-14</sub>
