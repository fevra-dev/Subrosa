# 3. Privacy impact assessment (one-person practice)

For an ordinary custodian, PHIPA does not require a PIA; it is best practice. But the Commissioner expects one before an AI scribe is introduced, and an update whenever the purpose, the system or the risks change. This version fits on two pages. Copy it, fill it in, date it, keep it with your vendor's written answers.

---

**Practice:** ____________________ **Custodian (you):** ____________________ **Date:** __________ **Next review:** __________

## A. What and why

| | |
|---|---|
| Tool and plan/version | |
| What it does in my practice (e.g. "drafts my SOAP note from the session audio") | |
| Why I need it (time saved, what I tried instead) | |
| Sessions it will be used in (all, in-person only, not for certain patients or topics) | |

## B. The information

| | |
|---|---|
| What is captured (audio, transcript, draft note, other) | |
| Whose voices (patient, me, others in the room) | |
| Where each is stored, and in which country (vendor answer 4) | |
| How long each is kept (vendor answer 5), and when I delete it | |
| What goes into my clinical record (the reviewed note only?) | |
| Who can access it (me; vendor staff, logged; subprocessors) | |

## C. Authority and consent

- [ ] Collecting this is reasonably necessary, and nothing less would serve (PHIPA s. 30).
- [ ] I ask each patient and record the answer (document 4).
- [ ] A patient who says no gets the same care, and the scribe stays off.
- [ ] No use of my patients' data for training or anything else (contract, document 2).

## D. Risks and what I do about them

Score each L, M or H for likelihood and for impact, then write your control.

| Risk | Likelihood | Impact | My control |
|---|---|---|---|
| The note contains an error or something not said (hallucination) | | | I review and correct every note before saving |
| Audio or transcript kept longer than needed | | | Delete after saving the note; vendor retention ≤ ___ days |
| Vendor breach or unauthorized access | | | Contract notice ≤ ___ h; vendor assessment on file |
| Data used to train models | | | Contractual prohibition |
| Data stored or processed outside Canada | | | Disclosed to patients in the notice; contract terms |
| Phone or laptop lost or stolen | | | Device encryption, lock screen, MFA, remote wipe |
| Other people's voices captured (family, interpreter) | | | Ask them too, or pause |
| Recording of a sensitive disclosure the patient didn't expect | | | Pause on request; offer to delete the session |
| App records outside sessions (left running) | | | End recording before the patient leaves |
| Scribe joins a virtual session uninvited | | | Waiting room on; only my approved app |
| Vendor changes its terms | | | Notice clause; yearly review |

## E. Patient rights

- [ ] I can find and provide a patient's records within 30 days of a request, including any audio or transcript I still hold (PHIPA ss. 52, 54).
- [ ] I can correct a note on request, or record a statement of disagreement (s. 55).
- [ ] My public statement of information practices mentions the scribe (s. 16; document 4).

## F. Decision

- [ ] Go
- [ ] Go with conditions: ______________________
- [ ] No go

Reason: ______________________________________________ Signed: __________________

## Sources

| Claim | Source | Grade |
|---|---|---|
| For ordinary custodians a PIA is best practice, not law | O. Reg. 329/04 s. 6(2)-(3); Subrosa `taxonomy/data/ca-on-phipa.toml` (A12) | primary |
| IPC expects a PIA before introducing an AI scribe, updated when purposes, systems or risks change | [Norton Rose Fulbright](https://www.nortonrosefulbright.com/en/insights/publications/2026/02/ontario-ipc-releases-new-guidance-on-ai-scribes-what-health-organizations-need-to-know) and [Aird & Berlis](https://www.airdberlis.com/insights/publications/publication/the-rise-of-ai-scribes--balancing-efficiency-with-privacy-in-canadian-health-care) summaries | secondary |
| Necessity and proportionality test | PHIPA s. 30(1)-(3) (A3) | primary |
| Access and correction within 30 days, one 30-day extension | PHIPA ss. 52(1), 54(1)-(4), 55 (A6) | primary |
| Written public statement of information practices | PHIPA s. 16 (not yet a Subrosa cell: read the Act) | primary, not yet in the record |
