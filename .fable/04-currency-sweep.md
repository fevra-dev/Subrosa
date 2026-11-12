# Prompt — Phase 4: Currency Sweep (recurring)

**Target:** a fresh agent session with web search, working in a clone of this repo.
**Run:** whenever the `Currency sweep due` issue is open, and at least once a quarter.
**Why this exists:** on 2026-11-12 eight records were found wrong on the day they had been stamped current (`.fable/reconciliation-log.md`). Every one of those misses was a sweep that updated a date without finding the change. This protocol makes the date a by-product of evidence.

Paste everything below the line.

---

You are running a currency sweep on Subrosa's structured regulatory records. Read `adr/0004-structured-cell-taxonomy.md` and `.fable/lessons.md` first.

**Start:** run `python3 tools/subrosa.py sweep`. That agenda is your whole worklist: overdue items, commencements coming up, every instrument and watch oldest first, flagged cells.

**For each instrument and watch on the agenda, oldest first:**

1. Answer its question from a source you open in this session. Prefer the primary source (official gazette, legislature bill page, regulator page, consolidated statute). A firm note is acceptable only as `secondary`.
2. **Search for what you are not watching.** For every in-force instrument run at least one query of the form "<statute name> amendment <current year>" and one for the regulator's news page. The misses in the log were all changes nobody had a watch for.
3. Then edit `taxonomy/data/<id>.toml`:
   - nothing changed → update that entry's `checked`, `source`, and (for a watch) `finding` to say what you read and its date;
   - a bill appeared → add an `[[instrument]]` with `introduced`, and *proposed* cells for what it would change;
   - a bill passed → add `enacted`; give its cells `from`, or `from_by` if commencement is not fixed;
   - a commencement date was fixed → replace `from_by` with `from`;
   - a value changed → close the old cell with `until` and add the new one with `from`. Never overwrite a value in place;
   - a bill died → set `died`.
4. If you could not open a source that answers the question, **leave `checked` alone** and say so in `finding`. A stale date is a true statement; a fresh date with no reading behind it is the defect this protocol exists to stop.

**Rules:**

- Never set `checked` to today unless you read the `source` today.
- Never promote `evidence` on the strength of your own recall. Recall is `evidence = "none"`.
- Two sources disagree → keep the better-sourced value, record the disagreement in `doubt`.
- Do not touch the generated `taxonomy/regulatory-taxonomy--*.md` pages by hand.

**Finish:**

1. `python3 tools/subrosa.py render && python3 tools/validate.py && python3 -m unittest discover -s tools/tests`
2. `python3 tools/subrosa.py floor` - if any floor value or setter changed, say so first in your report and update `taxonomy/regulatory-taxonomy--floor.md` and `--conflicts.md` to match.
3. Append a dated entry to `.fable/reconciliation-log.md`: what changed, what was checked and found unchanged, and **what you did not manage to check**.
4. Open a PR. Its description leads with changes to the law, then weak checks, then unchecked items.
