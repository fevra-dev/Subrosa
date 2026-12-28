# Subrosa Regulatory Normalization — Lessons

## A test that cannot show the fault will report that there is none
The plan for distorted hum had a test for "sampled without a filter", which moves sound above half the new sample rate to a wrong, lower pitch. Its recording had hum at 60, 120 and 180 Hz only, so nothing was high enough to move, and the test would have passed for ever (2026-12-28). With hum that does lie up there, 8 of 8 files that `scrub` passed could still be dated. The second case, clipping, was missed for another reason: the first attack added the hum up ten seconds at a time and saw nothing, while adding it up over the whole two minutes dated 4 of 5. Why it was dangerous: both would have been written down as "tried, no leak", and nobody looks again after that. Before believing a clean result, ask whether the input can contain the fault, and whether the measurement would see it if it did.

## A trace picked to fit the noise will always fit the noise
`scrub` tests its output with the trace it removed. When that trace came from the blind search, it had been chosen to fit every harmonic, noise included, so it "still matched" on the harmonics nobody had replaced: 3 of 6 recordings with no hum at all were refused (2026-12-28). Only data that had no part in the choice may judge it. What showed it was trying the true drift beside the extracted one: chance refuses both, a biased check refuses only its own.

## An exit code two checks share proves neither
The first tests for the self-check failed for the right reason, yet the exit code was already 3 from the search built the day before. With the self-check's verdict thrown away, every test on a leaking file of a normal length still passed; only the one on a 20 s clip failed. The fix was a file only the new check can catch: modulated hum on harmonics 6, 8 and 10, where the older search does not look.

## A new detector has to be run on our own output, not only on the outside world
On 2026-12-27 the new search for quiet mains hum passed every test it was planned with: it found hidden hum and stayed silent on plain noise. Then it was run on files our own tool had just cleaned, and it reported hum in some that never had any. The cleaner cuts a narrow band out and fills it with noise. That leaves a shallow dip on each side of the fill. The search judged "is this loud?" by comparing with the sound around it, and our dips had made that sound quieter. A steady musical note (G3) fooled it in a similar way, by raising the comparison on one side only. The fix was the same both times: the line must stand out from everything near it, including the band it sits in. Why it was dangerous: `scrub --always` would sometimes have refused a clean file, and people ignore a warning that is often wrong. The prototype's false-alarm test did not include files cleaned with `--always`, or a steady tone at that pitch. When two tools in one program meet, test the second on what the first produces, and ask what a "normal" comparison is made of.

## A defence tested only against an attacker who does not know about it proves nothing
On 2026-12-27 a random wander in playback speed looked like it hid the mains-hum trace completely: every leak fell to the level of a file with no hum. The attack was the old one, which assumed normal speed. An attacker who expected the wander followed the hum through all its harmonics, read its frequency to within 24 mHz, and could date 10-minute files again (ADR-0013). Why it matters: the first result was a clean table and would have shipped as a fix for people protecting sources. Test every defence against someone who has read its source code, before believing the good result. The better attack then turned out to be a better detector than the one in the tool.

## A date is not evidence — fourteen of sixteen migrated records were wrong on their stamp
Of the sixteen records migrated on 2026-11-12, fourteen had a change, a missing duty or an error their "Current as of" did not know about (only `ca-ab-bc-pipa` and `eu-dora` came through clean), including two stamped "verification pass": COPPA's Rule amendments called "proposed" three months after their compliance date, BIPA's per-scan damages two years after the legislature ended them, a Japanese amendment promulgated on the stamp day itself. None was a transcription error; each was a sweep that re-read what the record already said. Rule adopted (ADR-0004): currency is derived from dated, sourced checks, one per instrument and per watch; and every sweep must search for what it is *not* watching. Expect the remaining 14 prose records to be wrong at about the same rate.

## The overlay map was already a set of cells
The S3 "overlay map" looked like it needed its own override construct. It did not: "A8 → 60-day clock" is a cell on A8. Modelling S3 as ordinary cells that join the fold only when the trigger fires gave composition for free and made `floor --data health` a one-line change. When a new structure seems to need a new mechanism, check first whether it is an existing one with a condition on it.

## Reference code breaks its own ADR where the type system stops helping
ADR-0002 rule 5 said key material never crosses the API as bare `[u8; N]`; both key types had a by-value `from_bytes`. The rule was enforced by a Semgrep check on `Debug` derives and logging, which is where the author was looking; `Copy` semantics were not on the list. A `deny_*` test that asserts the *caller's buffer* is wiped is what pins it.

## Sectoral laws compose as overlays, not parallels — and they're where ARCH-MANDATES lives
The operator-approved S0–S5 profile models sectoral laws as modifiers on omnibus floors (S3 map), keeping floor/conflict derivations composable. Payoff was immediate: the profile surfaced two more ARCH-MANDATES instances (BIPA § 15(c) profit ban; COPPA's non-bypassable no-PI age gate) and the cleanest dissolution argument in the suite — BIPA's entire class-action exposure collapses under on-device biometric matching. Sectoral statutes, being single-purpose, state architectural requirements more directly than omnibus ones.

## The long tail strengthened the thesis instead of just widening coverage
Tier-3 was expected to be rote fan-out; instead it held the four strongest pro-architecture statutes in the whole set — AU APP 2 *mandates offering* anonymity, APPI's 仮名加工/匿名加工 ladder statutorily rewards the suite's own remediation vocabulary, KR PIPA makes P5/P6/crypto-erasure statutory (Arts. 3(7)/23/21), and DPDPA § 9's child-tracking ban is satisfiable only by architecture. Why it matters: the arch-rollup's claim ("architecture is the cheapest compliance program") gained direct statutory evidence — and the `ARCH-MANDATES` case (APP 2) exceeds the three-tag vocabulary, worth a tag-set note at the v1.1 bump. Also: strictness ≠ conflict — the Tier-3 scan moved six floors but added zero new register entries, only parties to C1/C3.

## Suite-internal citation doubts get flagged, never silently resolved
The suite states a 72-hour Law 25 breach clock in two files (citing "Art. 3.2 PPIPS"); the primary statute may phrase the duty as "promptly/with diligence." Also POPIA's regulator appears as "IOPA / IO" in one table but "Information Regulator (IR)" in the section text. Rule adopted: carry the sourced value with `[VERIFY — reason]`, keep the doubt visible. Silent correction breaks source-of-truth discipline; silent propagation launders a possible error into the canonical layer.

## Preserve existing P-mappings verbatim even where semantics look loose
`data-minimization--regulatory-reference.md` maps e.g. PIPEDA Cl. 4.9 (individual access) → P4, P6, which reads oddly against the strict P1–P7 definitions in `data-minimization.md` (P6 = Separation of Concerns). Design contract keeps the suite's mappings verbatim; reconciling mapping semantics is Phase-2 work (where the fix lands in the core with a log entry), not something to freelance during normalization.

## Enumerated field values are what made the schema survive three regime types
The axes generalize because each carries a typed enum (`basis_model`, `clock_model`, `sensitive_model`, `test_type`, `transfer_model`, `dpia_model`) instead of GDPR-shaped prose. CCPA's "no lawful basis at all" and PIPEDA's "no sensitive category list" become legal enum values, not special cases. Any future axis must ship with its enum or it will silently assume the GDPR shape.

## Sectoral laws are registered, not modeled
HIPAA/GLBA/COPPA/BIPA/FERPA/ePrivacy/NIS2/DORA/AI Act would need invented cells to fit the omnibus axes (no rights matrix, no omnibus basis model). Registered `SECTORAL` in the master; variant profile is a declared later-phase scope change, per the Phase-3 checkpoint.

## Tagging rule 1 prevents the cypherpunk tag from collapsing
Every obligation trivially dissolves for data never collected, so tags describe obligations for data the system *does* hold; the universal P1 dissolution is stated once in the master. Without this rule every cell reads ARCH-DISSOLVES and the tag carries zero information.

## No-source jurisdictions produce all-[UNVERIFIED] records by design
Malaysia PDPA has zero suite source. The record must say so in its header and tag every cell — a scaffold of flagged cells is the honest artifact; a clean-looking record would misrepresent verification status.

## Ground the orchestrator before fanning out — it's the fallback when subagents die
All 7 fan-out subagents failed instantly on a session limit. Recovery was cheap only because the orchestrator had already read every source section during Phase-1 grounding, so the Tier-2 scaffolds could be authored inline from held context with no re-reading. Pattern: do the grounding reads in the orchestrator *before* dispatching, even when delegation is the plan — parallelism then degrades to single-thread instead of to a stall.

## Grep presence-check is a usable verification floor when agent dispatch is unavailable
A fixed-string sweep of all concrete untagged values (63 penalty amounts, deadlines, section numbers) against the source files caught nothing loose: 61 PASS, 2 FAIL — and both FAILs were Malaysia cells already declared unsourced. This validates value *presence*, not context-match; the independent subagent verification pass is still owed (re-dispatch after the session-limit reset).

## The bidirectional conflict rule earned its keep on day one
Phase-2 reconciliation ran in BOTH directions immediately: `privacy-impact-assessment.md` held LGPD Art. 38 and Singapore PDPC-advisory facts the records had marked [UNVERIFIED] (subfile-wins → three record upgrades), while the same file's PIPL trigger row drifted from its own deeper reference (record-wins → subfile fixed). A one-directional "core always wins" rule would have destroyed real information; "records win unless the file is more specific — then fix the record" is the correct asymmetry.

## Session limits recur mid-phase — treat subagent fan-out as opportunistic, never load-bearing
The limit hit twice in one day (resets 2:40pm, then 7:50pm), killing 11 subagents total across both phases. The phase design that survives this: orchestrator grounds first, fans out opportunistically, and every subagent task must be inline-executable from held context. Standing debt: the independent context-match verification pass has now been deferred twice — run it as the first action of the next session.

## The flag-don't-fix discipline caught five real errors in the original suite
Outcome of the [VERIFY] ledger (resolved 6/6 by primary-source web research, 2026-07-05): the Law 25 72-hour clock was folklore (statute says *promptly*), the POPIA condition table was shifted across its whole range, LGPD's objection anchor was a duplicate, nFADP's "Art. 12" conflated the RoPA with Art. 23(4), the UAE AED 20M figure was uncorroborated — and Vietnam's entire instrument had been superseded (PDPL 91/2025, in force Jan 2026). Every one entered the taxonomy *flagged instead of asserted*, so no downstream artifact ever carried them as fact. Why it matters: normalization didn't just organize the suite — the flag-and-verify loop is what made a hand-authored legal reference falsifiable. Supersession risk (VN) argues for a currency-check cadence on all records, not just reform-watch notes.

## The [VERIFY] ledger is accumulating real Phase-2 reconciliation targets
Found during scaffolding, all flagged in-record rather than resolved: Law 25 72h breach clock (suite says fixed clock; primary may say "promptly/with diligence") · POPIA condition table's section numbering looks shifted vs the canonical Act (quality/openness/safeguards/participation) · POPIA regulator named "IOPA" in one table vs "Information Regulator" in section text · LGPD rights matrix maps both Access and Object to Art. 18(II). Phase 2's reconciliation step should work this ledger first.
