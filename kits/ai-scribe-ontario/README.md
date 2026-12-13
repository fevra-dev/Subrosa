# AI Scribe Kit for Ontario Sole Practitioners

**Free. CC BY 4.0. Not legal advice.**

A short, practical kit for a health practitioner in Ontario who works alone, or nearly alone, and wants to use an AI scribe: an app that listens to a session and drafts the clinical note. It is written for any regulated health professional in Ontario with no privacy officer and no IT department: physiotherapists, psychotherapists, chiropractors, dietitians, nurses in private practice, massage therapists and the rest. Document 7 sets out what each of the 26 health colleges adds. Examples from massage therapy are marked as such.

It turns three sources into steps you can follow in an afternoon:
- Ontario's health privacy law (PHIPA), from Subrosa's graded record `taxonomy/data/ca-on-phipa.toml`;
- the Information and Privacy Commissioner of Ontario's guidance *AI Scribes: Key Considerations for the Health Sector* (28 January 2026) and its checklist;
- your college's AI guidance and record-keeping rules, college by college, in document 7.

## The kit

| # | Document | What you get | Time |
|---|---|---|---|
| 1 | [Before you start](01-before-you-start.md) | Whether you may choose the tool at all, and five go/no-go questions | 10 min |
| 2 | [Questions for the vendor](02-vendor-questions.md) | 16 questions to email the vendor, with the answers to look for, and the contract terms to insist on | 30 min, plus the vendor's reply |
| 3 | [Privacy impact assessment](03-privacy-impact-assessment.md) | A two-page, fill-in PIA sized for one person | 45 min |
| 4 | [Patient notice and consent](04-patient-notice-and-consent.md) | A plain-language notice, a script, the opt-out, and how to record the answer | 15 min to adapt |
| 5 | [Every session](05-every-session.md) | The before, during and after routine, including deleting the audio | A one-page routine |
| 6 | [If something goes wrong](06-if-something-goes-wrong.md) | What PHIPA requires after a breach, in order, including the annual report | Keep it handy |
| 7 | [What your college says](07-your-college.md) | Each Ontario health college's AI guidance, what it adds to this kit, and a link | 5 min for your row |

Start by reading your row in document 7, then work through 1 to 6 in order. After that, the routine in document 5 is the part you use daily, and documents 2 and 3 get a fresh look once a year or whenever the vendor changes its terms.

## What the kit stands on

Four points carry most of the weight. Each document gives its sources.

1. **You stay responsible.** As a custodian you are accountable for the personal health information (PHI) the scribe handles, and a vendor that handles PHI for you may use it only to provide the service and may not disclose it (PHIPA s. 10(4); O. Reg. 329/04 s. 6).
2. **Ask first.** Custodians do not normally need consent to use a piece of technology, but the Commissioner's view is that for AI scribes "consent of individuals would generally be required". Patients who say no get the same care.
3. **The note is the record; the recording is a liability.** You must review the draft before you rely on it, because you sign for its accuracy. The guidance treats keeping recordings and transcripts outside the record as the exception. Once your reviewed note is saved, delete them.
4. **Using an unapproved scribe is itself a breach.** In a 2024 Ontario case, an AI note-taker that nobody had approved joined a virtual meeting and recorded seven patients' information. The Commissioner treated it as a reportable breach.

## How the claims are graded

Subrosa grades every claim by its source:
- **primary**: the statute, regulation or the Commissioner's or college's own text, read directly;
- **secondary**: a law firm's or other reputable summary of it.

The Commissioner's guidance PDF could not be read by our tools: the site blocks automated access. Claims about it are therefore graded **secondary**, from published summaries by Borden Ladner Gervais, Norton Rose Fulbright and McCarthy Tétrault, plus the excerpts the Commissioner's own pages show in search. Read the guidance yourself before relying on any line marked secondary. The links are in each document's sources.

## Related Subrosa tools

- `python3 tools/subrosa.py breach --discovered <time> --tz America/Toronto --markets on --data health` lists every breach-notification duty for an Ontario health incident, with sources (ADR-0012).
- `skills/privacy-impact-assessment/SKILL.md` is the full PIA workflow, if you outgrow document 3.
- `skills/metadata-hygiene/references/ai-tool-residue.md` explains where AI apps keep copies on your own devices.

## Not legal advice

This kit is general information, current to 13 December 2026. It is not legal advice and does not create a lawyer-client relationship. Rules change: check the Commissioner's guidance and your college's current standards, and ask your college's practice advisor, your professional association or a lawyer about your situation.
