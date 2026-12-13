# 6. If something goes wrong

Examples: your phone with the scribe app is stolen; the vendor reports a breach; a recording was made without consent; the app recorded a session you thought was off; an uninvited note-taker joined a virtual session; you find a recording you were meant to have deleted, sent to the wrong person.

PHIPA treats any theft or loss, or any unauthorized use or disclosure, of PHI as something you must act on. There is no fixed number of hours; the test is the "first reasonable opportunity". Move quickly anyway.

## In order

**1. Contain it (now).**
- Stop the recording, revoke the app's access, change the passwords, remote-wipe the lost device.
- Ask the vendor, in writing, to delete what was captured, and to confirm. Ask the same of anyone who received it by mistake.

**2. Write down what happened (today).** Record when you found out, what PHI was involved, how many patients and who they are, what you did, and when. Keep it, because you will need it for steps 3 to 5.

**3. Tell the patients (at the first reasonable opportunity).** Notify each affected patient. The notice must say that they have the right to complain to the Information and Privacy Commissioner of Ontario.

**4. Tell the Commissioner, if a prescribed circumstance applies (at the first reasonable opportunity).** Report to the IPC where, among other things:
- you believe the PHI was used or disclosed by someone who knew or ought to have known they had no authority;
- it was stolen;
- it was, or will be, misused after the first breach;
- it is part of a pattern of similar breaches;
- it is something you must report to your college;
- or you judge it significant, weighing sensitivity, volume, how many people are affected, and whether more than one custodian or agent was involved.

When in doubt, call the IPC.

**5. Check your college.** Some events must also be reported to your regulatory college, and that is itself one of the circumstances in step 4.

**6. Count it for the annual report.** Every custodian files an annual statistical report with the Commissioner, **by March 1**, counting the previous year's thefts, losses and unauthorized uses and disclosures. Put a reminder in your calendar now, even if you expect the count to be zero.

**7. Fix the cause.** Update your PIA, policy and routine (documents 1, 3 and 5), and record what you changed.

## Get the list with sources

Subrosa can list every breach-notification duty for an incident, with the statutory anchors:

```
python3 tools/subrosa.py breach --discovered 2027-01-12T15:30 --tz America/Toronto --markets on --data health
```

It prints PHIPA (no fixed number: "first reasonable opportunity") and any changes ahead. It also prints PIPEDA, the federal law, because Ontario is in Canada. For PHI handled within Ontario, a PHIPA custodian is generally governed by PHIPA instead; confirm with your college or a lawyer if you also work across provincial borders. It does not decide whether your incident is notifiable; that part is yours.

## Sources

| Claim | Source | Grade |
|---|---|---|
| Notify individuals at the first reasonable opportunity, including the right to complain; Commissioner notice where a prescribed circumstance exists; no fixed clock | PHIPA s. 12(2)-(4); O. Reg. 329/04 ss. 6.3, 6.4; Subrosa `taxonomy/data/ca-on-phipa.toml` (A8) | primary |
| The seven prescribed circumstances, including College-reportable events and significance | O. Reg. 329/04 s. 6.3(1) (A8 threshold) | primary |
| Annual statistical report by March 1 | O. Reg. 329/04 s. 6.4 (A8) | primary |
| Request deletion of PHI retained by the AI tool; contact third parties immediately; update the breach protocol | IPC recommendations in the 2024 case, per the [McCarthy Tétrault summary](https://www.mccarthy.ca/en/insights/blogs/techlex/ai-scribes-and-privacy-risks-balancing-convenience-patient-rights-and-legal-obligations) | secondary |
