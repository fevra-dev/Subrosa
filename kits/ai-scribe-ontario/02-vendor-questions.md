# 2. Questions for the vendor

Send these by email and keep the replies: they are evidence for your PIA. A vendor that won't answer in writing has answered.

The vendor handles PHI on your behalf, so PHIPA limits it to using PHI only as needed to provide the service. It may not disclose it, and it must bind its staff to the same terms (PHIPA s. 10(4); O. Reg. 329/04 s. 6). The Commissioner expects detailed contracts covering use restrictions, security, breach reporting and audit rights.

## The questions

| # | Ask | A good answer | Walk away if |
|---|---|---|---|
| **Data use** | | | |
| 1 | Do you use my patients' audio, transcripts or notes to train or improve any model, yours or a third party's? | No, by contract, with no opt-out needed. | Yes, or "only de-identified", or opt-out only. Audio is almost never de-identifiable to PHIPA's standard. |
| 2 | Who else receives the data (subprocessors, AI model providers), and for what? | A named list, each bound to the same terms, with notice before changes. | "Trusted partners", with no list. |
| 3 | Do you use the data for anything besides producing my notes (analytics, marketing, product research)? | No. | Anything else. |
| **Where and how long** | | | |
| 4 | Where is the data processed and stored, by country? Does any of it leave Canada? | Named locations. If outside Canada, which country and why. | They don't know, or won't say. |
| 5 | How long do you keep the audio, the transcript and the draft note? | Audio deleted on processing or within a short, stated period. Everything deletable by me at any time. | Kept indefinitely, or "as long as needed". |
| 6 | When I delete, is it deleted from backups and from your subprocessors, and by when? | Yes, within a stated number of days, with confirmation on request. | Only hidden from view. |
| 7 | When I leave, can I export my notes, and do you then delete everything? | Export in a standard format; certified deletion. | No export, or no deletion. |
| **Security** | | | |
| 8 | Is the data encrypted in transit and at rest? Who on your staff can see it, and is that access logged? | Yes; access limited to named roles and logged. | Vague. |
| 9 | Do you support multi-factor sign-in? | Yes. | No. |
| 10 | Do you have an independent security assessment (SOC 2 Type II, ISO 27001) or a threat-risk assessment you can share? | Yes, current. | None. |
| **When things go wrong** | | | |
| 11 | Will you tell me of any breach, or any unauthorized access to my data, and how fast? | Yes, at the first reasonable opportunity, with a stated maximum (e.g. 24 to 72 hours), and with the details I need to notify patients. | No commitment, or only "as required by law". |
| 12 | Will you delete any recording on request, for example if one was made in error? | Yes, promptly, with confirmation. | No. |
| **Quality** | | | |
| 13 | How accurate is it, how is that measured, and how does it handle accents, multiple speakers and other languages? | Published figures and known limitations. | No figures. |
| 14 | Does it add anything not said in the session (inferred diagnoses, codes, suggestions)? Can I turn that off? | It's clearly marked as a suggestion, and it can be turned off. | It writes it into the note silently. |
| **Contract** | | | |
| 15 | Will you sign an agreement that reflects PHIPA, with the terms below? | Yes. Many health-sector vendors have a PHIPA-ready agreement. | Consumer terms of service only. |
| 16 | How will you tell me about changes to these terms or to subprocessors? | Advance written notice, with the right to leave and get deletion. | Changes by updating a web page. |

## Contract terms to insist on

The agreement, or the vendor's PHIPA addendum, should say each of these in words:

- [ ] Uses PHI only to provide the service to you; no other use; no sale.
- [ ] **No training or model improvement** on your patients' data, by the vendor or anyone else.
- [ ] No disclosure except to listed subprocessors bound to the same terms, with notice of changes.
- [ ] Staff bound by confidentiality; access limited and logged.
- [ ] Data location stated; any transfer outside Canada disclosed.
- [ ] Retention periods stated; deletion on your instruction, including backups, within a stated time, with confirmation.
- [ ] Breach and unauthorized-access notice to you at the first reasonable opportunity, with a stated maximum and the details you need.
- [ ] Cooperation with patient access and correction requests, and with any Commissioner review.
- [ ] Audit right, or current independent assessments supplied on request.
- [ ] Export and deletion when the contract ends.
- [ ] Advance notice of changes to terms or subprocessors.

## Sources

| Claim | Source | Grade |
|---|---|---|
| A supplier handling PHI for a custodian may use it only as needed for the service, may not disclose it, and must bind staff | PHIPA s. 10(4); O. Reg. 329/04 s. 6(1)-(4); Subrosa `taxonomy/data/ca-on-phipa.toml` (S2) | primary |
| IPC expects detailed contracts covering use restrictions, security, breach reporting and audit rights | [BLG summary](https://www.blg.com/en/insights/2026/02/what-health-organizations-need-to-know-about-the-new-ai-scribe-guidelines) of the IPC guidance | secondary |
| Terms to negotiate: limits on vendor access and use, retention and destruction, subcontractor controls, security, PHIPA-specific breach notification, monitoring | [Norton Rose Fulbright summary](https://www.nortonrosefulbright.com/en/insights/publications/2026/02/ontario-ipc-releases-new-guidance-on-ai-scribes-what-health-organizations-need-to-know) | secondary |
| Secondary use needs consent or de-identification to a very low re-identification risk; audio almost never meets that bar | [BLG summary](https://www.blg.com/en/insights/2026/02/what-health-organizations-need-to-know-about-the-new-ai-scribe-guidelines) | secondary |
| The IPC asks whether the custodian or vendor will retain recordings or transcripts, and whether PHI will be processed or stored outside Canada | IPC, *AI Scribes: Key Considerations for the Health Sector* (Jan 2026), as excerpted on ipc.on.ca | secondary (excerpt) |
