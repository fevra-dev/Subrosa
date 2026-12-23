# ADR-0014 — Model self-check: what AI models say about you, as evidence

**Status:** Proposed · **Date:** 2026-12-13 · **Self-grilled:** 2026-12-13 (6 findings below; independently grilled 2026-12-23, verdict: not ready (section below); a fix pass and operator sign-off are still owed before Accepted, per ADR-0000 rules 2 and 5)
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
2. **Check without telling.** Prompts are built in one place (`plan`) from a fixed, versioned probe set (`PROBE_VERSION = "1"`) whose only variable is the name.
   - The facts in `[truth]` are compared with answers locally. The log keeps only the labels that matched ("city"), never the values.
   - Before anything is sent, every prompt is checked for `[truth]` values. One hit and the run refuses, writing nothing.
   - `plan` prints every prompt and the call count, and sends nothing.
3. **Calibrate with fictional names.** Each probe also goes to control names built from uncommon parts, so a model that answers about anyone is read as inventing, not knowing.
   - Each prompt is sampled several times (default 3), because answers vary.
   - Verdicts per model: *no association*; *associates real details* (labels matched in at least two answers); *answers about anyone* (claim rate on controls within 0.2 of the subject's); *claims that match nothing in your truth file*.
   - They are labelled heuristics in every output.
4. **A hash-chained evidence log.** Each record (prompt, model, model version as reported by the provider, response id, time, answer, verdict inputs) carries the SHA-256 of its content and of the previous record. `verify` detects edited, deleted and reordered records.
   - The report says plainly that a chain shows integrity, not time. For time, the head hash should be timestamped with a third party.
5. **Memory and web are kept apart.** API calls measure the model without web search. Answers from chat apps that browse are captured by hand with `add`, labelled with the app and mode, and chained into the same log.
6. **One person, with a stated basis.**
   - At most three spellings of one name.
   - `attest` is required: "I am this person, or act for them with their written authority".
   - No batch mode, no list input, no search across names.

   This is friction, not enforcement (F1).
7. **Shaped for rights, not reputation.** `report` gives a Markdown summary: models, claim rates, matched labels, excerpts, the chain's head hash, and which right fits which finding (rectification for inaccurate claims; objection and erasure for accurate but unwanted ones). `diff` compares runs before and after a request.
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
2. **The check discloses what it checks (F2).** Prompts carry only the name. Truth values are blocked before sending (`deny_run_that_would_send_a_truth_value`) and never logged (`deny_truth_values_in_the_log`, `report_names_the_head_hash_and_never_the_truth_file`).
3. **A forged or edited log (F3).** Hash chain plus `verify` (`deny_edited_log_verifying`). The chain proves internal integrity only, and the report says so and recommends third-party timestamping.
4. **Overclaiming (F4).** Answers are samples. Verdicts are labelled heuristics, controls calibrate invention, failed calls are logged but not counted (`failed_calls_are_logged_not_counted`), and the report states the limits.
5. **Secrets (F5).** Keys are read from the environment, never stored. The config holding the truth file is created mode 600. The repo `.gitignore` excludes `selfcheck.toml` and `selfcheck-runs/`.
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

## Enforcement

`tools/tests/test_selfcheck.py` (13 tests, no network):

| Test | What it checks |
|---|---|
| `test_every_prompt_carries_only_the_name` | Every prompt is the probe template with the name filled in, and no truth value |
| `test_deny_run_that_would_send_a_truth_value` | A prompt containing a truth value stops the run before anything is written or sent |
| `test_deny_truth_values_in_the_log` | A truth value no model said appears nowhere in the log |
| `test_deny_edited_log_verifying` | An edited, a deleted and a reordered record are each detected |
| `test_verdicts_separate_knowledge_invention_and_ignorance` | Three fake models produce the three verdicts |
| `test_deny_list_of_people` | More than three names is refused |
| `test_deny_missing_attestation` | A config without `attest` is refused |
| `test_manual_capture_extends_the_chain` | A hand-captured answer joins the chain and is only accepted for the subject |
| `test_report_names_the_head_hash_and_never_the_truth_file` | The report carries the head hash and no truth value |
| `test_failed_calls_are_logged_not_counted` | Failed calls are kept in the log but left out of the verdicts |
| `test_diff_shows_change_between_runs` | A model that stopped answering shows its claim rate falling |
| `test_init_never_overwrites` | `init` refuses an existing file and writes mode 600 |
| `test_adapters_send_the_prompt_and_parse_the_reply` | The OpenAI, Anthropic and Gemini adapters against a local server in each documented shape: paths, auth headers, prompt, parsed reply |

## Dogfood

Not yet run against live APIs: the build environment's network allows only package registries. The first live run is owed before Accepted, and its report (with names redacted) belongs in `examples/`.

## Output Schema Impact

None to the taxonomy schema.
