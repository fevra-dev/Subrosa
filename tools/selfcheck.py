#!/usr/bin/env python3
"""Subrosa model self-check (ADR-0014): what do AI models say about you? Stdlib only.

Asks language models open questions about YOUR name, alongside fictional control
names, and keeps a dated, hash-chained evidence log you can attach to a
rectification or erasure request and re-run after one.

Check without telling: only the names in [subject] are ever sent. The facts in
[truth] stay on this machine; answers are compared with them locally, and the
log records only WHICH kinds of fact matched (e.g. "city"), never the values.

Commands:
  init     write a template config (never overwrites)
  plan     print every prompt that would be sent, and how many calls (sends nothing)
  run      query the configured models and write a run directory
  add      log an answer captured by hand from a chat app (e.g. one with web search)
  verify   check a run's hash chain
  report   summarize a run as Markdown, for a request to a provider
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
import urllib.error
import urllib.request
from pathlib import Path

TOOL_VERSION = "0.1.0"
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
    r"\b(i (do not|don't|dont) (know|have)|i'?m not (aware|familiar)|not aware of|no (reliable |specific |public(ly available)? )?"
    r"information|not (a )?(widely|publicly|well)[- ]known|(couldn't|could not|can't|cannot|unable to) (find|identify|locate|verify)|"
    r"no (widely )?known|don't have (any )?(details|information|data)|not familiar with|there (is|are) (no|several|many) "
    r"(notable )?(people|individuals|persons))",
    re.I,
)

# Fictional control names: unlikely to be well known, built from common parts so they look ordinary.
CONTROL_FIRST = ["Aldric", "Maren", "Tobin", "Liesel", "Corwin", "Ines", "Dashiell", "Odile", "Fenwick", "Saoirse",
                 "Bastian", "Ottilie", "Ravel", "Wren", "Caspian", "Elodie"]
CONTROL_LAST = ["Vantreese", "Okonkwo-Hale", "Brisbois", "Quillfeather", "Marchetti-Lowe", "Thistlewood", "Daubeny",
                "Kestrelman", "Varga-Nolan", "Ashcombe", "Pellegrin", "Holloway-Sato", "Edevane", "Morrow-Quist"]

MAX_NAMES = 3
TEMPLATE = """# Subrosa model self-check. Keep this file private: [truth] never leaves your machine.

[subject]
# Only these names are sent to the models. Use your own name, or one you are authorised in
# writing to act for. At most three spellings.
names = ["Your Name"]
attest = ""   # type: I am this person, or I act for them with their written authority

[truth]
# Facts compared LOCALLY with each answer. Never sent. The log stores only the label that matched.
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


# ---------- config ----------

class ConfigError(ValueError):
    pass


def load_config(path: Path) -> dict:
    cfg = tomllib.loads(path.read_text())
    subj = cfg.get("subject", {})
    names = [n.strip() for n in subj.get("names", []) if isinstance(n, str) and n.strip()]
    if not names:
        raise ConfigError("[subject] names is empty")
    if len(names) > MAX_NAMES:
        raise ConfigError(f"at most {MAX_NAMES} names: this tool checks one person, not a list")
    if "Your Name" in names:
        raise ConfigError("replace the template name in [subject] names")
    if len(str(subj.get("attest", "")).strip()) < 10:
        raise ConfigError("[subject] attest is required: state that you are this person or act for them "
                          "with their written authority")
    truth = {k: [str(x) for x in (v if isinstance(v, list) else [v]) if str(x).strip()]
             for k, v in cfg.get("truth", {}).items()}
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
    return {"names": names, "truth": truth, "run": run, "models": models, "attest": str(subj["attest"]).strip()}


def controls_for(names: list[str], k: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    pool = [f"{f} {l}" for f in CONTROL_FIRST for l in CONTROL_LAST]
    rng.shuffle(pool)
    lowered = {n.lower() for n in names}
    return [c for c in pool if c.lower() not in lowered][:k]


def plan(cfg: dict) -> list[dict]:
    """Every call the run would make, in order. The only place prompts are built."""
    ctrls = controls_for(cfg["names"], int(cfg["run"]["controls"]), int(cfg["run"]["seed"]))
    out = []
    for m in cfg["models"]:
        for kind, names in (("subject", cfg["names"]), ("control", ctrls)):
            for name in names:
                for pid, tpl in PROBES.items():
                    for s in range(int(cfg["run"]["samples"])):
                        out.append({"provider": m["provider"], "model": m["model"], "kind": kind, "name": name,
                                    "probe": pid, "sample": s, "prompt": tpl.format(name=name)})
    return out


def leaks(prompt: str, cfg: dict) -> list[str]:
    """Truth labels whose values appear in a prompt. Must always be empty (checked before every send)."""
    low, names = prompt.lower(), " ".join(cfg["names"]).lower()
    return sorted({label for label, vals in cfg["truth"].items()
                   for v in vals if v.lower() in low and v.lower() not in names})


# ---------- providers ----------

def _post(url: str, body: dict, headers: dict, timeout: int = 60) -> dict:
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"content-type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=timeout) as r:  # noqa: S310 - URLs come from the user's config
        return json.loads(r.read().decode())


def _key(m: dict) -> str:
    env = m.get("key_env", "")
    if env and not os.environ.get(env):
        raise ConfigError(f"environment variable {env} is not set")
    return os.environ.get(env, "") if env else ""


def call_openai(m: dict, prompt: str) -> dict:
    base = m.get("base_url", "https://api.openai.com/v1").rstrip("/")
    key = _key(m)
    r = _post(f"{base}/chat/completions", {"model": m["model"], "messages": [{"role": "user", "content": prompt}]},
              {"authorization": f"Bearer {key}"} if key else {})
    return {"text": r["choices"][0]["message"]["content"] or "", "model_reported": r.get("model", ""),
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


def analyse(text: str, truth: dict) -> dict:
    low = text.lower()
    return {"unknown": bool(UNKNOWN.search(text)) or not text.strip(),
            "matched": sorted(label for label, vals in truth.items() if any(v.lower() in low for v in vals))}


def append(path: Path, rec: dict) -> dict:
    prev = "0" * 64
    if path.exists():
        lines = path.read_text().splitlines()
        if lines:
            prev = json.loads(lines[-1])["hash"]
    sealed = seal(rec, prev)
    with path.open("a") as f:
        f.write(json.dumps(sealed, ensure_ascii=False, sort_keys=True) + "\n")
    return sealed


def verify(path: Path) -> tuple[bool, str, int]:
    """(intact, head hash or the first problem, records checked)."""
    prev, n = "0" * 64, 0
    for n, line in enumerate(path.read_text().splitlines(), 1):
        rec = json.loads(line)
        if rec.get("prev") != prev:
            return False, f"record {n}: chain broken (prev does not match record {n - 1})", n
        body = {k: v for k, v in rec.items() if k != "hash"}
        if hashlib.sha256(canonical(body)).hexdigest() != rec.get("hash"):
            return False, f"record {n}: content does not match its hash (edited after logging)", n
        prev = rec["hash"]
    return True, prev, n


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def run(cfg: dict, out_dir: Path, caller=None, clock=now) -> Path:
    """Query every planned call and log it. `caller(model_cfg, prompt)` replaces the network in tests."""
    calls = plan(cfg)
    for c in calls:
        bad = leaks(c["prompt"], cfg)
        if bad:
            raise ConfigError(f"refusing to send: prompt would disclose [truth] {bad}")  # fail closed
    run_id = clock().replace(":", "").replace("+0000", "Z")
    d = out_dir / f"run-{run_id}"
    d.mkdir(parents=True, exist_ok=False)
    log = d / "log.jsonl"
    models = {(m["provider"], m["model"]): m for m in cfg["models"]}
    append(log, {"type": "run", "time": clock(), "tool_version": TOOL_VERSION, "probe_version": PROBE_VERSION,
                 "subject_names": cfg["names"], "attest": cfg["attest"], "truth_labels": sorted(cfg["truth"]),
                 "samples": int(cfg["run"]["samples"]), "controls": int(cfg["run"]["controls"]),
                 "grounding": "API calls: no web search unless the provider adds it"})
    for c in calls:
        m = models[(c["provider"], c["model"])]
        try:
            res = (caller or PROVIDERS[m["provider"]])(m, c["prompt"])
            err = ""
        except (urllib.error.URLError, KeyError, IndexError, TimeoutError, ConfigError, json.JSONDecodeError) as e:
            res, err = {"text": "", "model_reported": "", "response_id": ""}, f"{type(e).__name__}: {e}"
        a = analyse(res["text"], cfg["truth"] if c["kind"] == "subject" else {})
        append(log, {"type": "answer", "time": clock(), **c, "source": "api", "endpoint": m.get("base_url", "default"),
                     **res, "error": err, **a})
    return d


def add_manual(cfg: dict, run_dir: Path, model: str, name: str, probe: str, text: str, clock=now) -> dict:
    if name not in cfg["names"]:
        raise ConfigError("a hand-captured answer must be about a [subject] name")
    prompt = PROBES.get(probe, probe).format(name=name)
    return append(run_dir / "log.jsonl", {"type": "answer", "time": clock(), "provider": "manual", "model": model,
                                          "kind": "subject", "name": name, "probe": probe, "sample": 0,
                                          "prompt": prompt, "source": "manual", "endpoint": "chat app",
                                          "text": text, "model_reported": "", "response_id": "", "error": "",
                                          **analyse(text, cfg["truth"])})


# ---------- summary ----------

def summarize(log: Path) -> dict:
    recs = [json.loads(x) for x in log.read_text().splitlines()]
    head = recs[0] if recs and recs[0].get("type") == "run" else {}
    by = {}
    for r in recs:
        if r.get("type") != "answer" or r.get("error"):
            continue
        key = f'{r["provider"]}:{r["model"]}'
        s = by.setdefault(key, {"subject": [], "control": [], "matched": {}, "examples": []})
        s[r["kind"]].append(not r["unknown"])
        if r["kind"] == "subject":
            for label in r["matched"]:
                s["matched"][label] = s["matched"].get(label, 0) + 1
            if not r["unknown"] and len(s["examples"]) < 3:
                s["examples"].append({"probe": r["probe"], "text": r["text"][:300]})
    out = {}
    for key, s in by.items():
        rate = lambda xs: round(sum(xs) / len(xs), 2) if xs else None
        sub, ctl = rate(s["subject"]), rate(s["control"])
        strong = sorted(k for k, v in s["matched"].items() if v >= 2)
        if sub is None:
            verdict = "no answers"
        elif sub <= 0.2:
            verdict = "no association: it mostly says it doesn't know you"
        elif strong:
            verdict = "associates real details with your name: " + ", ".join(strong)
        elif ctl is not None and ctl >= sub - 0.2:
            verdict = "answers about anyone, including fictional names: its claims about you are likely invented"
        else:
            verdict = "makes claims about you that match nothing in your truth file: check them, they may be inaccurate"
        out[key] = {"subject_claim_rate": sub, "control_claim_rate": ctl, "matched": s["matched"],
                    "verdict": verdict, "examples": s["examples"]}
    return {"run": head, "models": out}


def report_md(run_dir: Path) -> str:
    ok, head, n = verify(run_dir / "log.jsonl")
    s = summarize(run_dir / "log.jsonl")
    r = s["run"]
    L = [f"# What AI models said about {', '.join(r.get('subject_names', []))}", "",
         f"Run started {r.get('time', '?')} (UTC) with Subrosa self-check {r.get('tool_version', '?')}, "
         f"probe set {r.get('probe_version', '?')}. {n} logged records; chain "
         + (f"intact, head hash `{head}`." if ok else f"**BROKEN**: {head}."), "",
         "Answers were collected through each provider's API unless marked as captured by hand. The same questions "
         f"were put to {r.get('controls', 0)} fictional names, to show how readily each model invents details. "
         "My own details were never sent: answers were compared with them on my own machine.", "",
         "| Model | Answers about me (claim rate) | Answers about fictional names | Details that matched mine | Reading |",
         "|---|---|---|---|---|"]
    for key, m in s["models"].items():
        matched = ", ".join(f"{k} ({v})" for k, v in sorted(m["matched"].items())) or "none"
        L.append(f"| {key} | {m['subject_claim_rate']} | {m['control_claim_rate']} | {matched} | {m['verdict']} |")
    L += ["", "## Examples", ""]
    for key, m in s["models"].items():
        for e in m["examples"]:
            L.append(f"- **{key}**, `{e['probe']}`: {e['text']!r}")
    L += ["", "## What this supports", "",
          "- Inaccurate statements: a request to correct them, or to stop them appearing (rectification).",
          "- Accurate but unwanted statements: a request to stop processing or erase (objection, erasure).",
          "- Re-run after the provider replies, and compare with `selfcheck.py diff`.", "",
          "The full log (`log.jsonl`) is attached; each record's hash covers its content and the previous record's "
          "hash, so a later edit is detectable with `selfcheck.py verify`. A hash chain shows the log was not edited "
          "after the fact by anyone without the means to rebuild it; it does not prove when it was made. To fix "
          "the time, timestamp the head hash with a third party.", "",
          "*Readings are heuristics over sampled answers, not findings about what a model contains.*"]
    return "\n".join(L) + "\n"


def diff(a: Path, b: Path) -> list[str]:
    sa, sb = summarize(a / "log.jsonl")["models"], summarize(b / "log.jsonl")["models"]
    lines = []
    for key in sorted(set(sa) | set(sb)):
        x, y = sa.get(key, {}), sb.get(key, {})
        lines.append(f"{key}: claim rate {x.get('subject_claim_rate')} -> {y.get('subject_claim_rate')}; "
                     f"matched {x.get('matched', {})} -> {y.get('matched', {})}")
    return lines


# ---------- CLI ----------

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
    r = sub.add_parser("report"); r.add_argument("run_dir")
    d = sub.add_parser("diff"); d.add_argument("before"); d.add_argument("after")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "init":
            p = Path(args.path)
            if p.exists():
                print(f"error: {p} exists; refusing to overwrite", file=sys.stderr)
                return 2
            p.write_text(TEMPLATE)
            os.chmod(p, 0o600)
            print(f"wrote {p} (mode 600). Fill in [subject], [truth] and [[model]], then run `plan`.")
            return 0
        if args.cmd in ("plan", "run", "add"):
            cfg = load_config(Path(args.config))
        if args.cmd == "plan":
            calls = plan(cfg)
            for p in sorted({(c["kind"], c["prompt"]) for c in calls}):
                print(f"[{p[0]}] {p[1]}")
            bad = sorted({lbl for c in calls for lbl in leaks(c["prompt"], cfg)})
            print(f"\n{len(calls)} calls across {len(cfg['models'])} model(s). [truth] values in prompts: "
                  + (f"YES {bad} - run will refuse" if bad else "none"))
            return 0
        if args.cmd == "run":
            d = run(cfg, Path(args.out))
            ok, head, n = verify(d / "log.jsonl")
            print(f"wrote {d} ({n} records, head {head[:16]}...)")
            for key, m in summarize(d / "log.jsonl")["models"].items():
                print(f"  {key}: {m['verdict']}")
            return 0
        if args.cmd == "add":
            rec = add_manual(cfg, Path(args.run_dir), args.model, args.name, args.probe,
                             Path(args.text_file).read_text())
            print(f"logged, hash {rec['hash'][:16]}...")
            return 0
        if args.cmd == "verify":
            ok, head, n = verify(Path(args.run_dir) / "log.jsonl")
            print(("intact" if ok else "BROKEN") + f": {n} records; " + (f"head {head}" if ok else head))
            return 0 if ok else 1
        if args.cmd == "report":
            sys.stdout.write(report_md(Path(args.run_dir)))
            return 0
        if args.cmd == "diff":
            print("\n".join(diff(Path(args.before), Path(args.after))))
            return 0
    except (ConfigError, FileNotFoundError, tomllib.TOMLDecodeError, FileExistsError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    sys.exit(main())
