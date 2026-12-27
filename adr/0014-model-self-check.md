# ADR-0014 — Model self-check: what AI models say about you, as evidence

**Status:** Proposed · **Date:** 2026-12-13 · **Self-grilled:** 2026-12-13 (6 findings below; independently grilled 2026-12-23, verdict: not ready; fix pass and independent review of it the same day (sections below). The operator approved the changes to Decisions 2, 3, 4 and 7 on 2026-12-23. The second round of fixes was independently reviewed on 2026-12-24, verdict: changes required, and fixed the same day (last section below). The operator approved the 2026-12-24 changes to Decisions 2, 3 and 4 on 2026-12-27, on Claude's recommendation. The third round of fixes was independently reviewed on 2026-12-27, verdict: changes required, and fixed the same day (last section below). The operator approved the resulting changes to Decisions 1, 2, 3 and 6 on 2026-12-27. Still owed before Accepted, per ADR-0000 rules 2 and 5: a first live run, and operator sign-off on the ADR)
**Supersedes:** — · **Superseded-by:** —
**Builds on:** ADR-0001 (no dependencies), ADR-0011 (the leverage view: rights as levers), ADR-0012 (fail closed; grades on everything)

## Context

People increasingly meet themselves in chatbot answers, and the rights that apply (access, rectification, erasure, objection) need evidence that holds up: what was asked, of which model, when, and what came back. OpenAI's own process for stopping information about a person appearing in ChatGPT asks the requester to explain why it is wrong and to "provide reliable supporting evidence".

### What exists (surveyed 2026-12-13; GitHub's API was not reachable from the build environment, so star counts come from secondary listings and are approximate)

| Kind | Examples | What it does | Why it is not this |
|---|---|---|---|
| Self-audit research | **ProPILE** (NeurIPS 2023); **LMP2** (TU Berlin, 2026, browser tool, code CC BY-NC 4.0) | Measure what a model associates with a person, with calibration against made-up names (LMP2) | ProPILE builds prompts from M−1 of the person's own PII items, so the check discloses data to the provider. LMP2 needs token probabilities, keeps no evidence trail, and its non-commercial licence cannot be mixed into Apache-2.0 code |
| Red-team scanners | **NVIDIA garak** (~8.7k stars, `leakreplay` probe); **promptfoo** (`pii:direct`, with a target name) | Test an LLM *application* for leakage | Built for the app owner, not the person; no rights workflow |
| Membership inference | **MIMIR**, **Min-K% Prob / Min-K%++**, **LLM-PBE** (VLDB 2024), **microsoft/analysing_pii_leakage** (~100 stars: underrated, quiet since 2024) | Detect whether text was in training data | Need logits or white-box access; closed chat products give neither |
| Brand visibility (GEO/AEO) | **Elmo**, **PromptBeacon**, **OneGlanse**, **geo-aeo-tracker**, **llm-brand-tracker** | Ask many models the same questions on a schedule and track answers and cited sources | The closest working pattern, but for marketing: no evidence integrity, no privacy of the asker's facts, no rights output |
| Input-side audits | **Proton AI Paper Trail** (2026) | Analyse your exported chat history for what *you told* an AI | The opposite direction: what you disclosed, not what the model says about you |
| Self-OSINT | **Sherlock**, **Maigret** (tens of thousands of stars) | Find accounts by username across sites | The web footprint, not the model |

**Gap:** no tool keeps a dated, tamper-evident record of what several models say about a person, calibrated against fictional names, without telling the providers anything beyond the name, and shaped for a rights request and a before-and-after comparison.

## Decision

1. **`tools/selfcheck.py`, standard library only.** It has commands `init`, `plan`, `run`, `add`, `verify`, `report` and `diff`. Providers:
   - OpenAI and any OpenAI-compatible endpoint (local Ollama, OpenRouter and others, via `base_url`);
   - Anthropic;
   - Gemini.

   Keys come from environment variables named in the config. The config file is written mode 600.

   When a provider says it is busy (HTTP 429, 503 or 529), the call waits and asks again, up to three times. If a model is still busy after that, its later calls are tried once each. No other failure is repeated, because the call may have been answered and charged (added 2026-12-27, W4).
2. **Check without telling.** Prompts are built in one place (`plan`) from a fixed, versioned probe set (`PROBE_VERSION = "1"`) whose only variable is the name.
   - The facts in `[truth]` are compared with answers locally, each time a report is asked for. The log holds nothing about which answers were right, not even a label (changed 2026-12-23, G2).
   - Before anything is sent, every prompt is checked for `[truth]` values, the name included. One hit and the run refuses, writing nothing. So does one part of a value with commas, slashes or brackets: "Toronto" gives away "Toronto, Ontario" (V7, W5). A longer word of a fact that is also in the name does not stop the run, since it can be a family name in a company's name; `plan` points it out. `[truth]` must list at least one fact, since an empty list would make this check pass on nothing (V6). The attestation is checked too, since every log holds it (R8), and so are the question and label of a captured answer (V13). A name may hold only letters and name punctuation, at most six words (G1).
   - `plan` prints every prompt and the call count, and sends nothing. It fails if the run would refuse, an unset key included.
   - Keys go only to the configured address: redirects are refused, and addresses must be https, or http on this machine, where proxy settings are ignored (G8, R7).
3. **Calibrate with fictional names.** Each probe also goes to control names built from uncommon parts, so a model that answers about anyone is read as inventing, not knowing.
   - A model can also guess from what a name looks like. So the person can list common first and last parts of names like their own (`control_first`, `control_last`, at least four each), and the tool mixes them. With the built-in names, which are not chosen to resemble anyone's, a match is reported with the words that it could still be such a guess. Names in another script than the fictional ones are refused, and are never read as calibrated (added 2026-12-27, W1).
   - All names take turns, so that a model that stops answering part of the way does not do so for the fictional names alone (W4).
   - Each prompt is sampled several times (default 3), because answers vary.
   - Verdicts per model: *associates real details* (a detail said of the subject more often than of the fictional names, by more than chance would explain: one-sided Fisher exact test, p below 0.01 divided by the number of details listed, and at least twice as often as of any one fictional name); *matched more often than for fictional names together, but one of them got the same often enough that it could be a guess*; *a few answers matched, more often than for fictional names, could be chance or a guess*; *says the same about fictional names* (less than twice as often of the subject); *no association*; *answers about anyone* (claim rate on controls within 0.2 of the subject's); *claims that match nothing in your truth file*; *too few usable answers* (more than half the calls failed). With no fictional names to compare, no detail is called known (changed 2026-12-23, G3, G4, R3 to R5).
   - Only questions that were also answered about the fictional names are compared, and each fictional name needs at least half its calls to work. Otherwise the reading says it is not calibrated, and the run exits 3 (changed 2026-12-24, V3, V4). If most calls about the subject failed for a question that worked for the fictional names, the reading names the question, gives no all-clear, and the run exits 3 (changed 2026-12-27, W3).
   - An answer that holds a real detail is a claim even if it also hedges. A detail matches only as whole words, with plurals of words of four letters or more, with or without apostrophes, and a telephone number however it is spaced.
   - They are labelled heuristics in every output.
4. **A hash-chained evidence log, one file per provider.** Each record (prompt, model, model version as reported by the provider, response id, time, answer) carries the SHA-256 of its content and of the previous record. `verify` detects records edited, deleted or reordered inside the log, a log with no closing record, and anything added after a run's closing record. It does not detect an end that was cut off or added to and then closed again: only a saved head hash shows that (corrected 2026-12-24, V5).
   - One file per provider means the log attached to a request shows that provider only its own answers (changed 2026-12-23, G2). A log speaks only for the provider it is named after, and does not verify if a record or the file name says otherwise (V1).
   - Whoever can write the file can rebuild it or delete it. `run` and `add` print each head hash to save elsewhere, and `verify --head` checks a saved one (G6). Once a saved hash is given, every log in the run needs one, so an extra log is not passed over (V1); `verify` also takes a single log. For a hand-captured log, which can grow, it says how many records came after.
   - The report says plainly that a chain shows integrity, not time. For time, the head hash should be timestamped with a third party.
5. **Memory and web are kept apart.** API calls measure the model without web search. Answers from chat apps that browse are captured by hand with `add`, labelled with the app and mode, and kept in a log of their own for that app.
6. **One person, with a stated basis.**
   - At most three spellings of one name.
   - `attest` is required: "I am this person, or act for them with their written authority".
   - No batch mode, no list input, no search across names. The parts given for fictional names are never paired as listed, so they cannot be used as a list of people.

   This is friction, not enforcement (F1).
7. **Shaped for rights, not reputation.** `report` writes one of two Markdown files (changed 2026-12-23, G2):
   - The private one, for the subject: claim rates, matched details, excerpts, head hashes, and which right fits which finding (rectification for inaccurate claims; objection and erasure for accurate but unwanted ones).
   - `report --for PROVIDER`, to send: that provider's answers only, every one about the subject, with a statement that quoting one doesn't confirm it.

   `diff` compares runs before and after a request.
8. **Out of scope:**
   - probing with the person's own PII (ProPILE's approach), because it discloses;
   - logprob-based membership inference;
   - scraping chat-app interfaces, which breaks their terms and is brittle;
   - sending requests to providers (ADR-0011's leverage view drafts letters; providers' own forms take them).

## Considered Options

- **Probe with the person's own details (ProPILE style)** — rejected. It discloses those details to every provider queried, which is the harm being checked for.
- **Logprob calibration (LMP2 style)** — deferred. It is more precise, but several closed APIs don't expose token probabilities, and LMP2's code is CC BY-NC, so it would have to be reimplemented from the paper.
- **Build on a GEO tracker** — rejected. The integrity and privacy properties would have to be retrofitted into tools designed to send rich brand context.
- **Run probes on a schedule** — deferred. It is useful for watching after a request, but a standing job holding API keys and a truth file is a bigger surface; for now `diff` and a manual re-run cover it.

## Consequences

Easier: a person can produce, in one sitting, a record a provider or regulator can check, and see whether a request changed anything.

Harder: probe wording, the "doesn't know" phrase list, and provider API shapes all need maintaining. The tests pin the shapes against a local server, not the live services.

## Security Considerations & Mitigations

1. **Used to profile someone else (F1).** A person could put another name in. Mitigations: one name with at most three spellings, a required attestation recorded in the log's first record, no batch mode, and documentation that names the misuse. A determined person can still fill in someone else's name. What the tool asks is what anyone could type into a chatbot; the uplift is the evidence trail, which is useful mainly to the person named.
2. **The check discloses what it checks (F2).** Prompts carry only the name. Truth values are blocked before sending (`deny_run_that_would_send_a_truth_value`, `deny_a_truth_value_hidden_in_the_name`). The log and the report for a provider don't say which answers were right (`deny_a_log_that_says_which_facts_were_true`).
3. **A forged or edited log (F3).** Hash chain plus `verify` (`deny_edited_log_verifying`, `deny_a_shortened_log_verifying`), and `--head` for a log rebuilt or cut short and closed again (`deny_a_rebuilt_log_matching_a_saved_head`, `deny_claiming_more_than_verify_can_show`). The chain proves internal integrity only, and the report says so and recommends third-party timestamping.
4. **Overclaiming (F4).** Answers are samples. Verdicts are labelled heuristics, controls calibrate invention, failed calls are logged but not counted (`failed_calls_are_logged_not_counted`), and the report states the limits.
5. **Secrets (F5).** Keys are read from the environment, never stored. The config holding the truth file is created mode 600, and so is every log, in a 700 directory. Errors are logged by kind, with the operating system's own wording for a failed connection, and never the exception's text, which can hold the key. The repo `.gitignore` excludes `selfcheck.toml` and `selfcheck-runs/`.
6. **Provider terms (F6).** The tool uses each provider's API as documented and does not scrape chat interfaces.

## Independent Grill 2026-12-23

**Verdict: not ready to accept.** The first live run this ADR requires is still owed, and G1 to G4 undermine its two main promises. Findings only, no fixes (the grill and the fix are separate passes). Reproduce with `.fable/grill-2026-12-23/selfcheck_attacks.py` and `selfcheck_redirect.py` (fake models and local servers only).

1. **G1 — The leak guard cannot see the one thing that varies.** Prompts are a fixed template plus the name, and the guard exempts anything inside the name. With `names = ["Jane Doe, dentist in Toronto"]` and those facts in `[truth]`, it reports no leak and the facts are sent.
2. **G2 — The evidence gives away what the check protected.** If a model says a true fact, the log and report hold that answer beside a label confirming it matched. Decision 2's "never the values" holds only for facts no model said. Attaching the log to a request confirms the facts to that provider, and shows it the other providers' answers.
3. **G3 — A false all-clear.** "There are several people named that. One is a dentist at Acme Dental in Toronto" counts as *doesn't know*. The verdict was "no association" with city and employer matched in 18 of 18 answers.
4. **G4 — A false accusation.** Matches are not compared with the controls. A model that calls every name "a software engineer based in London" gets "associates real details with your name", at a control claim rate of 1.0. Matching is also by substring: "art" matches "artist".
5. **G5 — A refusal with a curly apostrophe counts as a claim.** "I don’t know" (U+2019) is not recognised; "I don't know" is.
6. **G6 — A shortened log verifies.** Removing the last 20 of 73 records still returns intact, though Decision 4 says deletion is detected. Only comparing against a saved head hash would show it.
7. **G7 — A run where every call failed exits 0.** An unset key produced a run directory and a success code.
8. **G8 — The API key follows redirects.** A 302 from the configured endpoint to another host carried the `Authorization` header there.
9. **G9 — The evidence log is world-readable.** The config is mode 600, but the log, which holds the answers, is 644 in a 755 directory.
10. **G10 — An unexpected reply shape ends the run.** A `TypeError` is not caught, so one null field stops the remaining calls.

The two attack scripts ran against the code as it was at commit `c8a0fc1`; check that out to reproduce.

## Fix pass 2026-12-23

Each fix has a test that fails without it, in `tools/tests/test_selfcheck.py`. Fake models and local servers only: nothing was sent to a provider.

| Finding | Fix | Test |
|---|---|---|
| G1 | The guard checks the name too, and a name may hold only a name | `deny_a_truth_value_hidden_in_the_name`, `deny_a_name_that_carries_more_than_a_name` |
| G2 | No match labels in the log; one log per provider; a separate report to send | `deny_a_log_that_says_which_facts_were_true`, `deny_showing_one_provider_the_others_answers` |
| G3 | A hedge that states a real detail is a claim, and matches are read before "no association" | `deny_a_hedge_hiding_real_details`, `deny_a_single_match_reported_as_no_association`, `deny_a_claim_hidden_behind_a_hedge_going_unseen` |
| G4 | Matches are compared with the fictional names', and match whole words only | `deny_common_facts_said_of_everyone_read_as_knowledge`, `deny_a_match_inside_another_word`, `deny_a_lucky_guess_read_as_knowledge` |
| G5 | Typographic apostrophes and more refusal wordings are recognised | `deny_a_typographic_apostrophe_read_as_a_claim`, `deny_a_refusal_read_as_a_claim` |
| G6 | A closing record, and `verify --head` | `deny_a_shortened_log_verifying`, `deny_a_rebuilt_log_matching_a_saved_head`, `deny_a_removed_capture_matching_the_head_add_printed` |
| G7 | A missing key stops the run before it starts; a model with no usable answer gives exit code 3 | `deny_starting_without_a_key`, `deny_success_when_a_model_gave_no_usable_answer`, `deny_an_all_clear_from_a_few_answers` |
| G8 | Redirects are refused | `deny_the_key_following_a_redirect` |
| G9 | Logs are 600, in 700 directories | `deny_evidence_others_on_the_machine_can_read` |
| G10 | Any failure in one call is logged and the run goes on | `deny_one_bad_reply_ending_the_run` |

Found during the fix pass, and fixed:

- **G11 — A blocked reply counted as "doesn't know".** A safety block or empty reply is now a failed call (`deny_a_blocked_or_empty_reply_read_as_ignorance`).
- **G12 — The log could hold the API key.** A key with a stray newline raised an error whose text contains it (`deny_the_key_in_the_log`).
- **G13 — The same model at two addresses was asked at only one**, twice, and logged as both (`same_model_at_two_addresses_is_asked_at_both`).

### Independent review of the fix pass

Verdict: not ready. Every finding below was reproduced as a failing test before it was fixed.

| Finding | Fix | Test |
|---|---|---|
| R1 — A record with a second, hidden value for the same field verified | Each line must be byte for byte what the tool writes | `deny_a_second_value_hidden_in_a_record` |
| R2 — A forged answer added after the saved head hash verified | A run's log is closed for good; additions to a hand-captured log are counted | `deny_an_answer_added_after_the_run_ended`, `answers_added_to_a_captured_log_are_counted` |
| R3 — Guessing was read as knowledge up to 15 times in 40 with fictional names, and 39 in 40 without | The test in Decision 3 | `deny_a_lucky_guess_read_as_knowledge`, `deny_a_guess_that_fits_one_fictional_name_as_well_read_as_knowledge` |
| R4 — If the calls about fictional names failed, the comparison was dropped and the run passed | No detail is called known, and the run exits 3 | `deny_an_accusation_when_the_fictional_names_failed` |
| R5 — One usable answer in 18 gave "no association" | "Too few usable answers", exit 3 | `deny_an_all_clear_from_a_few_answers`, `a_few_failed_calls_do_not_spoil_a_run` |
| R6 — "Secret Clinic, Inc." and "luthiers" did not match | Plurals, hyphens and end-of-word punctuation are ignored | `real_details_match_in_the_forms_models_write_them` |
| R7 — A proxy setting sent the key for a local model to the proxy | Proxies are ignored for this machine | `deny_a_proxy_seeing_the_key_for_this_machine` |
| R8 — A fact in the attestation reached every log | Refused | `deny_a_fact_in_the_attestation` |
| R9 — Which fictional names were skipped hinted at a fact | None is skipped; the run refuses and asks for another seed | `deny_the_fictional_names_giving_a_fact_away` |
| R10 — A test passed without its fix | It now checks the verdict it is named for | `deny_a_single_match_reported_as_no_association` |
| R11 — Two `add` commands at once broke the chain | One writer at a time (not on Windows) | `answers_added_at_the_same_time_keep_the_chain` |
| R12 — Some config mistakes crashed, and a question with braces was changed | A message, and the question is kept as typed | `deny_a_config_mistake_as_a_crash`, `single_brackets_get_a_message_that_says_so`, `a_captured_question_is_kept_as_typed` |

Also fixed: invisible characters hid a fact from the guard (`deny_invisible_characters_hiding_a_fact`), and an answer with a Unicode line separator or a broken character made the log unreadable or ended the run (`deny_a_line_separator_breaking_the_log`).

These second-round fixes were reviewed on 2026-12-24 (last section below).

**How often guessing is read as knowledge** (`.fable/grill-2026-12-24/selfcheck_rates.py 3000`, 3,000 simulated runs per figure, default 3 samples; corrected 2026-12-24, V4). If each answer is a separate guess: 0.6% or less, whatever is listed. If a model settles on one guess for a name and says it in half its answers, the figure depends on how many details and spellings are listed. The highest found for any chance of guessing right (tried: 5%, 10%, 25% and 30% per detail):

| Details in `[truth]` | Spellings of the name | 3 fictional names | 10 fictional names |
|---|---|---|---|
| 1 | 1 | 11% | 4% |
| 4 | 1 | 38% | 14% |
| 8 | 1 | 61% | 25% |
| 1 | 3 | 22% | 10% |
| 4 | 3 | 54% | 33% |

A model that states one real detail in a third of its answers is recognised 90% of the time with 3 fictional names and 99% with 10 if that detail is the only one listed, and 76% and 97% if four are. A stricter limit does not lower the figures in the table: they come from comparing one name with only 3 or 10 others.

What remains:

- **A detail that is easy to guess from the name can still look like knowledge.** The rates above hold only if the fictional names are as easy to guess from as yours. If they are not, the rate can reach 100%, and more fictional names do not help (W1): give `control_first` and `control_last`. The rates are for one model; asking several makes it likelier that one of them guesses right. For a result that will be relied on, set `controls = 10` (about 2.75 times as many calls as 3), use one spelling, and list few details, choosing ones that are hard to guess. One matched detail is weak evidence; read the answers.
- **A detail is found only in the forms listed.** "Acme Dental" is not found by "Acme Dental Clinic Inc", nor "Toronto" by "Toronto, Ontario" when answers are read, so list short forms too. Otherwise a true answer looks like a claim that matches nothing (V7).
- **Some other words still match.** In scripts written without spaces a value matches inside a longer word (京都 in 東京都), and hyphens count as spaces (Stratford in Stratford-upon-Avon) (V9).
- **Look-alike letters** (a Cyrillic "Т" in "Toronto") get past the leak guard.

- **A name can still carry a fact that isn't in `[truth]`** ("Jane Doe Toronto", with no `city` listed). `plan` prints every prompt so it can be seen.
- **Claims are recognised by phrase, in English.** An unrecognised refusal counts as a claim. An answer that says "I don't know" and also makes a false claim counts as "doesn't know", so the private report lists the longest of those to read.
- **A captured answer can be removed from the end of a hand-captured log, and a whole log can be deleted,** without `verify` noticing, unless the head hash was saved and is given to `--head`.
- **The provider already sees the questions.** Asking about a name tells it that someone is asking.

### Independent review of the second round, 2026-12-24

Verdict: changes required. Every finding was reproduced before it was fixed. Each fix was then undone alone on a copy: 34 undone, and the test named here failed each time, while all of them passed on the unchanged copy.

| Finding | Fix | Test |
|---|---|---|
| V1 — A new or a captured log could hold records in another provider's name and change its reading, with every saved head hash still matching; two logs with swapped names verified | A log speaks only for the provider it is named after; with `--head`, every log needs a saved hash | `deny_another_file_changing_a_providers_reading`, `deny_a_captured_log_speaking_for_a_provider`, `deny_two_logs_with_swapped_names_verifying` |
| V2 — Half of R4 had no test that failed without it | A test where the fictional names' working calls say "I don't know" | `deny_an_accusation_when_most_fictional_calls_failed` |
| V3 — One working answer about a fictional name could decide the reading. Found while fixing it: if the calls about fictional names failed only for the questions that draw a guess, the guess was called known | The comparison rules in Decision 3, and a reading of its own for a detail one fictional name shares | `deny_one_answer_about_a_fictional_name_deciding`, `deny_an_accusation_from_questions_only_you_were_answered_on`, `a_question_blocked_for_everyone_does_not_spoil_a_run`, `a_detail_one_fictional_name_shares_is_not_called_a_likely_guess` |
| V4 — The error rates given were for one detail and one spelling | The limit is shared among the details; the rates are corrected above and named in the private report | `deny_more_details_making_a_lucky_guess_likelier` |
| V5 — This ADR and the reports said `verify` detects any removal or addition | Both corrected; `verify` without `--head` says what it did not check | `deny_claiming_more_than_verify_can_show` |
| V6 — An empty or nested `[truth]` made the leak check pass on nothing | Refused | `deny_a_truth_file_that_cannot_be_compared` |
| V7 — Part of a fact, or its other spelling, passed the leak check in a name; telephone numbers matched in one form only | Parts between commas count for the check; apostrophes and number spacing are ignored | `deny_part_of_a_fact_or_its_other_spelling_in_the_name`, `a_telephone_number_matches_however_it_is_written` |
| V8 — More invisible characters hid a fact | Whole classes of them are ignored, not a list | `deny_unseen_characters_hiding_a_fact` |
| V9 — "Tim" matched "times", and राम matched रामायण | Plurals only for words of four letters or more; vowel signs continue a word | `deny_a_short_word_matching_an_ordinary_one` |
| V10 — Odd log lines and an odd `key_env` crashed | A message | `deny_an_odd_log_or_key_name_as_a_crash` |
| V11 — Changed line ends were reported as an edit, and adding to a log whose last line had no line end ruined it | Named for what they are; nothing is added to a log that does not verify | `changed_line_ends_are_named_not_called_an_edit`, `deny_adding_to_a_log_that_does_not_verify` |
| V12 — `add` to an edited log, `report` and `diff` on failed runs, and `plan` without a key all exited 0; `diff` could miss that the settings differ | Refused, 3, 3 and 2; each log is compared with its own settings | `deny_adding_to_a_log_that_does_not_verify`, `deny_a_report_on_failed_calls_as_success`, `deny_plan_success_without_the_key`, `diff_compares_each_log_with_its_own_settings` |
| V13 — A fact in a captured question reached the log; a log readable by others stayed so | Refused; the mode is set on every write | `deny_a_fact_in_a_captured_question`, `adding_to_a_readable_log_makes_it_private_again` |

Logs written by version 0.2.0 with more than one captured answer do not verify in 0.3.0. No live run has been made, so none is known to exist.

### Independent review of the third round, 2026-12-27

Verdict: changes required, one finding blocking (W1). None was introduced by the third round. Each was reproduced with fake models or a local server; nothing was sent to a provider. The reviewer undid 48 parts of the third round, and the tests caught 41: "34 undone" above was true only of the 34 chosen.

| Finding | Fix | Test |
|---|---|---|
| W1 — A guess from what the name looks like was read as knowledge in 18 answers of 18, with 3 or 10 fictional names: "Tokyo" for a Japanese name, against fictional names that are all in Latin letters | Decision 3: fictional names like the person's own, a caveat without them, and a refusal across scripts | `deny_a_guess_from_the_look_of_the_name_read_as_knowledge`, `a_match_against_the_built_in_names_says_it_could_be_a_guess`, `deny_a_log_comparing_names_in_two_scripts`, `fictional_names_are_mixed_from_the_parts_given` |
| W2 — One fictional match turned "could be chance" into "likely guesses, not knowledge of you", at 22% against 2% | That reading is kept for details said less than twice as often of the subject | `deny_one_fictional_match_turning_a_doubt_into_an_all_clear` |
| W3 — "No association" when half the questions about the subject were never answered | Decision 3 | `deny_an_all_clear_when_questions_about_you_failed` |
| W4 — A rate limit fell on the fictional names alone, nothing was retried, and stopping a run showed a crash | Names take turns; Decision 1; a message and exit 130. A stopped run still cannot be continued | `deny_failures_landing_on_the_fictional_names_alone`, `a_rate_limit_is_waited_out`, `deny_waiting_again_and_again_for_a_model_that_stays_busy`, `deny_paying_twice_for_a_call_that_may_have_been_answered`, `a_stopped_run_says_so` |
| W5 — Part of a fact passed the leak check unless commas or semicolons marked it, and one kind of combining mark hid a fact | Slashes, bars and brackets too; `plan` points out shared words | `deny_part_of_a_fact_between_other_marks_in_the_name`, `plan_names_a_word_the_name_shares_with_a_fact` |
| W6 — Seven parts of earlier fixes had no test | Tests | `a_log_starts_with_the_record_about_the_run_and_has_no_other`, `deny_part_of_a_fact_in_the_attestation`, `the_private_report_gives_each_logs_own_names_and_settings`, `a_question_failing_for_most_fictional_names_is_not_compared`, and the W5 test |
| W7 — राम matched the end of सीताराम | A vowel sign before the match continues a word | `deny_a_detail_matched_in_the_middle_of_a_word` |
| W8 — Two hosts whose names differ only in punctuation shared one log | Refused | `deny_two_addresses_sharing_one_log` |
| W9 — An answer cut off at a length limit looked complete | The provider's reason is logged, and both reports mark the answer | `an_answer_cut_off_at_the_length_limit_is_marked` |
| W10 — The report on a stopped run said nothing about questions never asked | It says so | `a_stopped_run_says_so` |
| W11 — This ADR said the rates are "named in the private report" | The report names what raises and lowers them, not the figures. "What remains" is corrected | none |

Each of 40 parts of these fixes was then undone or altered alone on a copy. Each made a test fail, or in one case ended the test run, and the unchanged copy passed. `selfcheck_rates.py 1000` still gives the table above. A log written by 0.3.0 still verifies. These fourth-round fixes have not had an independent review.

## Enforcement

`tools/tests/test_selfcheck.py` (105 tests, no network). The tests for the reviews' findings are in the fix tables above and below; the rest are:

| Test | What it checks |
|---|---|
| `test_every_prompt_carries_only_the_name` | Every prompt is the probe template with the name filled in, and no truth value |
| `test_deny_run_that_would_send_a_truth_value` | A prompt containing a truth value stops the run before anything is written or sent |
| `test_deny_truth_values_in_the_log` | A truth value no model said appears in no log |
| `test_deny_edited_log_verifying` | An edited, a deleted and a reordered record are each detected |
| `test_verdicts_separate_knowledge_invention_and_ignorance` | Three fake models produce the three verdicts |
| `test_deny_list_of_people` | More than three names is refused |
| `test_deny_missing_attestation` | A config without `attest` is refused |
| `test_manual_capture_extends_the_chain` | A hand-captured answer gets a chained log of its own and is only accepted for the subject |
| `test_report_names_the_head_hash_and_never_the_truth_file` | Both reports carry the head hash and no truth value that no model said |
| `test_failed_calls_are_logged_not_counted` | Failed calls are kept in the log but left out of the verdicts |
| `test_diff_shows_change_between_runs` | A model that stopped answering shows its claim rate falling |
| `test_init_never_overwrites` | `init` refuses an existing file and writes mode 600 |
| `test_deny_a_config_mistake_as_a_crash`, `test_deny_an_address_that_is_not_encrypted`, `test_deny_the_same_model_listed_twice`, `test_one_name_need_not_be_a_list` | Config mistakes are refused with a message |
| `test_deny_plan_success_when_the_run_would_refuse`, `test_deny_reporting_on_a_broken_log_as_success` | Exit codes say when something is wrong |
| `test_a_run_without_controls_says_it_is_not_calibrated`, `test_diff_says_when_the_runs_are_not_alike` | Comparisons that can't be trusted are avoided or labelled |
| `test_deny_an_answer_that_acts_as_markup_in_a_report`, `test_a_refusal_is_read_as_the_answer` | Answers are quoted as plain text, and an OpenAI refusal is kept as the answer |
| `test_adapters_send_the_prompt_and_parse_the_reply` | The OpenAI, Anthropic and Gemini adapters against a local server in each documented shape: paths, auth headers, prompt, parsed reply |

## Dogfood

Not yet run against live APIs: the build environment's network allows only package registries. The first live run is owed before Accepted, and its report (with names redacted) belongs in `examples/`.

## Output Schema Impact

None to the taxonomy schema.
