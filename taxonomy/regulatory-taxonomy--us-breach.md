# Record: United States - state data breach notification statutes

> **GENERATED** from `taxonomy/data/us-breach.toml` by `tools/subrosa.py render`. Edit the data file, not this page.

| | |
|---|---|
| **Record** | `us-breach` · **Schema:** v2.0 (structured cells, ADR-0004) |
| **Current as of** | 2026-12-13 (derived: oldest instrument/watch check) |
| **Variants** | `ak` Alaska - Alaska Stat. § 45.48.010 · `al` Alabama - Ala. Code §§ 8-38-5(b), 8-38-6(a) · `ar` Arkansas - Ark. Code Ann. § 4-110-105(a)(2), (b)(2) · `az` Arizona - A.R.S. § 18-552(B), (J) · `ca` California - Cal. Civ. Code § 1798.82(a)(2)(A), (f); § 1798.29(e) · `co` Colorado - Colo. Rev. Stat. § 6-1-716(2)(a), (2)(f)(I) · `ct` Connecticut - Conn. Gen. Stat. § 36a-701b(b)(1), (b)(2)(A) · `dc` District of Columbia - D.C. Code § 28-3852 · `de` Delaware - 6 Del. C. § 12B-102(c), (d) · `fl` Florida - Fla. Stat. § 501.171(3)(a), (4)(a) · `ga` Georgia - O.C.G.A. § 10-1-912(a) · `hi` Hawaii - Haw. Rev. Stat. § 487N-2(a), (f) · `ia` Iowa - Iowa Code § 715C.2(8) · `id` Idaho - Idaho Code § 28-51-105(1) · `il` Illinois - 815 ILCS 530/10(e)(2), 530/12(e) · `in` Indiana - Ind. Code § 24-4.9-3-1 · `ks` Kansas - K.S.A. § 50-7a02 · `ky` Kentucky - KRS 365.732; KRS 61.933 · `la` Louisiana - La. R.S. 51:3074(C), (E), (I) · `ma` Massachusetts - M.G.L. c. 93H § 3(b) · `md` Maryland - Md. Code, Com. Law § 14-3504(b)(3), (h) · `me` Maine - 10 M.R.S. § 1348(1), (5) · `mi` Michigan - MCL § 445.72(4) · `mn` Minnesota - Minn. Stat. § 325E.61 subd. 1(a) · `mo` Missouri - Mo. Rev. Stat. § 407.1500.2(1)(a), (8) · `ms` Mississippi - Miss. Code § 75-24-29(3) · `mt` Montana - Mont. Code § 30-14-1704(8) · `nc` North Carolina - N.C. Gen. Stat. § 75-65(a), (e1) · `nd` North Dakota - N.D. Cent. Code § 51-30-02 · `ne` Nebraska - Neb. Rev. Stat. § 87-803(1)-(2) · `nh` New Hampshire - N.H. RSA 359-C:20 · `nj` New Jersey - N.J.S.A. § 56:8-163(a), (c)(1) · `nm` New Mexico - N.M. Stat. §§ 57-12C-6(A), 57-12C-10 · `nv` Nevada - NRS 603A.220(1) · `ny` New York - N.Y. Gen. Bus. Law § 899-aa(2), (8)(a) · `oh` Ohio - Ohio Rev. Code § 1349.19(B)(2) · `ok` Oklahoma - 24 Okla. Stat. § 163(A), (E)(1)-(2) · `or` Oregon - ORS 646A.604(1)(b), (3)(a), (10) · `pa` Pennsylvania - 73 P.S. § 2303(a), (a.1)-(a.2), (c.1) · `ri` Rhode Island - R.I. Gen. Laws § 11-49.3-4(a)(2) · `sc` South Carolina - S.C. Code § 39-1-90(A), (K) · `sd` South Dakota - S.D. Codified Laws § 22-40-20 · `tn` Tennessee - Tenn. Code § 47-18-2107(b) · `tx` Texas - Tex. Bus. & Com. Code § 521.053 · `ut` Utah - Utah Code § 13-44-202(1)(c), (2) · `va` Virginia - Va. Code § 18.2-186.6(B), (E) · `vt` Vermont - 9 V.S.A. § 2435(b)(1), (b)(3)(A)-(B) · `wa` Washington - RCW 19.255.010(7)-(8) · `wi` Wisconsin - Wis. Stat. § 134.98(3)(a) · `wv` West Virginia - W. Va. Code § 46A-2A-102(a) · `wy` Wyoming - Wyo. Stat. § 40-12-502(a) |

## Instruments

| id | instrument | dates | checked |
|---|---|---|---|
| `state-statutes` | State and DC breach-notification statutes, as in force on 2026-01-01 (survey baseline) - one instrument for the 51 statutes; cells start at the survey baseline (2026-01-01), so earlier history is not recorded | enacted 2002-09-25 · in force 2003-07-01 | 2026-12-13 ([source](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf)) |
| `de-hb381` | Delaware HB 381 (2026), amending 6 Del. C. ch. 12B - AG notice within 60 days of determination; commentary differs on whether it reaches breaches of 500 or fewer residents | enacted 2026-09-02 · in force 2026-09-02 | 2026-12-13 ([source](https://natlawreview.com/article/delaware-consumer-privacy-and-data-breach-law-updates)) |

## Standing watches

| watch | finding | checked |
|---|---|---|
| Connecticut amendment to § 36a-701b offered in the 2026 session (LCO 4539, effective 2026-10-01 if passed): was it enacted, and does it change AG timing? | Amendment text seen; enactment not confirmed | 2026-12-13 ([source](https://prdext3.cga.ct.gov/2026/lcoamd/pdf/2026LCO04539-R00-AMD.pdf)) |
| Vermont Act 138 (H.211): Data Broker Security Breach Notice Act, in effect 2027-01-01 - any change to AG timing? | Creates a separate breach regime for data brokers; no AG-timing change reported | 2026-12-13 ([source](https://www.ashurstperkinscoie.com/en/insights/2026-us-data-security-law-recap/)) |

Every state and the District of Columbia has a breach-notification statute; this record holds one **variant per jurisdiction** (select it by its two-letter code, e.g. `tx`). The base holds nothing: which states apply depends on where the affected people live.

**What is typed:** the deadline for notifying individuals where the statute fixes one (a `stage`), the regulator, its headcount threshold and its deadline where one is fixed - counted from the trigger (`authority_deadline_hours`, conditional on the headcount) or from the notice to individuals (a chained `stage`). Where a deadline is 'without unreasonable delay' or tied to an unnumbered deadline, it is text only and `breach` prints no date for it.

**Limits (2026-12-13):** built from one secondary source, the Privacy Rights Clearinghouse 2026 survey (statutes as of 2026-01-01, verbatim statutory quotes and citations), plus Delaware HB 381 (2026-09-02). Every cell is graded `secondary`: read the statute before relying on it. Puerto Rico, Guam and the US Virgin Islands are not recorded. Sector rules that displace these statutes for some entities (HIPAA, GLBA, state insurance codes) are not modelled here.

## A0 - Scope & applicability

*not populated*

## A1 - Enforcement

*not populated*

## A2 - Lawful basis & consent model

*not populated*

## A3 - Collection limitation

*not populated*

## A4 - Purpose limitation

*not populated*

## A5 - Sensitive categories

*not populated*

## A6 - Data-subject rights

*not populated*

## A7 - Retention & erasure

*not populated*

## A8 - Breach notification

- [ak] `clock_model:` **promptness-standard** - Individuals: Most expeditious time possible and without unreasonable delay. Regulator (Attorney General, only where the entity decides after investigation that notice is not required): No routine regulator notice: the AG is told in writing only when the entity concludes there is no reasonable likelihood of harm and skips notice. (Alaska Stat. § 45.48.010)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ak] `threshold:` **Regulator notice: only when notice to residents is skipped** - Who is notified: Attorney General, only where the entity decides after investigation that notice is not required. (Alaska Stat. § 45.48.010)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [al] `clock_model:` **fixed-clock** - Individuals: Within 45 days of determining that a breach is reasonably likely to cause substantial harm. Regulator (Attorney General): Within 45 days. (Ala. Code §§ 8-38-5(b), 8-38-6(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [al] `clock_start:` **determination** - Recorded from the statute's wording for the individuals' deadline. (Ala. Code §§ 8-38-5(b), 8-38-6(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [al] `threshold:` **Regulator notice: more than 1,000 individuals** - Who is notified: Attorney General. (Ala. Code §§ 8-38-5(b), 8-38-6(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [al] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (Ala. Code §§ 8-38-5(b), 8-38-6(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [al] `stage notification -> individuals` (trigger + **1080 h**) - Within 45 days of determining that a breach is reasonably likely to cause substantial harm. (Ala. Code §§ 8-38-5(b), 8-38-6(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [al] `authority_deadline_hours:` **1080** - Within 45 days. (Ala. Code §§ 8-38-5(b), 8-38-6(a))  
  <sub>from 2026-01-01 · binds only above a scale threshold - conditional tier, not the baseline floor · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ar] `clock_model:` **fixed-clock** - Individuals: Most expedient time possible and without unreasonable delay. Regulator (Attorney General): At the same time as notice to individuals or within 45 days, whichever is first - so sooner than 45 days if individuals are told sooner. (Ark. Code Ann. § 4-110-105(a)(2), (b)(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ar] `threshold:` **Regulator notice: more than 1,000 individuals** - Who is notified: Attorney General. (Ark. Code Ann. § 4-110-105(a)(2), (b)(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ar] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (Ark. Code Ann. § 4-110-105(a)(2), (b)(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ar] `authority_deadline_hours:` **1080** - At the same time as notice to individuals or within 45 days, whichever is first - so sooner than 45 days if individuals are told sooner. (Ark. Code Ann. § 4-110-105(a)(2), (b)(2))  
  <sub>from 2026-01-01 · binds only above a scale threshold - conditional tier, not the baseline floor · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [az] `clock_model:` **fixed-clock** - Individuals: Within 45 days after determining that a breach occurred. Regulator (Attorney General and Director of the Arizona Department of Homeland Security): Timing of regulator notice not stated in the survey; read § 18-552(B)(2)(b). (A.R.S. § 18-552(B), (J))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [az] `clock_start:` **determination** - Recorded from the statute's wording for the individuals' deadline. (A.R.S. § 18-552(B), (J))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [az] `threshold:` **Regulator notice: more than 1,000 individuals** - Who is notified: Attorney General and Director of the Arizona Department of Homeland Security. (A.R.S. § 18-552(B), (J))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [az] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (A.R.S. § 18-552(B), (J))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [az] `stage notification -> individuals` (trigger + **1080 h**) - Within 45 days after determining that a breach occurred. (A.R.S. § 18-552(B), (J))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ca] `clock_model:` **fixed-clock** - Individuals: Within 30 calendar days of discovering or being notified of the breach (SB 446, from 2026-01-01). Regulator (Attorney General): Within 15 calendar days of notifying consumers. (Cal. Civ. Code § 1798.82(a)(2)(A), (f); § 1798.29(e))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ca] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (Cal. Civ. Code § 1798.82(a)(2)(A), (f); § 1798.29(e))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ca] `threshold:` **Regulator notice: more than 500 California residents** - Who is notified: Attorney General. (Cal. Civ. Code § 1798.82(a)(2)(A), (f); § 1798.29(e))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ca] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (Cal. Civ. Code § 1798.82(a)(2)(A), (f); § 1798.29(e))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ca] `stage notification -> individuals` (trigger + **720 h**) - Within 30 calendar days of discovering or being notified of the breach (SB 446, from 2026-01-01). (Cal. Civ. Code § 1798.82(a)(2)(A), (f); § 1798.29(e))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ca] `stage notification -> authority` (individuals:notification + **360 h**) - Within 15 calendar days of notifying consumers. Applies to: more than 500 California residents. (Cal. Civ. Code § 1798.82(a)(2)(A), (f); § 1798.29(e))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [co] `clock_model:` **fixed-clock** - Individuals: No later than 30 days after determining that a breach occurred. Regulator (Attorney General): Within 30 days; the survey does not state the start point. (Colo. Rev. Stat. § 6-1-716(2)(a), (2)(f)(I))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [co] `clock_start:` **determination** - Recorded from the statute's wording for the individuals' deadline. (Colo. Rev. Stat. § 6-1-716(2)(a), (2)(f)(I))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [co] `threshold:` **Regulator notice: 500 or more Colorado residents** - Who is notified: Attorney General. (Colo. Rev. Stat. § 6-1-716(2)(a), (2)(f)(I))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [co] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (Colo. Rev. Stat. § 6-1-716(2)(a), (2)(f)(I))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [co] `stage notification -> individuals` (trigger + **720 h**) - No later than 30 days after determining that a breach occurred. (Colo. Rev. Stat. § 6-1-716(2)(a), (2)(f)(I))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [co] `authority_deadline_hours:` **720** - Within 30 days; the survey does not state the start point. (Colo. Rev. Stat. § 6-1-716(2)(a), (2)(f)(I))  
  <sub>from 2026-01-01 · binds only above a scale threshold - conditional tier, not the baseline floor · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ct] `clock_model:` **fixed-clock** - Individuals: Without unreasonable delay, no later than 60 days after discovery. Regulator (Attorney General): No later than the time notice is provided to residents. (Conn. Gen. Stat. § 36a-701b(b)(1), (b)(2)(A))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ct] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (Conn. Gen. Stat. § 36a-701b(b)(1), (b)(2)(A))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ct] `threshold:` **Regulator notice: every breach that requires notice to residents** - Who is notified: Attorney General. (Conn. Gen. Stat. § 36a-701b(b)(1), (b)(2)(A))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ct] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (Conn. Gen. Stat. § 36a-701b(b)(1), (b)(2)(A))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ct] `stage notification -> individuals` (trigger + **1440 h**) - Without unreasonable delay, no later than 60 days after discovery. (Conn. Gen. Stat. § 36a-701b(b)(1), (b)(2)(A))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ct] `stage notification -> authority` (individuals:notification + **0 h**) - No later than the time notice is provided to residents. Applies to: every breach that requires notice to residents. (Conn. Gen. Stat. § 36a-701b(b)(1), (b)(2)(A))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [dc] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible and without unreasonable delay. Regulator (Attorney General): No later than when notice to residents is provided (not computable: the residents' deadline has no number). (D.C. Code § 28-3852)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [dc] `threshold:` **Regulator notice: 50 or more District residents** - Who is notified: Attorney General. (D.C. Code § 28-3852)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [dc] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (D.C. Code § 28-3852)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [de] `clock_model:` **fixed-clock** - Individuals: No later than 60 days after determining that the breach occurred. Regulator (Attorney General): Concurrent with notice to individuals (until HB 381). (6 Del. C. § 12B-102(c), (d))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [de] `clock_start:` **determination** - Recorded from the statute's wording for the individuals' deadline. (6 Del. C. § 12B-102(c), (d))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [de] `threshold:` **Regulator notice: more than 500 Delaware residents (see the 2026 change)** - Who is notified: Attorney General. (6 Del. C. § 12B-102(c), (d))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [de] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (6 Del. C. § 12B-102(c), (d))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [de] `stage notification -> individuals` (trigger + **1440 h**) - No later than 60 days after determining that the breach occurred. (6 Del. C. § 12B-102(c), (d))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [de] `stage notification -> authority` (individuals:notification + **0 h**) - Concurrent with notice to individuals (until HB 381). Applies to: more than 500 Delaware residents (see the 2026 change). (6 Del. C. § 12B-102(c), (d))  
  <sub>from 2026-01-01 until 2026-09-02 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [fl] `clock_model:` **fixed-clock** - Individuals: No later than 30 days after determining a breach occurred; 15 more days for good cause shown in writing to the Department within the 30 days. Regulator (Department of Legal Affairs (Attorney General)): Within 30 days after determining the breach occurred. (Fla. Stat. § 501.171(3)(a), (4)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [fl] `clock_start:` **determination** - Recorded from the statute's wording for the individuals' deadline. (Fla. Stat. § 501.171(3)(a), (4)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [fl] `threshold:` **Regulator notice: 500 or more individuals in Florida** - Who is notified: Department of Legal Affairs (Attorney General). (Fla. Stat. § 501.171(3)(a), (4)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [fl] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (Fla. Stat. § 501.171(3)(a), (4)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [fl] `stage notification -> individuals` (trigger + **720 h**) - No later than 30 days after determining a breach occurred; 15 more days for good cause shown in writing to the Department within the 30 days. (Fla. Stat. § 501.171(3)(a), (4)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [fl] `authority_deadline_hours:` **720** - Within 30 days after determining the breach occurred. (Fla. Stat. § 501.171(3)(a), (4)(a))  
  <sub>from 2026-01-01 · binds only above a scale threshold - conditional tier, not the baseline floor · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ga] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible and without unreasonable delay. Regulator (none (consumer reporting agencies only, above 10,000 residents)): No regulator notice. (O.C.G.A. § 10-1-912(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ga] `threshold:` **Regulator notice: no regulator notice** - Who is notified: none (consumer reporting agencies only, above 10,000 residents). (O.C.G.A. § 10-1-912(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [hi] `clock_model:` **promptness-standard** - Individuals: Without unreasonable delay. Regulator (Office of Consumer Protection): Timing of regulator notice not stated in the survey. (Haw. Rev. Stat. § 487N-2(a), (f))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [hi] `threshold:` **Regulator notice: more than 1,000 persons at one time** - Who is notified: Office of Consumer Protection. (Haw. Rev. Stat. § 487N-2(a), (f))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [hi] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (Haw. Rev. Stat. § 487N-2(a), (f))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ia] `clock_model:` **promptness-standard** - Individuals: Most expeditious manner possible and without unreasonable delay. Regulator (Attorney General (Consumer Protection Division)): Within 5 business days after notice to consumers (not computable: the consumers' deadline has no number). (Iowa Code § 715C.2(8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ia] `threshold:` **Regulator notice: more than 500 Iowa residents** - Who is notified: Attorney General (Consumer Protection Division). (Iowa Code § 715C.2(8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ia] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (Iowa Code § 715C.2(8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [id] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible and without unreasonable delay. Regulator (Attorney General, for government agencies only): Commercial entities: no regulator notice. State agencies: AG within 24 hours of discovery. (Idaho Code § 28-51-105(1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [id] `threshold:` **Regulator notice: agencies only; no notice from commercial entities** - Who is notified: Attorney General, for government agencies only. (Idaho Code § 28-51-105(1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [il] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible and without unreasonable delay. Regulator (Attorney General): Timing of regulator notice not stated in the survey; read 530/10(e)(2). (815 ILCS 530/10(e)(2), 530/12(e))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [il] `threshold:` **Regulator notice: 500 or more Illinois residents (data collectors)** - Who is notified: Attorney General. (815 ILCS 530/10(e)(2), 530/12(e))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [il] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (815 ILCS 530/10(e)(2), 530/12(e))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [in] `clock_model:` **fixed-clock** - Individuals: Within 45 days after discovery. Regulator (Attorney General): Timing of regulator notice not stated in the survey. (Ind. Code § 24-4.9-3-1)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [in] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (Ind. Code § 24-4.9-3-1)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [in] `threshold:` **Regulator notice: every breach that requires notice to residents** - Who is notified: Attorney General. (Ind. Code § 24-4.9-3-1)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [in] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (Ind. Code § 24-4.9-3-1)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [in] `stage notification -> individuals` (trigger + **1080 h**) - Within 45 days after discovery. (Ind. Code § 24-4.9-3-1)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ks] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible and without unreasonable delay. Regulator (none): No regulator notice. (K.S.A. § 50-7a02)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ks] `threshold:` **Regulator notice: no regulator notice** - Who is notified: none. (K.S.A. § 50-7a02)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ky] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible and without unreasonable delay (private sector). Regulator (none for the private sector (agencies notify state officials within 72 hours of determination)): No private-sector regulator notice. (KRS 365.732; KRS 61.933)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ky] `threshold:` **Regulator notice: no private-sector regulator notice** - Who is notified: none for the private sector (agencies notify state officials within 72 hours of determination). (KRS 365.732; KRS 61.933)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [la] `clock_model:` **fixed-clock** - Individuals: No later than 60 days from discovery of the breach. Regulator (none routinely (the AG is told only to request a delay, or on request for a no-harm determination)): No routine regulator notice. (La. R.S. 51:3074(C), (E), (I))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [la] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (La. R.S. 51:3074(C), (E), (I))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [la] `threshold:` **Regulator notice: no routine regulator notice** - Who is notified: none routinely (the AG is told only to request a delay, or on request for a no-harm determination). (La. R.S. 51:3074(C), (E), (I))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [la] `stage notification -> individuals` (trigger + **1440 h**) - No later than 60 days from discovery of the breach. (La. R.S. 51:3074(C), (E), (I))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ma] `clock_model:` **promptness-standard** - Individuals: As soon as practicable and without unreasonable delay. Regulator (Attorney General and Director of Consumer Affairs and Business Regulation): Timing of regulator notice not stated in the survey. (M.G.L. c. 93H § 3(b))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ma] `threshold:` **Regulator notice: every breach** - Who is notified: Attorney General and Director of Consumer Affairs and Business Regulation. (M.G.L. c. 93H § 3(b))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ma] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (M.G.L. c. 93H § 3(b))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [md] `clock_model:` **fixed-clock** - Individuals: No later than 45 days after discovering or being notified of the breach. Regulator (Attorney General): Before notifying affected individuals. (Md. Code, Com. Law § 14-3504(b)(3), (h))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [md] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (Md. Code, Com. Law § 14-3504(b)(3), (h))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [md] `threshold:` **Regulator notice: every breach** - Who is notified: Attorney General. (Md. Code, Com. Law § 14-3504(b)(3), (h))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [md] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (Md. Code, Com. Law § 14-3504(b)(3), (h))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [md] `stage notification -> individuals` (trigger + **1080 h**) - No later than 45 days after discovering or being notified of the breach. (Md. Code, Com. Law § 14-3504(b)(3), (h))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [md] `stage notification -> authority` (individuals:notification + **0 h**) - Before notifying affected individuals. Applies to: every breach. (Md. Code, Com. Law § 14-3504(b)(3), (h))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [me] `clock_model:` **fixed-clock** - Individuals: Within 30 days of becoming aware of the breach and identifying its scope. Regulator (the entity's state regulator, or the Attorney General for unregulated entities): Timing of regulator notice not stated in the survey. (10 M.R.S. § 1348(1), (5))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [me] `clock_start:` **awareness** - Recorded from the statute's wording for the individuals' deadline. (10 M.R.S. § 1348(1), (5))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [me] `threshold:` **Regulator notice: every breach that requires notice to residents** - Who is notified: the entity's state regulator, or the Attorney General for unregulated entities. (10 M.R.S. § 1348(1), (5))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [me] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (10 M.R.S. § 1348(1), (5))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [me] `stage notification -> individuals` (trigger + **720 h**) - Within 30 days of becoming aware of the breach and identifying its scope. (10 M.R.S. § 1348(1), (5))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [mi] `clock_model:` **promptness-standard** - Individuals: Without unreasonable delay. Regulator (none): No regulator notice. (MCL § 445.72(4))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [mi] `threshold:` **Regulator notice: no regulator notice** - Who is notified: none. (MCL § 445.72(4))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [mn] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible and without unreasonable delay. Regulator (none): No regulator notice. (Minn. Stat. § 325E.61 subd. 1(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [mn] `threshold:` **Regulator notice: no regulator notice** - Who is notified: none. (Minn. Stat. § 325E.61 subd. 1(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [mo] `clock_model:` **promptness-standard** - Individuals: Without unreasonable delay. Regulator (Attorney General): Without unreasonable delay. (Mo. Rev. Stat. § 407.1500.2(1)(a), (8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [mo] `threshold:` **Regulator notice: more than 1,000 consumers at one time** - Who is notified: Attorney General. (Mo. Rev. Stat. § 407.1500.2(1)(a), (8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [mo] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (Mo. Rev. Stat. § 407.1500.2(1)(a), (8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ms] `clock_model:` **promptness-standard** - Individuals: Without unreasonable delay. Regulator (none): No regulator notice. (Miss. Code § 75-24-29(3))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ms] `threshold:` **Regulator notice: no regulator notice** - Who is notified: none. (Miss. Code § 75-24-29(3))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [mt] `clock_model:` **promptness-standard** - Individuals: Without unreasonable delay. Regulator (Attorney General (insurers also the Insurance Commissioner)): Simultaneously with notice to individuals (not computable: their deadline has no number). (Mont. Code § 30-14-1704(8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [mt] `threshold:` **Regulator notice: every breach** - Who is notified: Attorney General (insurers also the Insurance Commissioner). (Mont. Code § 30-14-1704(8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [mt] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (Mont. Code § 30-14-1704(8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nc] `clock_model:` **promptness-standard** - Individuals: Without unreasonable delay. Regulator (Attorney General, Consumer Protection Division): No numeric deadline; tied to notice to individuals. (N.C. Gen. Stat. § 75-65(a), (e1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nc] `threshold:` **Regulator notice: every breach that requires notice to residents** - Who is notified: Attorney General, Consumer Protection Division. (N.C. Gen. Stat. § 75-65(a), (e1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nc] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (N.C. Gen. Stat. § 75-65(a), (e1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nd] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible and without unreasonable delay. Regulator (Attorney General): No numeric deadline. (N.D. Cent. Code § 51-30-02)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nd] `threshold:` **Regulator notice: more than 250 individuals** - Who is notified: Attorney General. (N.D. Cent. Code § 51-30-02)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nd] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (N.D. Cent. Code § 51-30-02)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ne] `clock_model:` **promptness-standard** - Individuals: As soon as possible and without unreasonable delay. Regulator (Attorney General): Concurrent with notice to residents (not computable: their deadline has no number). (Neb. Rev. Stat. § 87-803(1)-(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ne] `threshold:` **Regulator notice: every breach that requires notice to residents** - Who is notified: Attorney General. (Neb. Rev. Stat. § 87-803(1)-(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ne] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (Neb. Rev. Stat. § 87-803(1)-(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nh] `clock_model:` **promptness-standard** - Individuals: As soon as possible after determining misuse has occurred or is reasonably likely. Regulator (the primary regulator, or the Attorney General): No numeric deadline. (N.H. RSA 359-C:20)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nh] `threshold:` **Regulator notice: every breach** - Who is notified: the primary regulator, or the Attorney General. (N.H. RSA 359-C:20)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nh] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (N.H. RSA 359-C:20)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nj] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible and without unreasonable delay. Regulator (Division of State Police): Before disclosing to customers (not computable: their deadline has no number). (N.J.S.A. § 56:8-163(a), (c)(1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nj] `threshold:` **Regulator notice: every breach that requires notice** - Who is notified: Division of State Police. (N.J.S.A. § 56:8-163(a), (c)(1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nj] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (N.J.S.A. § 56:8-163(a), (c)(1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nm] `clock_model:` **fixed-clock** - Individuals: Within 45 calendar days of discovery. Regulator (Attorney General): Within 45 calendar days of discovery. (N.M. Stat. §§ 57-12C-6(A), 57-12C-10)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nm] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (N.M. Stat. §§ 57-12C-6(A), 57-12C-10)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nm] `threshold:` **Regulator notice: more than 1,000 New Mexico residents** - Who is notified: Attorney General. (N.M. Stat. §§ 57-12C-6(A), 57-12C-10)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nm] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (N.M. Stat. §§ 57-12C-6(A), 57-12C-10)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nm] `stage notification -> individuals` (trigger + **1080 h**) - Within 45 calendar days of discovery. (N.M. Stat. §§ 57-12C-6(A), 57-12C-10)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nm] `authority_deadline_hours:` **1080** - Within 45 calendar days of discovery. (N.M. Stat. §§ 57-12C-6(A), 57-12C-10)  
  <sub>from 2026-01-01 · binds only above a scale threshold - conditional tier, not the baseline floor · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nv] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible and without unreasonable delay. Regulator (none): No regulator notice. (NRS 603A.220(1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [nv] `threshold:` **Regulator notice: no regulator notice** - Who is notified: none. (NRS 603A.220(1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ny] `clock_model:` **fixed-clock** - Individuals: Within 30 days after discovery (2024 amendment). Regulator (Attorney General, Department of State, Division of State Police (and DFS for covered financial entities)): Timing of regulator notice not stated in the survey. (N.Y. Gen. Bus. Law § 899-aa(2), (8)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ny] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (N.Y. Gen. Bus. Law § 899-aa(2), (8)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ny] `threshold:` **Regulator notice: any breach affecting New York residents** - Who is notified: Attorney General, Department of State, Division of State Police (and DFS for covered financial entities). (N.Y. Gen. Bus. Law § 899-aa(2), (8)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ny] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (N.Y. Gen. Bus. Law § 899-aa(2), (8)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ny] `stage notification -> individuals` (trigger + **720 h**) - Within 30 days after discovery (2024 amendment). (N.Y. Gen. Bus. Law § 899-aa(2), (8)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [oh] `clock_model:` **fixed-clock** - Individuals: Within 45 days of discovery. Regulator (none): No regulator notice. (Ohio Rev. Code § 1349.19(B)(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [oh] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (Ohio Rev. Code § 1349.19(B)(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [oh] `threshold:` **Regulator notice: no regulator notice** - Who is notified: none. (Ohio Rev. Code § 1349.19(B)(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [oh] `stage notification -> individuals` (trigger + **1080 h**) - Within 45 days of discovery. (Ohio Rev. Code § 1349.19(B)(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ok] `clock_model:` **promptness-standard** - Individuals: Without unreasonable delay. Regulator (Attorney General (private sector)): Within 60 days of notice to residents (SB 626, from 2026-01-01; not computable: the residents' deadline has no number). (24 Okla. Stat. § 163(A), (E)(1)-(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ok] `threshold:` **Regulator notice: 500 or more Oklahoma residents** - Who is notified: Attorney General (private sector). (24 Okla. Stat. § 163(A), (E)(1)-(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ok] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (24 Okla. Stat. § 163(A), (E)(1)-(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [or] `clock_model:` **fixed-clock** - Individuals: Within 45 days of discovering or being notified of the breach. Regulator (Attorney General): Timing of regulator notice not stated in the survey. (ORS 646A.604(1)(b), (3)(a), (10))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [or] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (ORS 646A.604(1)(b), (3)(a), (10))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [or] `threshold:` **Regulator notice: more than 250 consumers** - Who is notified: Attorney General. (ORS 646A.604(1)(b), (3)(a), (10))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [or] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (ORS 646A.604(1)(b), (3)(a), (10))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [or] `stage notification -> individuals` (trigger + **1080 h**) - Within 45 days of discovering or being notified of the breach. (ORS 646A.604(1)(b), (3)(a), (10))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [pa] `clock_model:` **promptness-standard** - Individuals: Without unreasonable delay (businesses). Regulator (Attorney General): Concurrent with notice to individuals; no separate deadline for businesses. (73 P.S. § 2303(a), (a.1)-(a.2), (c.1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [pa] `threshold:` **Regulator notice: more than 500 individuals in Pennsylvania** - Who is notified: Attorney General. (73 P.S. § 2303(a), (a.1)-(a.2), (c.1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [pa] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (73 P.S. § 2303(a), (a.1)-(a.2), (c.1))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ri] `clock_model:` **fixed-clock** - Individuals: No later than 45 calendar days after confirmation of the breach. Regulator (Attorney General): Timing of regulator notice not stated in the survey. (R.I. Gen. Laws § 11-49.3-4(a)(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ri] `clock_start:` **determination** - Recorded from the statute's wording for the individuals' deadline. (R.I. Gen. Laws § 11-49.3-4(a)(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ri] `threshold:` **Regulator notice: more than 500 Rhode Island residents** - Who is notified: Attorney General. (R.I. Gen. Laws § 11-49.3-4(a)(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ri] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (R.I. Gen. Laws § 11-49.3-4(a)(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ri] `stage notification -> individuals` (trigger + **1080 h**) - No later than 45 calendar days after confirmation of the breach. (R.I. Gen. Laws § 11-49.3-4(a)(2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [sc] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible and without unreasonable delay. Regulator (Consumer Protection Division of the Department of Consumer Affairs): Timing of regulator notice not stated in the survey. (S.C. Code § 39-1-90(A), (K))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [sc] `threshold:` **Regulator notice: more than 1,000 persons at one time** - Who is notified: Consumer Protection Division of the Department of Consumer Affairs. (S.C. Code § 39-1-90(A), (K))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [sc] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (S.C. Code § 39-1-90(A), (K))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [sd] `clock_model:` **fixed-clock** - Individuals: Within 60 days from discovery or notification of the breach. Regulator (Attorney General): Timing of regulator notice not stated in the survey. (S.D. Codified Laws § 22-40-20)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [sd] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (S.D. Codified Laws § 22-40-20)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [sd] `threshold:` **Regulator notice: more than 250 South Dakota residents** - Who is notified: Attorney General. (S.D. Codified Laws § 22-40-20)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [sd] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (S.D. Codified Laws § 22-40-20)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [sd] `stage notification -> individuals` (trigger + **1440 h**) - Within 60 days from discovery or notification of the breach. (S.D. Codified Laws § 22-40-20)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [tn] `clock_model:` **fixed-clock** - Individuals: Within 45 days from discovery or notification. Regulator (none): No regulator notice. (Tenn. Code § 47-18-2107(b))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [tn] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (Tenn. Code § 47-18-2107(b))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [tn] `threshold:` **Regulator notice: no regulator notice** - Who is notified: none. (Tenn. Code § 47-18-2107(b))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [tn] `stage notification -> individuals` (trigger + **1080 h**) - Within 45 days from discovery or notification. (Tenn. Code § 47-18-2107(b))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [tx] `clock_model:` **fixed-clock** - Individuals: Without unreasonable delay, no later than 60 days after determining the breach occurred. Regulator (Attorney General): No later than 30 days after determining the breach occurred. (Tex. Bus. & Com. Code § 521.053)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [tx] `clock_start:` **determination** - Recorded from the statute's wording for the individuals' deadline. (Tex. Bus. & Com. Code § 521.053)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [tx] `threshold:` **Regulator notice: at least 250 Texas residents** - Who is notified: Attorney General. (Tex. Bus. & Com. Code § 521.053)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [tx] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (Tex. Bus. & Com. Code § 521.053)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [tx] `stage notification -> individuals` (trigger + **1440 h**) - Without unreasonable delay, no later than 60 days after determining the breach occurred. (Tex. Bus. & Com. Code § 521.053)  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [tx] `authority_deadline_hours:` **720** - No later than 30 days after determining the breach occurred. (Tex. Bus. & Com. Code § 521.053)  
  <sub>from 2026-01-01 · binds only above a scale threshold - conditional tier, not the baseline floor · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ut] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible without unreasonable delay. Regulator (Attorney General and Utah Cyber Center): Timing of regulator notice not stated in the survey. (Utah Code § 13-44-202(1)(c), (2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ut] `threshold:` **Regulator notice: 500 or more Utah residents where misuse occurred or is reasonably likely** - Who is notified: Attorney General and Utah Cyber Center. (Utah Code § 13-44-202(1)(c), (2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [ut] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (Utah Code § 13-44-202(1)(c), (2))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [va] `clock_model:` **promptness-standard** - Individuals: Without unreasonable delay. Regulator (Office of the Attorney General): Timing of regulator notice not stated in the survey. (Va. Code § 18.2-186.6(B), (E))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [va] `threshold:` **Regulator notice: every breach (more rules above 1,000 persons)** - Who is notified: Office of the Attorney General. (Va. Code § 18.2-186.6(B), (E))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [va] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (Va. Code § 18.2-186.6(B), (E))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [vt] `clock_model:` **fixed-clock** - Individuals: Most expedient time possible, no later than 45 days after discovery or notification. Regulator (Attorney General, or the Department of Financial Regulation for regulated entities): Preliminary notice within 14 business days of discovery or of notice to consumers, whichever is sooner. Recorded as 14 calendar days (336 hours), which is never later than 14 business days. (9 V.S.A. § 2435(b)(1), (b)(3)(A)-(B))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [vt] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (9 V.S.A. § 2435(b)(1), (b)(3)(A)-(B))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [vt] `threshold:` **Regulator notice: every breach** - Who is notified: Attorney General, or the Department of Financial Regulation for regulated entities. (9 V.S.A. § 2435(b)(1), (b)(3)(A)-(B))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [vt] `threshold_kind:` **any** - Regulator notice for every breach that requires notice to individuals (or every breach). (9 V.S.A. § 2435(b)(1), (b)(3)(A)-(B))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [vt] `stage notification -> individuals` (trigger + **1080 h**) - Most expedient time possible, no later than 45 days after discovery or notification. (9 V.S.A. § 2435(b)(1), (b)(3)(A)-(B))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [vt] `authority_deadline_hours:` **336** - Preliminary notice within 14 business days of discovery or of notice to consumers, whichever is sooner. Recorded as 14 calendar days (336 hours), which is never later than 14 business days. (9 V.S.A. § 2435(b)(1), (b)(3)(A)-(B))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [vt] `stage preliminary -> authority` (trigger + **336 h**) - Preliminary notice within 14 business days of discovery or of notice to consumers, whichever is sooner. Recorded as 14 calendar days (336 hours), which is never later than 14 business days. (9 V.S.A. § 2435(b)(1), (b)(3)(A)-(B))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wa] `clock_model:` **fixed-clock** - Individuals: Within 30 calendar days of discovery. Regulator (Attorney General): No more than 30 days after discovery. (RCW 19.255.010(7)-(8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wa] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (RCW 19.255.010(7)-(8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wa] `threshold:` **Regulator notice: more than 500 Washington residents** - Who is notified: Attorney General. (RCW 19.255.010(7)-(8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wa] `threshold_kind:` **scale** - Regulator notice turns on a headcount; the regulator clock is recorded as conditional. (RCW 19.255.010(7)-(8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wa] `stage notification -> individuals` (trigger + **720 h**) - Within 30 calendar days of discovery. (RCW 19.255.010(7)-(8))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wa] `authority_deadline_hours:` **720** - No more than 30 days after discovery. (RCW 19.255.010(7)-(8))  
  <sub>from 2026-01-01 · binds only above a scale threshold - conditional tier, not the baseline floor · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wi] `clock_model:` **fixed-clock** - Individuals: Within a reasonable time, not exceeding 45 days after learning of the breach. Regulator (none): No regulator notice. (Wis. Stat. § 134.98(3)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wi] `clock_start:` **discovery** - Recorded from the statute's wording for the individuals' deadline. (Wis. Stat. § 134.98(3)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wi] `threshold:` **Regulator notice: no regulator notice** - Who is notified: none. (Wis. Stat. § 134.98(3)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wi] `stage notification -> individuals` (trigger + **1080 h**) - Within a reasonable time, not exceeding 45 days after learning of the breach. (Wis. Stat. § 134.98(3)(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wv] `clock_model:` **promptness-standard** - Individuals: Without unreasonable delay. Regulator (none): No regulator notice. (W. Va. Code § 46A-2A-102(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wv] `threshold:` **Regulator notice: no regulator notice** - Who is notified: none. (W. Va. Code § 46A-2A-102(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wy] `clock_model:` **promptness-standard** - Individuals: Most expedient time possible and without unreasonable delay. Regulator (none): No regulator notice. (Wyo. Stat. § 40-12-502(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [wy] `threshold:` **Regulator notice: no regulator notice** - Who is notified: none. (Wyo. Stat. § 40-12-502(a))  
  <sub>from 2026-01-01 · [secondary](https://privacyrights.org/sites/default/files/2026-01/PrivacyRightsClearinghouse_DataBreachNotificationLaws_2026.pdf), 2026-12-13</sub>
- [de] `authority_deadline_hours:` **1440** - Within 60 days after determining the breach occurred (HB 381). Commentary differs on whether this reaches breaches of 500 or fewer residents; recorded for every breach, the reading that is never later. (6 Del. C. § 12B-102 as amended by HB 381)  
  <sub>from 2026-09-02 · [secondary](https://natlawreview.com/article/delaware-consumer-privacy-and-data-breach-law-updates), 2026-12-13</sub>
- [de] `stage notification -> authority` (trigger + **1440 h**) - Within 60 days after determining the breach occurred (HB 381). Commentary differs on whether this reaches breaches of 500 or fewer residents; recorded for every breach, the reading that is never later. (6 Del. C. § 12B-102 as amended by HB 381)  
  <sub>from 2026-09-02 · [secondary](https://natlawreview.com/article/delaware-consumer-privacy-and-data-breach-law-updates), 2026-12-13</sub>

## A9 - Children

*not populated*

## A10 - Cross-border transfer

*not populated*

## A11 - Security safeguards

*not populated*

## A12 - DPIA / PIA

*not populated*
