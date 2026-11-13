# Contributing to Subrosa

The most useful contribution is a correction: a fact in a record that is wrong, out of date, or resting on a weak source. The second is a new record. Both follow the same rule.

**The rule:** nothing goes into a record unless you read it somewhere you can link, on a date you can state. No value from memory, and no value copied from another row of this suite.

Not legal advice, and contributions are not either. Records describe what a source says.

## Setup

Python 3.11 or later, standard library only. No install step.

```
python3 tools/subrosa.py check        # validate every record
python3 tools/subrosa.py status       # depth and evidence census per record
python3 tools/subrosa.py sweep        # what is overdue for a re-check
python3 -m unittest discover -s tools/tests
python3 tools/validate.py             # everything CI runs
```

## Fix or update a fact

1. Open `taxonomy/data/<record>.toml` and find the cell (`axis` + `field`).
2. Change the `value`. Set `cite` to the provision, `source` to the URL you read, `checked` to today, and `evidence`:
   - `primary`: the statute, regulation or regulator's own text.
   - `secondary`: a law-firm note, a commentary, a reproduction you could not check against the official text.
   - Do not write `suite`. That grade marks facts inherited from the suite's older prose and is only ever replaced.
3. If you are unsure, say so in `doubt`. A flagged cell is honest; an unflagged guess is not.
4. If the old value was wrong rather than superseded, add a line to `.fable/reconciliation-log.md` saying what was wrong and how you know.
5. Run `python3 tools/subrosa.py render` and commit the regenerated pages with the data.

A law that changes on a known date is not an edit to the current cell. Add an `[[instrument]]` with its dates and attach the new cell to it; the engine works out when it applies. A bill gets `introduced` only, so it can never move the floor.

## Add a record

```
python3 tools/subrosa.py new nz-privacy-act \
  --title "New Zealand - Privacy Act" \
  --instrument "Privacy Act 2020" \
  --source https://www.legislation.govt.nz/... \
  --in-force 2020-12-01
```

This writes a file with one instrument and an empty cell for each of the 18 required fields. Then:

1. Fill the cells you can source. Leave the rest empty; they show as *not located*, which is a true statement.
2. Where the regime has no such rule, write `absent = true` with a `text` saying so. Absent is an answer; empty is not.
3. Replace every `TODO`. `check` fails while one remains.
4. Add notes (`field = "note"`) for anything the typed fields cannot hold, tagged with an enforcement mode where you can defend one.
5. Add the registry row the command printed to `taxonomy/regulatory-taxonomy.md`.
6. `render`, `check`, tests, commit.

A sectoral law (health, children, finance) is an overlay: add `--sectoral --data health`. Fill the `[trigger]` text with the entity test a reader must confirm. If the law binds only part of a country, add the place to `[place]` in `taxonomy/schema.toml` and set `trigger.within`.

You do not need to touch the conflict register. A record joins a conflict through its cells. Run `python3 tools/subrosa.py conflicts` to see where yours landed, and say so in the pull request if a derived party looks wrong.

## What reviewers look for

- Every changed value has `source` and `checked`, and the source says what the cell says.
- `evidence = "primary"` only where the official text was read.
- No floor value moves without the pull request saying so. `python3 tools/subrosa.py diff` and the computed floor page show it.
- Generated pages are committed and match the data (CI checks this).
- No new dependency. Tooling is standard library only (ADR-0001).

## Changes that need the maintainer

These files are owner-reviewed (`.github/CODEOWNERS`): the schema, the engine, the tests, the conflict register, the export schema and the workflows. Changes to an enum, a join rule or a controlled vocabulary alter what every record means; open an issue first and expect an ADR.

## Code

The Rust crates under `code/` are unaudited reference primitives. Each must have a `# Preconditions` section, a `deny_*` negative test, and a `[package.metadata.subrosa]` block saying what it serves and what the surrounding system must still guarantee. A property only a deployed system can hold (retention scheduling, mediated reads, audit anchoring) is not a crate; see ADR-0002.

## Licence

Tooling and code are Apache-2.0. Taxonomy records and prose are CC BY 4.0. Contributions come in under the same licences as the files they touch. There is no contributor licence agreement.

Sign your commits off (`git commit -s`). The `Signed-off-by` line is your statement, under the [Developer Certificate of Origin 1.1](https://developercertificate.org/), that you wrote the change or have the right to submit it under those licences.
