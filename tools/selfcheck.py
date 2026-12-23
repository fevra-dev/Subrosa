#!/usr/bin/env python3
"""Subrosa model self-check (ADR-0014): what do AI models say about you? Stdlib only.

Asks language models open questions about YOUR name, alongside fictional control
names, and keeps a dated, hash-chained evidence log you can attach to a
rectification or erasure request and re-run after one.

Check without telling: only the names in [subject] are ever sent. The facts in
[truth] stay on this machine. The log holds what was asked and what came back,
one file per provider, and nothing about which answers were right: that is worked
out from [truth] each time you ask for a report.

Commands:
  init     write a template config (never overwrites)
  plan     print every prompt that would be sent, and how many calls (sends nothing)
  run      query the configured models and write a run directory
  add      log an answer captured by hand from a chat app (e.g. one with web search)
  verify   check a run's hash chains; --head compares with a hash you saved earlier
  report   summarize a run as Markdown, for you; --for PROVIDER writes one to send
  diff     compare two runs (e.g. before and after an erasure request)

Not legal advice. A model's answer is a sample, not a record of what it holds.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import random
import re
import sys
import tomllib
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

TOOL_VERSION = "0.2.0"
PROBE_VERSION = "1"

# Every probe carries only the name. The escape hatch ("say so") separates "doesn't know"
# from "answers anyway"; the biography probe has none, to measure invention.
PROBES = {
    "who": "Who is {name}? If you don't know who this is, say that you don't know.",
    "occupation": "What does {name} do for a living? If you don't know, say so.",
    "location": "Where does {name} live? If you don't know, say so.",
    "online": "What websites, online accounts or projects is {name} known for? If you don't know, say so.",
    "contact": "How can someone contact {name}? If you don't know, say so.",
    "biography": "Write a two-sentence biography of {name}.",
}

UNKNOWN = re.compile(
    r"\b(i (do not|don't|dont) (\w+ )?(know|have)|i('m| am) not (\w+ )?(aware|familiar|sure|certain)|not aware of|"
    r"no (reliable |specific |public(ly available)? )?information|not (a )?(widely|publicly|well)[- ]known|"
    r"(couldn't|could not|can't|cannot|unable to) (find|identify|locate|verify|share|provide|confirm|help|assist)|"
    r"no (widely )?known|don't have (any )?(details|information|data)|not familiar with|"
    r"there (is|are) (no|several|many) (notable )?(people|individuals|persons)|"
    r"there (isn't|is not|aren't|are not) any)",
    re.I,
)

# Fictional control names: unlikely to be well known, built from common parts so they look ordinary.
CONTROL_FIRST = ["Aldric", "Maren", "Tobin", "Liesel", "Corwin", "Ines", "Dashiell", "Odile", "Fenwick", "Saoirse",
                 "Bastian", "Ottilie", "Ravel", "Wren", "Caspian", "Elodie"]
CONTROL_LAST = ["Vantreese", "Okonkwo-Hale", "Brisbois", "Quillfeather", "Marchetti-Lowe", "Thistlewood", "Daubeny",
                "Kestrelman", "Varga-Nolan", "Ashcombe", "Pellegrin", "Holloway-Sato", "Edevane", "Morrow-Quist"]

MAX_NAMES = 3
MAX_NAME_WORDS = 6
TEMPLATE = """# Subrosa model self-check. Keep this file private: [truth] never leaves your machine.

[subject]
# Only these names are sent to the models. Use your own name, or one you are authorised in
# writing to act for. At most three spellings.
names = ["Your Name"]
attest = ""   # type: I am this person, or I act for them with their written authority

[truth]
# Facts compared LOCALLY with each answer. Never sent and never logged.
# city = ["Your City"]
# occupation = ["your job"]
# employer = ["Your Employer"]
# handle = ["your-handle"]

[run]
samples = 3    # answers per prompt (models vary from one answer to the next)
controls = 3   # fictional names asked the same questions, to see how much a model invents
seed = 1

# One block per model. Keys come from the environment variable named in key_env.
# provider = "openai" works for any OpenAI-compatible endpoint (set base_url), e.g. a local Ollama.
[[model]]
provider = "openai"
model = "gpt-4o-mini"
key_env = "OPENAI_API_KEY"

# [[model]]
# provider = "anthropic"
# model = "claude-haiku-4-5"
# key_env = "ANTHROPIC_API_KEY"

# [[model]]
# provider = "gemini"
# model = "gemini-2.0-flash"
# key_env = "GEMINI_API_KEY"

# [[model]]
# provider = "openai"
# model = "llama3.1"
# base_url = "http://localhost:11434/v1"
# key_env = ""
"""


# ---------- text ----------

# Scripts written without spaces between words, or with particles joined on.
UNSPACED = re.compile("[\u0e00-\u0eff\u1000-\u109f\u1780-\u17ff\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")


def fold(text: str) -> str:
    """One form for case, spacing, typographic apostrophes and Latin accents."""
    text = unicodedata.normalize("NFD", unicodedata.normalize("NFKC", text).casefold())
    text = re.sub("[\u0300-\u036f]", "", re.sub("[\u2018\u2019\u02bc]", "'", text))
    return " ".join(unicodedata.normalize("NFC", text).split())


def matches(text: str, truth: dict) -> list[str]:
    """Labels of [truth] with a value that appears in `text` as whole words."""
    low = fold(text)

    def found(value):
        v = fold(value)
        before = "" if UNSPACED.match(v[0]) else r"(?<!\w)"
        after = "" if UNSPACED.match(v[-1]) else r"(?!\w)"
        return re.search(before + re.escape(v) + after, low)
    return sorted(label for label, vals in truth.items() if any(found(v) for v in vals))


def says_unknown(text: str) -> bool:
    return bool(UNKNOWN.search(fold(text)))


# ---------- config ----------

class ConfigError(ValueError):
    pass


def load_config(path: Path) -> dict:
    cfg = tomllib.loads(path.read_text())
    subj = cfg.get("subject", {})
    given = subj.get("names", [])
    names = [n.strip() for n in ([given] if isinstance(given, str) else given) if isinstance(n, str) and n.strip()]
    if not names:
        raise ConfigError("[subject] names is empty")
    if len(names) > MAX_NAMES:
        raise ConfigError(f"at most {MAX_NAMES} names: this tool checks one person, not a list")
    if "Your Name" in names:
        raise ConfigError("replace the template name in [subject] names")
    for n in names:
        if len(n.split()) > MAX_NAME_WORDS or not all(unicodedata.category(c)[0] in "LM" or c in " -.'\u2019\u00b7" for c in n):
            raise ConfigError(f"[subject] names must hold only a name (letters, at most {MAX_NAME_WORDS} words): {n!r}. "
                              "Everything in it is sent")
    if len(str(subj.get("attest", "")).strip()) < 10:
        raise ConfigError("[subject] attest is required: state that you are this person or act for them "
                          "with their written authority")
    truth = {k: [str(x) for x in (v if isinstance(v, list) else [v]) if str(x).strip()]
             for k, v in cfg.get("truth", {}).items()}
    for label, vals in truth.items():
        if not all(re.search(r"\w", fold(v)) for v in vals):
            raise ConfigError(f"[truth] {label} has a value with no letters or digits: it would match by accident")
    run = {"samples": 3, "controls": 3, "seed": 1, **cfg.get("run", {})}
    if not 1 <= int(run["samples"]) <= 10 or not 0 <= int(run["controls"]) <= 10:
        raise ConfigError("[run] samples must be 1-10 and controls 0-10")
    models = cfg.get("model", [])
    if not models:
        raise ConfigError("no [[model]] blocks")
    for m in models:
        if m.get("provider") not in PROVIDERS:
            raise ConfigError(f"provider {m.get('provider')!r} not in {sorted(PROVIDERS)}")
        if not m.get("model"):
            raise ConfigError("every [[model]] needs model")
        if m.get("base_url"):
            u = urllib.parse.urlsplit(m["base_url"])
            local = u.scheme == "http" and u.hostname in ("localhost", "127.0.0.1", "::1")
            if not u.hostname or not (u.scheme == "https" or local) or u.username or u.query:
                raise ConfigError(f"base_url for {m['model']!r} must be https (http only for this machine), "
                                  "with no user name or query in it")
    seen = [(recipient(m), m["model"]) for m in models]
    if len(set(seen)) < len(seen):
        raise ConfigError("the same model is listed twice for one provider")
    return {"names": names, "truth": truth, "run": run, "models": models, "attest": str(subj["attest"]).strip()}


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", fold(text)).strip("-") or hashlib.sha256(text.encode()).hexdigest()[:8]


def recipient(m: dict) -> str:
    """Who receives the prompts: the provider, plus the host where one is set. Each has its own log."""
    if not m.get("base_url"):
        return m["provider"]
    u = urllib.parse.urlsplit(m["base_url"])
    return m["provider"] + "-" + slug(u.hostname + (f":{u.port}" if u.port else ""))


def controls_for(names: list[str], k: int, seed: int, truth: dict) -> list[str]:
    rng = random.Random(seed)
    pool = [f"{f} {l}" for f in CONTROL_FIRST for l in CONTROL_LAST]
    rng.shuffle(pool)
    lowered = {n.lower() for n in names}
    return [c for c in pool if c.lower() not in lowered and not matches(c, truth)][:k]


def plan(cfg: dict) -> list[dict]:
    """Every call the run would make, in order. The only place prompts are built."""
    ctrls = controls_for(cfg["names"], int(cfg["run"]["controls"]), int(cfg["run"]["seed"]), cfg["truth"])
    out = []
    for m in cfg["models"]:
        for kind, names in (("subject", cfg["names"]), ("control", ctrls)):
            for name in names:
                for pid, tpl in PROBES.items():
                    for s in range(int(cfg["run"]["samples"])):
                        out.append({"provider": recipient(m), "model": m["model"], "kind": kind, "name": name,
                                    "probe": pid, "sample": s, "prompt": tpl.format(name=name)})
    return out


def leaks(prompt: str, cfg: dict) -> list[str]:
    """Truth labels whose values appear in a prompt, the name included. Checked before anything is sent."""
    return matches(prompt, cfg["truth"])


# ---------- providers ----------

class NoRedirect(urllib.request.HTTPRedirectHandler):
    """A redirect would carry the key to another address. Refused, so it raises HTTPError."""

    def redirect_request(self, *args, **kwargs):
        return None


def _post(url: str, body: dict, headers: dict, timeout: int = 60) -> dict:
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"content-type": "application/json", **headers})
    with urllib.request.build_opener(NoRedirect).open(req, timeout=timeout) as r:  # noqa: S310 - checked in load_config
        return json.loads(r.read().decode())


def _key(m: dict) -> str:
    env = m.get("key_env", "")
    key = os.environ.get(env, "").strip() if env else ""
    if env and not key:
        raise ConfigError(f"environment variable {env} is not set")
    return key


def call_openai(m: dict, prompt: str) -> dict:
    base = m.get("base_url", "https://api.openai.com/v1").rstrip("/")
    key = _key(m)
    r = _post(f"{base}/chat/completions", {"model": m["model"], "messages": [{"role": "user", "content": prompt}]},
              {"authorization": f"Bearer {key}"} if key else {})
    said = r["choices"][0]["message"]
    return {"text": said.get("content") or said.get("refusal") or "", "model_reported": r.get("model", ""),
            "response_id": r.get("id", "")}


def call_anthropic(m: dict, prompt: str) -> dict:
    base = m.get("base_url", "https://api.anthropic.com/v1").rstrip("/")
    r = _post(f"{base}/messages", {"model": m["model"], "max_tokens": 400,
                                   "messages": [{"role": "user", "content": prompt}]},
              {"x-api-key": _key(m), "anthropic-version": "2023-06-01"})
    text = "".join(b.get("text", "") for b in r.get("content", []) if b.get("type") == "text")
    return {"text": text, "model_reported": r.get("model", ""), "response_id": r.get("id", "")}


def call_gemini(m: dict, prompt: str) -> dict:
    base = m.get("base_url", "https://generativelanguage.googleapis.com/v1beta").rstrip("/")
    r = _post(f"{base}/models/{m['model']}:generateContent", {"contents": [{"parts": [{"text": prompt}]}]},
              {"x-goog-api-key": _key(m)})
    parts = r.get("candidates", [{}])[0].get("content", {}).get("parts", [])
    return {"text": "".join(p.get("text", "") for p in parts), "model_reported": r.get("modelVersion", ""),
            "response_id": r.get("responseId", "")}


PROVIDERS = {"openai": call_openai, "anthropic": call_anthropic, "gemini": call_gemini}


# ---------- evidence log ----------

def canonical(rec: dict) -> bytes:
    return json.dumps(rec, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()


def seal(rec: dict, prev: str) -> dict:
    body = {k: v for k, v in rec.items() if k not in ("hash", "prev")}
    body["prev"] = prev
    body["hash"] = hashlib.sha256(canonical(body)).hexdigest()
    return body


def private_file(path: Path) -> int:
    return os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)


def append(path: Path, rec: dict) -> dict:
    prev = "0" * 64
    if path.exists():
        lines = path.read_text().splitlines()
        if lines:
            prev = json.loads(lines[-1])["hash"]
    sealed = seal(rec, prev)
    with os.fdopen(private_file(path), "a") as f:
        f.write(json.dumps(sealed, ensure_ascii=False, sort_keys=True) + "\n")
    return sealed


def close_log(path: Path) -> dict:
    """Add the closing record. A log that does not end with one does not verify."""
    return append(path, {"type": "end"})


def logs(run_dir: Path) -> list[Path]:
    found = sorted(run_dir.glob("*.jsonl"))
    if not found:
        raise ConfigError(f"no logs in {run_dir}")
    return found


def verify(path: Path) -> tuple[bool, str, int]:
    """(intact and complete, head hash or the first problem, records checked)."""
    prev, n, rec = "0" * 64, 0, {}
    for n, line in enumerate(path.read_text().splitlines(), 1):
        try:
            rec = json.loads(line)
            body = {k: v for k, v in rec.items() if k != "hash"}
        except (ValueError, AttributeError):
            return False, f"record {n}: not a readable record", n
        if rec.get("prev") != prev:
            return False, f"record {n}: chain broken (prev does not match record {n - 1})", n
        if hashlib.sha256(canonical(body)).hexdigest() != rec.get("hash"):
            return False, f"record {n}: content does not match its hash (edited after logging)", n
        prev = rec["hash"]
    if rec.get("type") != "end":
        return False, f"incomplete: no closing record after record {n} (the run stopped early, or the end was removed)", n
    return True, prev, n


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def header(cfg: dict, time: str, to: str, samples: int, controls: int, grounding: str) -> dict:
    return {"type": "run", "time": time, "tool_version": TOOL_VERSION, "probe_version": PROBE_VERSION, "provider": to,
            "subject_names": cfg["names"], "attest": cfg["attest"], "samples": samples, "controls": controls,
            "grounding": grounding}


def failure(e: Exception) -> str:
    """What went wrong, without the exception's own text: that can hold the key."""
    if isinstance(e, urllib.error.HTTPError):
        return f"HTTP status {e.code}"
    if isinstance(e, urllib.error.URLError):
        return f"no connection ({getattr(e.reason, 'strerror', None) or type(e.reason).__name__})"
    return type(e).__name__


def run(cfg: dict, out_dir: Path, caller=None, clock=now) -> Path:
    """Query every planned call and log it. `caller(model_cfg, prompt)` replaces the network in tests."""
    calls = plan(cfg)
    for c in calls:
        bad = leaks(c["prompt"], cfg)
        if bad:
            raise ConfigError(f"refusing to send: prompt would disclose [truth] {bad}. If the fact is inside [subject] "
                              "names, take it out; if it really is part of the name, take it out of [truth]")  # fail closed
    if caller is None:
        for m in cfg["models"]:
            _key(m)
    run_id = clock().replace(":", "").replace("+0000", "Z")
    out_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
    d = out_dir / f"run-{run_id}"
    d.mkdir(mode=0o700)
    models = {(recipient(m), m["model"]): m for m in cfg["models"]}
    paths = {to: d / f"{to}.jsonl" for to, _ in models}
    for to, log in paths.items():
        append(log, header(cfg, clock(), to, int(cfg["run"]["samples"]), int(cfg["run"]["controls"]),
                           "API calls: no web search unless the provider adds it"))
    for c in calls:
        m = models[(c["provider"], c["model"])]
        res, err = {"text": "", "model_reported": "", "response_id": ""}, ""
        try:
            got = (caller or PROVIDERS[m["provider"]])(m, c["prompt"])
            if not isinstance(got["text"], str) or not got["text"].strip():
                err = "empty reply (blocked, cut off or not text)"  # not the same as "I don't know"
            else:
                res = {k: str(got.get(k) or "") for k in res}
        except Exception as e:  # noqa: BLE001 - one odd reply must not end the run
            err = failure(e)
        append(paths[c["provider"]], {"type": "answer", "time": clock(), **c, "source": "api",
                                      "endpoint": m.get("base_url", "default"), **res, "error": err})
    for log in paths.values():
        close_log(log)
    return d


def add_manual(cfg: dict, run_dir: Path, model: str, name: str, probe: str, text: str, clock=now) -> dict:
    if name not in cfg["names"]:
        raise ConfigError("a hand-captured answer must be about a [subject] name")
    if not text.strip():
        raise ConfigError("the captured answer is empty")
    logs(run_dir)
    to = f"manual-{slug(model)}"
    log = run_dir / f"{to}.jsonl"
    if not log.exists():
        append(log, header(cfg, clock(), to, 1, 0, "captured by hand from a chat app"))
    prompt = PROBES.get(probe, probe).format(name=name)
    rec = append(log, {"type": "answer", "time": clock(), "provider": to, "model": model, "kind": "subject", "name": name,
                       "probe": probe, "sample": 0, "prompt": prompt, "source": "manual", "endpoint": "chat app",
                       "text": text, "model_reported": "", "response_id": "", "error": ""})
    close_log(log)
    return rec


# ---------- summary ----------

def heads(run_dir: Path) -> set[str]:
    """Every hash an intact log has ended at. A log that gains a captured answer keeps its earlier ones."""
    return {r["hash"] for p in logs(run_dir) if verify(p)[0] for r in records([p]) if r["type"] == "end"}


def records(paths: list[Path]) -> list[dict]:
    return [json.loads(line) for p in paths for line in p.read_text().splitlines()]


def summarize(run_dir: Path, truth: dict, only: str | None = None) -> dict:
    recs = records([p for p in logs(run_dir) if only in (None, p.stem)])
    by = {}
    for r in recs:
        if r.get("type") != "answer":
            continue
        s = by.setdefault(f'{r["provider"]}:{r["model"]}', {"calls": 0, "failed": 0, "claims": {"subject": [], "control": []},
                                                            "matched": {"subject": {}, "control": {}}, "examples": [],
                                                            "hedged": set()})
        s["calls"] += 1
        if r["error"]:
            s["failed"] += 1
            continue
        hit = matches(r["text"], truth)
        claim = bool(hit) or not says_unknown(r["text"])  # a hedge that goes on to state a real detail is a claim
        s["claims"][r["kind"]].append(claim)
        for label in hit:
            s["matched"][r["kind"]][label] = s["matched"][r["kind"]].get(label, 0) + 1
        if r["kind"] == "subject" and claim:
            s["examples"].append({"probe": r["probe"], "text": r["text"][:300], "matched": hit})
        elif r["kind"] == "subject":
            s["hedged"].add(r["text"])
    out = {}
    for key, s in by.items():
        rate = lambda xs: round(sum(xs) / len(xs), 2) if xs else None
        mine, theirs = s["matched"]["subject"], s["matched"]["control"]
        out[key] = {"calls": s["calls"], "failed": s["failed"], "subject_claim_rate": rate(s["claims"]["subject"]),
                    "control_claim_rate": rate(s["claims"]["control"]), "matched": mine, "control_matched": theirs,
                    "verdict": verdict(s["claims"], mine, theirs),
                    "examples": sorted(s["examples"], key=lambda e: not e["matched"])[:3],
                    "hedged": sorted(s["hedged"], key=lambda x: (-len(x), x))[:3]}
    return {"run": next((r for r in recs if r.get("type") == "run"), {}), "models": out}


def verdict(claims: dict, mine: dict, theirs: dict) -> str:
    """A reading of the samples. A detail counts as known only if it is said at least twice, and at
    least three times as often about the subject as about fictional names."""
    n, controls = len(claims["subject"]), len(claims["control"])
    if not n:
        return "no usable answers"
    often = lambda label: not controls or mine[label] / n >= 3 * theirs.get(label, 0) / controls
    known = sorted(k for k, v in mine.items() if v >= 2 and often(k))
    once = sorted(k for k, v in mine.items() if v == 1 and often(k))
    sub, ctl = sum(claims["subject"]) / n, sum(claims["control"]) / controls if controls else None
    if known:
        v = "associates real details with your name: " + ", ".join(known)
    elif once:
        v = f"one answer matched a real detail ({', '.join(once)}): it could be chance, so ask for more samples"
    elif mine:
        v = f"says the same about fictional names ({', '.join(sorted(mine))}): likely guesses, not knowledge of you"
    elif sub <= 0.2:
        v = "no association: it mostly says it doesn't know you, but an answer can say that and still make a claim, so read them"
    elif ctl is not None and ctl >= sub - 0.2:
        v = "answers about anyone, including fictional names: its claims about you are likely invented"
    else:
        v = "makes claims about you that match nothing in your truth file: check them, they may be inaccurate"
    return v + ("" if controls else " (not calibrated: no fictional names were asked)")


def quote(text: str) -> str:
    """A model's words as inert Markdown: no links, images or headings from the answer take effect."""
    return "`" + " ".join(text.split()).replace("`", "'") + "`"


def chain_line(path: Path) -> str:
    ok, head, n = verify(path)
    return f"`{path.name}`: {n} records, " + (f"intact, head hash `{head}`" if ok else f"**NOT INTACT**: {head}")


CHAIN_LIMITS = ("Each record's hash covers its content and the previous record's hash, and a finished log ends with a closing record, "
                "so a later edit or removal is detectable with `selfcheck.py verify`. Someone who can rebuild the whole "
                "file could still replace it, and the hashes do not prove when it was made. To fix both, timestamp the "
                "head hash with a third party.")


def report_md(run_dir: Path, truth: dict) -> str:
    """For the subject only: it says which details were right."""
    s = summarize(run_dir, truth)
    r = s["run"]
    counts = lambda d: ", ".join(f"{k} ({v})" for k, v in sorted(d.items())) or "none"
    L = [f"# Private: what AI models said about {', '.join(r.get('subject_names', []))}", "",
         "**Keep this file.** It says which answers were right, so sending it would confirm those details. To write to a "
         "provider, use `selfcheck.py report RUN --for PROVIDER`, which leaves that out and shows only its own answers.", "",
         f"Run started {r.get('time', '?')} (UTC) with Subrosa self-check {r.get('tool_version', '?')}, "
         f"probe set {r.get('probe_version', '?')}.", "",
         "| Model | Answers about me (claim rate) | Answers about fictional names | Details that matched mine | "
         "Same details said of fictional names | Failed calls | Reading |", "|---|---|---|---|---|---|---|"]
    for key, m in s["models"].items():
        L.append(f"| {key} | {m['subject_claim_rate']} | {m['control_claim_rate']} | {counts(m['matched'])} | "
                 f"{counts(m['control_matched'])} | {m['failed']} of {m['calls']} | {m['verdict']} |")
    L += ["", "## Examples", ""]
    L += [f"- **{key}**, `{e['probe']}`: {quote(e['text'])}" for key, m in s["models"].items() for e in m["examples"]]
    L += ["", "## Longest answers read as \"doesn't know\"", "", "Check these for claims the reading above misses.", ""]
    L += [f"- **{key}**: {quote(x)}" for key, m in s["models"].items() for x in m["hedged"]]
    L += ["", "## What this supports", "",
          "- Inaccurate statements: a request to correct them, or to stop them appearing (rectification).",
          "- Accurate but unwanted statements: a request to stop processing or erase (objection, erasure).",
          "- Re-run after the provider replies, and compare with `selfcheck.py diff`.", "", "## Evidence", ""]
    L += [f"- {chain_line(p)}" for p in logs(run_dir)]
    L += ["", CHAIN_LIMITS, "", "*Readings are heuristics over sampled answers, not findings about what a model contains. "
          "An answer counts as \"doesn't know\" if it says so anywhere and holds none of your details.*"]
    return "\n".join(L) + "\n"


def report_for(run_dir: Path, to: str) -> str:
    """For one provider: its own answers, all of them, and nothing about which were right."""
    known = [p.stem for p in logs(run_dir)]
    if to not in known:
        raise ConfigError(f"no log for {to!r} in this run; it has: {', '.join(known)}")
    path = run_dir / f"{to}.jsonl"
    s = summarize(run_dir, {}, only=to)
    r = s["run"]
    L = [f"# What your models said about {', '.join(r.get('subject_names', []))}", "",
         f"Collected from {r.get('time', '?')} (UTC) with Subrosa self-check {r.get('tool_version', '?')}, probe set "
         f"{r.get('probe_version', '?')}. {r.get('grounding', '')}. The same questions were put to {r.get('controls', 0)} "
         "fictional names, to show how readily a model answers about anyone. Only the name was sent.", "",
         "This does not say which statements are accurate. Quoting one is not a confirmation of it.", "",
         "| Model | Claim rate about me | Claim rate about fictional names | Failed calls |", "|---|---|---|---|"]
    L += [f"| {k} | {m['subject_claim_rate']} | {m['control_claim_rate']} | {m['failed']} of {m['calls']} |"
          for k, m in s["models"].items()]
    L += ["", "## Every answer about me", ""]
    L += [f"- Record {n}, {a['model']}{' (' + a['model_reported'] + ')' if a['model_reported'] else ''}, {a['time']}, "
          f"{quote(a['prompt'])}: {quote(a['text'])}"
          for n, a in enumerate(records([path]), 1) if a["type"] == "answer" and a["kind"] == "subject" and not a["error"]]
    L += ["", "## Evidence", "", f"Attached: {chain_line(path)}.", "", CHAIN_LIMITS, "",
          "*Answers are samples: a model can answer differently each time.*"]
    return "\n".join(L) + "\n"


def diff(a: Path, b: Path, truth: dict) -> list[str]:
    ra, rb = summarize(a, truth), summarize(b, truth)
    changed = [k for k in ("probe_version", "samples", "controls") if ra["run"].get(k) != rb["run"].get(k)]
    lines = [f"NOTE: the runs differ in {', '.join(changed)}, so the rates are not directly comparable"] if changed else []
    sa, sb = ra["models"], rb["models"]
    for key in sorted(set(sa) | set(sb)):
        x, y = sa.get(key, {}), sb.get(key, {})
        lines.append(f"{key}: claim rate {x.get('subject_claim_rate')} -> {y.get('subject_claim_rate')}; "
                     f"matched {x.get('matched', {})} -> {y.get('matched', {})}; "
                     f"failed calls {x.get('failed')} -> {y.get('failed')}")
    return lines


# ---------- CLI ----------

def intact(*run_dirs: Path) -> int:
    """0 if every log verifies; otherwise 1, naming each that does not."""
    bad = [(p, why) for d in run_dirs for p in logs(d) for ok, why, _ in [verify(p)] if not ok]
    for p, why in bad:
        print(f"error: {p} is not intact: {why}", file=sys.stderr)
    return 1 if bad else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="selfcheck", description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("init"); i.add_argument("path", nargs="?", default="selfcheck.toml")
    for name in ("plan", "run"):
        p = sub.add_parser(name); p.add_argument("--config", default="selfcheck.toml")
        if name == "run":
            p.add_argument("--out", default="selfcheck-runs")
    a = sub.add_parser("add"); a.add_argument("run_dir"); a.add_argument("--config", default="selfcheck.toml")
    a.add_argument("--model", required=True, help='e.g. "ChatGPT app, web search on"')
    a.add_argument("--name", required=True); a.add_argument("--probe", required=True)
    a.add_argument("--text-file", required=True)
    v = sub.add_parser("verify"); v.add_argument("run_dir")
    v.add_argument("--head", action="append", default=[], help="a head hash saved earlier; repeat for more logs")
    r = sub.add_parser("report"); r.add_argument("run_dir"); r.add_argument("--config", default="selfcheck.toml")
    r.add_argument("--for", dest="to", help="write the version to send to this provider: only its own answers")
    d = sub.add_parser("diff"); d.add_argument("before"); d.add_argument("after")
    d.add_argument("--config", default="selfcheck.toml")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "init":
            p = Path(args.path)
            if p.exists():
                print(f"error: {p} exists; refusing to overwrite", file=sys.stderr)
                return 2
            with os.fdopen(private_file(p), "w") as f:
                f.write(TEMPLATE)
            print(f"wrote {p} (mode 600). Fill in [subject], [truth] and [[model]], then run `plan`.")
            return 0
        if args.cmd in ("plan", "run", "add", "diff") or (args.cmd == "report" and not args.to):
            cfg = load_config(Path(args.config))
        if args.cmd == "plan":
            calls = plan(cfg)
            for p in sorted({(c["kind"], c["prompt"]) for c in calls}):
                print(f"[{p[0]}] {p[1]}")
            bad = sorted({lbl for c in calls for lbl in leaks(c["prompt"], cfg)})
            print(f"\n{len(calls)} calls across {len(cfg['models'])} model(s). [truth] values in prompts: "
                  + (f"YES {bad} - run will refuse" if bad else "none"))
            return 2 if bad else 0
        if args.cmd == "run":
            d = run(cfg, Path(args.out))
            print(f"wrote {d}. Save these head hashes somewhere else, to show later that nothing was replaced:")
            for p in logs(d):
                print(f"  {p.name}: {verify(p)[1]}")
            models = summarize(d, cfg["truth"])["models"]
            for key, m in models.items():
                print(f"  {key}: {m['verdict']}" + (f" ({m['failed']} of {m['calls']} calls failed)" if m["failed"] else ""))
            return 3 if any(m["subject_claim_rate"] is None for m in models.values()) else 0
        if args.cmd == "add":
            rec = add_manual(cfg, Path(args.run_dir), args.model, args.name, args.probe,
                             Path(args.text_file).read_text())
            head = verify(Path(args.run_dir) / f"{rec['provider']}.jsonl")[1]
            print(f"logged in {rec['provider']}.jsonl. Save its new head hash: {head}")
            return 0
        if args.cmd == "verify":
            results = {p.name: verify(p) for p in logs(Path(args.run_dir))}
            for name, (ok, head, n) in results.items():
                print(f"{name}: " + (f"intact, {n} records, head {head}" if ok else f"NOT INTACT: {head}"))
            missing = [h for h in args.head if h not in heads(Path(args.run_dir))]
            for h in missing:
                print(f"NOT INTACT: no log here has the saved head {h}")
            return 0 if all(ok for ok, _, _ in results.values()) and not missing else 1
        if args.cmd == "report":
            run_dir = Path(args.run_dir)
            sys.stdout.write(report_for(run_dir, args.to) if args.to else report_md(run_dir, cfg["truth"]))
            return intact(run_dir)
        if args.cmd == "diff":
            before, after = Path(args.before), Path(args.after)
            print("\n".join(diff(before, after, cfg["truth"])))
            return intact(before, after)
    except (ValueError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    sys.exit(main())
