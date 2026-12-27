#!/usr/bin/env python3
"""Subrosa structured-cell engine (ADR-0004). Stdlib only (tomllib, 3.11+).

A record is `taxonomy/data/<id>.toml`: instruments (dated), watches (dated,
sourced), and cells. A cell is one claim: (scope, axis, field) -> value, valid
over an interval, under an instrument, with graded evidence. `absent = true`
records that the regime has no such rule (located; nothing to fold).

Nothing about a record's state is asserted; all of it is derived:
  instrument state  = f(its dates, today)      bill/enacted/in-force/dead/superseded
  cell state        = f(instrument, from/until, today)   proposed/pending/in-force/expired
  verification      = f(evidence, doubt)       primary/secondary/suite/VERIFY/UNVERIFIED/not-located
  currency          = min(checked) over live instruments and watches
  depth             = f(required-field coverage)   STUB/SCAFFOLD/FULL
  floor             = fold of in-force cells through each field's `join`

Commands: check | render [--check] | status | floor | query AXIS.FIELD | horizon | breach | leverage
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "taxonomy" / "schema.toml"
DATA_DIR = ROOT / "taxonomy" / "data"
NOTE = "note"
STAGES = ["early-warning", "preliminary", "notification", "intermediate", "final"]
AUDIENCES = ["authority", "individuals", "media", "controller"]


# ---------- loading ----------

def load_schema(path: Path = SCHEMA_PATH) -> dict:
    raw = tomllib.loads(path.read_text())
    fields = {}
    for axis, a in raw["axis"].items():
        for name, spec in a.get("field", {}).items():
            fields[f"{axis}.{name}"] = spec
    raw["fields"] = fields
    return raw


def load_records(data_dir: Path = DATA_DIR) -> list[dict]:
    recs = []
    for p in sorted(data_dir.glob("*.toml")):
        r = tomllib.loads(p.read_text())
        r["_path"] = p
        recs.append(r)
    return recs


# ---------- derived state ----------

def instrument_state(inst: dict, today: dt.date) -> str:
    if inst.get("died"):
        return "dead"
    if inst.get("repealed") and inst["repealed"] <= today:
        return "superseded"
    if inst.get("in_force") and inst["in_force"] <= today:
        return "in-force"
    if inst.get("enacted") and inst["enacted"] <= today:
        return "enacted"
    # A commencement date with no `introduced` date is enacted law whose signing date was not
    # read. Recording it as a bill would hide a fixed future change; inventing a date would be worse.
    if inst.get("in_force") and not inst.get("introduced") and not inst.get("enacted"):
        return "enacted"
    return "bill"


def cell_state(cell: dict, insts: dict, today: dt.date) -> str:
    inst = insts[cell["instrument"]]
    ist = instrument_state(inst, today)
    if ist == "bill":
        return "proposed"
    if ist == "dead":
        return "dead"
    if cell.get("until") and cell["until"] <= today:
        return "expired"
    start = cell.get("from")
    if start is None and not cell.get("from_by"):
        start = inst.get("in_force")
    if start is None or start > today:
        return "pending"
    return "in-force"


def verification(cell: dict) -> str:
    if "value" not in cell and cell.get("field") != NOTE and not cell.get("absent"):
        return "not-located"
    if cell.get("evidence", "none") == "none":
        return "UNVERIFIED"
    return "VERIFY" if cell.get("doubt") else cell["evidence"]


def is_flagged(cell: dict) -> bool:
    return verification(cell) in ("VERIFY", "UNVERIFIED", "not-located")


def currency(rec: dict, today: dt.date) -> dt.date | None:
    dates = [i["checked"] for i in rec.get("instrument", [])
             if instrument_state(i, today) not in ("dead", "superseded") and i.get("checked")]
    dates += [w["checked"] for w in rec.get("watch", []) if w.get("checked")]
    return min(dates) if dates else None


def is_sectoral(rec: dict) -> bool:
    return rec.get("kind", "omnibus") == "sectoral"


def omnibus_axes(schema: dict) -> list[str]:
    return [a for a, spec in schema["axis"].items() if not spec.get("sectoral")]


def where_codes(regime: str) -> set[str]:
    """Jurisdiction codes a regime answers to: `us-ca-ccpa` -> {us}; `eu-gdpr-uk/uk` -> {eu, uk}."""
    rid, _, scope = regime.partition("/")
    return {rid.split("-")[0]} | ({scope} if scope else set())


def scopes(rec: dict) -> list[str]:
    return [""] + [v["id"] for v in rec.get("variant", [])]


def variant_live(rec: dict, scope: str, today: dt.date) -> bool:
    """A variant may name the `instrument` that creates it (a state law not yet in force).
    Until that instrument is in force the variant is not a regime: it must not inherit the
    base and fold as if the law applied."""
    if not scope:
        return True
    v = next((x for x in rec.get("variant", []) if x["id"] == scope), {})
    if "instrument" not in v:
        return True
    inst = next((i for i in rec.get("instrument", []) if i["id"] == v["instrument"]), None)
    return inst is not None and instrument_state(inst, today) == "in-force"


def regime_id(rec: dict, scope: str) -> str:
    return rec["id"] + (f"/{scope}" if scope else "")


def view(rec: dict, scope: str, today: dt.date, state: str = "in-force", conditional: bool = False) -> dict:
    """field key -> cell, for one regime (base overlaid by `scope`) in `state`.

    A cell carrying `condition` (schema `conditions`) binds only above a size threshold. It is
    left out of the ordinary view, so it never sets the baseline floor; `conditional=True`
    returns those cells alone, for the conditional tier."""
    insts = {i["id"]: i for i in rec.get("instrument", [])}
    out = {}
    if state == "in-force" and not variant_live(rec, scope, today):
        return out
    for layer in ([""] if not scope else ["", scope]):
        for c in rec.get("cell", []):
            if c.get("scope", "") != layer or c["field"] in (NOTE, "stage"):
                continue
            if bool(c.get("condition")) != conditional:
                continue
            if "value" not in c:
                # A variant that says the rule is absent must not inherit the base's value.
                if layer and c.get("absent") and cell_state(c, insts, today) == state:
                    out.pop(f'{c["axis"]}.{c["field"]}', None)
                continue
            if cell_state(c, insts, today) == state:
                out[f'{c["axis"]}.{c["field"]}'] = c
    return out


def depth(rec: dict, schema: dict, today: dt.date) -> tuple[str, int, int]:
    if is_sectoral(rec):
        axes = omnibus_axes(schema)
        hardened = {k.split(".")[0] for k in view(rec, "", today)} & set(axes)
        return "OVERLAY", len(hardened), len(axes)
    have = view(rec, "", today)
    for s in scopes(rec)[1:]:
        have = {**view(rec, s, today), **have}
    insts = {i["id"]: i for i in rec.get("instrument", [])}
    absent = {f'{c["axis"]}.{c["field"]}' for c in rec.get("cell", [])
              if c.get("absent") and cell_state(c, insts, today) == "in-force"}
    required = [k for k, s in schema["fields"].items() if s.get("required")]
    got = sum(1 for k in required if k in have or k in absent)
    axes_with_cells = {c["axis"] for c in rec.get("cell", [])}
    if got == len(required):
        label = "FULL"
    elif set(omnibus_axes(schema)) <= axes_with_cells:
        label = "SCAFFOLD"
    else:
        label = "STUB"
    return label, got, len(required)


# ---------- validation ----------

def _type_ok(spec: dict, value) -> str | None:
    t = spec["type"]
    if t == "enum":
        return None if value in spec["values"] else f"{value!r} not in enum {spec['values']}"
    if t == "int":
        return None if isinstance(value, int) and not isinstance(value, bool) else "expected int"
    if t == "bool":
        return None if isinstance(value, bool) else "expected bool"
    if t == "text":
        return None if isinstance(value, str) and value.strip() else "expected non-empty text"
    if t == "set":
        if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
            return "expected list of strings"
        if "values" in spec:
            bad = [v for v in value if v not in spec["values"]]
            return f"{bad} not in vocabulary" if bad else None
        return None
    return f"unknown schema type {t}"


# Languages a cell may quote its provision in, with the script direction the site needs.
NATIVE_LANGS = {"ja": "ltr", "ko": "ltr", "th": "ltr", "zh": "ltr", "vi": "ltr", "fr": "ltr", "de": "ltr",
                "it": "ltr", "pt": "ltr", "es": "ltr", "ar": "rtl"}
NATIVE_MAX = 400


def native_errors(where: str, c: dict) -> list[str]:
    """`native` quotes the cited provision in the language it was enacted in: an excerpt of the
    operative words, never the whole article, with the article in that language and an official
    source. The English `text` stays the reading; `native` is what it is a reading of."""
    n = c.get("native")
    if n is None:
        return []
    if not isinstance(n, dict):
        return [f"{where}: native must be a table with lang, text, cite and source"]
    errs = []
    if n.get("lang") not in NATIVE_LANGS:
        errs.append(f"{where}: native.lang {n.get('lang')!r} not in {sorted(NATIVE_LANGS)}")
    text = n.get("text")
    if not isinstance(text, str) or not text.strip():
        errs.append(f"{where}: native.text is empty")
    elif len(text) > NATIVE_MAX:
        errs.append(f"{where}: native.text is {len(text)} characters; quote the operative words only (at most {NATIVE_MAX})")
    if not isinstance(n.get("cite"), str) or not n["cite"].strip():
        errs.append(f"{where}: native.cite is empty")
    if not re.match(r"https?://", str(n.get("source", ""))):
        errs.append(f"{where}: native.source must be an http(s) URL")
    if set(n) - {"lang", "text", "cite", "source"}:
        errs.append(f"{where}: native has unknown keys {sorted(set(n) - {'lang', 'text', 'cite', 'source'})}")
    if "value" not in c and not c.get("absent") and c.get("field") != NOTE:
        errs.append(f"{where}: native quotes a provision, so the cell must hold a reading (a value, or the rule's absence)")
    return errs


def _evidence_errors(where: str, obj: dict, schema: dict, root: Path, today: dt.date,
                     need_url: bool = False) -> list[str]:
    errs = []
    ev = obj.get("evidence", "primary" if need_url else "none")
    if ev not in schema["evidence"]:
        return [f"{where}: evidence {ev!r} not in {schema['evidence']}"]
    src, chk = obj.get("source"), obj.get("checked")
    if ev == "none":
        if src or chk:
            errs.append(f"{where}: evidence=none must not carry source/checked (it would read as verified)")
        return errs
    if not src or not chk:
        errs.append(f"{where}: evidence={ev} requires both `source` and `checked`")
        return errs
    if not isinstance(chk, dt.date):
        errs.append(f"{where}: `checked` must be a date")
    elif chk > today + dt.timedelta(days=1):  # one day of slack: author in JST, CI runner in UTC
        errs.append(f"{where}: `checked` {chk} is in the future")
    is_url = src.startswith(("https://", "http://"))
    if ev == "suite":
        if is_url or not (root / src).exists():
            errs.append(f"{where}: evidence=suite needs a repo path that resolves, got {src!r}")
    elif not is_url:
        errs.append(f"{where}: evidence={ev} needs an http(s) source, got {src!r}")
    return errs


def stage_key(c: dict) -> str:
    return f'{c.get("audience")}:{c.get("stage")}' + (f'@{c["entity"]}' if c.get("entity") else "")


def stage_errors(where: str, c: dict, rec: dict) -> list[str]:
    """ADR-0012: a stage names what it is, who receives it and what it counts from; the chain
    of `after` links must end at the trigger."""
    errs = []
    if c.get("stage") not in STAGES:
        errs.append(f"{where}: stage {c.get('stage')!r} not in {STAGES}")
    if c.get("audience") not in AUDIENCES:
        errs.append(f"{where}: audience {c.get('audience')!r} not in {AUDIENCES}")
    if type(c.get("value")) is not int or c["value"] < 0:
        errs.append(f"{where}: a stage needs a whole number of hours, not {c.get('value')!r}")
    if errs:
        return errs
    peers = {stage_key(o): o for o in rec.get("cell", [])
             if o.get("field") == "stage" and o.get("scope", "") in ("", c.get("scope", ""))}
    seen, cur = set(), c
    while cur.get("after", "trigger") != "trigger":
        ref = cur["after"] if ":" in cur["after"] else f'{cur["audience"]}:{cur["after"]}'
        if ref in seen or ref not in peers:
            return errs + [f"{where}: after {c.get('after')!r} does not lead back to the trigger"]
        seen.add(ref)
        cur = peers[ref]
    return errs


def binds_everyone(c: dict) -> bool:
    """Whether a report is owed whatever the size of the breach and the kind of organisation."""
    return not (c.get("condition") or c.get("entity"))


def after_key(c: dict) -> str | None:
    """The key of the stage that `c` counts from; None for the trigger."""
    ref = c.get("after", "trigger")
    return None if ref == "trigger" else ref if ":" in ref else f'{c["audience"]}:{ref}'


def stage_timeline_errors(rec: dict, today: dt.date) -> list[str]:
    """ADR-0012, checked on every date the law changes: each stage in force still has the stage it counts from;
    an authority clock is one of its stages; and a report owed by some organisations, or above some size,
    never stands in for the one everyone owes."""
    stages = [c for c in rec.get("cell", []) if c.get("field") == "stage"]
    if not stages:
        return []
    dates = {today} | {o[k] for o in rec["cell"] + rec["instrument"] for k in ("from", "until", "in_force", "repealed")
                       if o.get(k)}
    errs = {}
    for s in scopes(rec):
        for day in sorted(dates):
            if not variant_live(rec, s, day):
                continue
            live, general, v = stage_view(rec, s, day), stage_view(rec, "", day), view(rec, s, day)
            for key, c in live.items():
                if after_key(c) and after_key(c) not in live:
                    errs.setdefault((s, key), f"{regime_id(rec, s)}: stage {key} counts from {after_key(c)}, "
                                              f"which is not in force on {day}")
                if key in general and binds_everyone(general[key]) and not binds_everyone(c):
                    errs.setdefault((s, key), f"{regime_id(rec, s)}: conditional stage {key} replaces the report everyone "
                                              f"owes on {day}; record what is owed below the threshold")
            owed = [c for c in live.values() if c["audience"] == "authority"]
            deadline = v.get("A8.authority_deadline_hours")
            mates = [c for c in owed if deadline and c["instrument"] == deadline["instrument"]]
            firsts = {c["value"] for c in mates if binds_everyone(c) and after_key(c) is None}
            if mates and deadline["value"] not in firsts:
                errs.setdefault((s, "deadline", deadline["value"]),
                                f"{regime_id(rec, s)}: authority_deadline_hours {deadline['value']} is not one of this regime's "
                                f"authority stages for everyone counted from the trigger {sorted(firsts)} on {day}")
            if owed and all(c.get("entity") for c in owed) and not deadline \
                    and v.get("A8.clock_model", {}).get("value") not in ("promptness-standard", "none"):
                errs.setdefault((s, None), f"{regime_id(rec, s)}: on {day} only some kinds of organisation have a report "
                                           "to the authority; record what everyone else owes")
    return list(errs.values())


def validate(rec: dict, schema: dict, today: dt.date, root: Path = ROOT) -> tuple[list[str], list[str]]:
    errs: list[str] = []
    warns: list[str] = []
    rid = rec.get("id", "?")
    if rec.get("schema") != schema["version"]:
        errs.append(f"{rid}: schema {rec.get('schema')!r} != {schema['version']!r}")
    if "_path" in rec and rec["_path"].stem != rid:
        errs.append(f"{rid}: id does not match filename {rec['_path'].name}")

    insts = {}
    for i in rec.get("instrument", []):
        iid = i.get("id", "?")
        if iid in insts:
            errs.append(f"{rid}: duplicate instrument {iid}")
        insts[iid] = i
        st = instrument_state(i, today)
        if st not in ("dead", "superseded"):
            errs += _evidence_errors(f"{rid}: instrument {iid}", i, schema, root, today, need_url=True)
        if i.get("in_force_by") and not i.get("in_force") and today > i["in_force_by"]:
            warns.append(f"DUE: {rid} instrument {iid} passed in_force_by {i['in_force_by']} with no in_force date")
    if not insts:
        errs.append(f"{rid}: no instruments")
    for w in rec.get("watch", []):
        errs += _evidence_errors(f"{rid}: watch {w.get('id', '?')}", w, schema, root, today, need_url=True)

    if rec.get("kind", "omnibus") not in ("omnibus", "sectoral"):
        errs.append(f"{rid}: kind must be omnibus or sectoral")
    def _todo(v):
        return ("TODO" in v) if isinstance(v, str) else any(_todo(x) for x in (v.values() if isinstance(v, dict) else v)) \
            if isinstance(v, (dict, list)) else False
    if _todo(rec):
        errs.append(f"{rid}: contains a TODO placeholder - a scaffold is not a record until every TODO is replaced")
    trig = rec.get("trigger")
    if is_sectoral(rec):
        if not trig or not trig.get("data") or not trig.get("where") or not str(trig.get("text", "")).strip():
            errs.append(f"{rid}: sectoral record needs [trigger] with data, where and text (S0)")
        else:
            bad = [d for d in trig["data"] if d not in schema["trigger_data"]]
            if bad:
                errs.append(f"{rid}: trigger.data {bad} not in vocabulary {schema['trigger_data']}")
            for pl in trig.get("within", []):
                spec = schema.get("place", {}).get(pl)
                if spec is None:
                    errs.append(f"{rid}: trigger.within {pl!r} is not a place in schema.toml")
                elif spec["country"] not in trig["where"]:
                    errs.append(f"{rid}: trigger.within {pl!r} is in {spec['country']!r}, which is not in trigger.where")
    elif trig or rec.get("interaction"):
        errs.append(f"{rid}: [trigger] / [[interaction]] are only legal on kind = \"sectoral\"")
    for n, it in enumerate(rec.get("interaction", [])):
        w = f"{rid}: interaction #{n}"
        if it.get("kind") not in schema["interaction_kinds"]:
            errs.append(f"{w}: kind {it.get('kind')!r} not in {schema['interaction_kinds']}")
        other = it.get("other")
        if other and not ((root / "taxonomy" / "data" / f"{other}.toml").exists()
                          or (root / "taxonomy" / f"regulatory-taxonomy--{other}.md").exists()):
            errs.append(f"{w}: other record {other!r} does not exist")
        if not str(it.get("text", "")).strip():
            errs.append(f"{w}: needs text")
        errs += _evidence_errors(w, it, schema, root, today)

    variants = {v["id"] for v in rec.get("variant", [])}
    for v in rec.get("variant", []):
        if "instrument" in v and v["instrument"] not in {i.get("id") for i in rec.get("instrument", [])}:
            errs.append(f"{rid}: variant {v['id']!r} names instrument {v['instrument']!r}, which does not exist")
    intervals: dict[tuple, list] = {}
    for n, c in enumerate(rec.get("cell", [])):
        key = f'{c.get("axis")}.{c.get("field")}'
        where = f"{rid}: cell #{n} {key}" + (f"@{c['scope']}" if c.get("scope") else "")
        if c.get("axis") not in schema["axis"]:
            errs.append(f"{where}: unknown axis")
            continue
        if schema["axis"][c["axis"]].get("sectoral") and not is_sectoral(rec):
            errs.append(f"{where}: axis {c['axis']} is only legal on a sectoral record")
        if c.get("scope", "") and c["scope"] not in variants:
            errs.append(f"{where}: scope {c['scope']!r} is not a declared variant")
        if c.get("instrument") not in insts:
            errs.append(f"{where}: instrument {c.get('instrument')!r} not declared")
            continue
        if c["field"] == NOTE:
            if not str(c.get("text", "")).strip():
                errs.append(f"{where}: note needs `text`")
        elif key not in schema["fields"]:
            errs.append(f"{where}: field not in schema")
            continue
        elif c.get("absent"):
            if "value" in c or not str(c.get("text", "")).strip():
                errs.append(f"{where}: `absent = true` means the regime has no such rule - give `text`, not a value")
        elif "value" in c:
            bad = _type_ok(schema["fields"][key], c["value"])
            if bad:
                errs.append(f"{where}: {bad}")
        elif c.get("evidence", "none") != "none":
            errs.append(f"{where}: no value (not located) cannot carry evidence")
        errs += _evidence_errors(where, c, schema, root, today)
        errs += native_errors(where, c)
        if c["field"] == "stage":
            errs += stage_errors(where, c, rec)
            if "entity" in c and c["entity"] not in schema["entities"]:
                errs.append(f"{where}: entity {c['entity']!r} not in {sorted(schema['entities'])}")
        elif "entity" in c:
            errs.append(f"{where}: only a stage can name an entity")
        if c["field"] == "clock_start" and c.get("audience", AUDIENCES[0]) not in AUDIENCES:
            errs.append(f"{where}: audience {c['audience']!r} not in {AUDIENCES}")
        if c.get("condition") is not None:
            kind_key = f'{c["axis"]}.threshold_kind'
            if c["condition"] not in schema["conditions"]:
                errs.append(f"{where}: condition {c['condition']!r} not in {schema['conditions']}")
            elif "value" not in c or c["field"] == NOTE:
                errs.append(f"{where}: only a cell with a value can carry a condition")
            elif kind_key not in schema["fields"]:
                errs.append(f"{where}: axis {c['axis']} has no threshold_kind field, so a condition cannot be tied to a threshold")
            elif not any(o.get("axis") == c["axis"] and o.get("field") == "threshold_kind" and o.get("value") == c["condition"]
                         and o.get("instrument") == c["instrument"] and o.get("scope", "") == c.get("scope", "")
                         for o in rec.get("cell", [])):
                errs.append(f"{where}: condition {c['condition']!r} needs a threshold_kind = {c['condition']!r} cell "
                            "for the same instrument and scope")
        if c["field"] == "threshold_kind" and c.get("value") in schema["conditions"]:
            for m, o in enumerate(rec.get("cell", [])):
                if (o.get("axis") == c["axis"] and o.get("instrument") == c["instrument"]
                        and o.get("scope", "") == c.get("scope", "") and "value" in o
                        and schema["fields"].get(f'{o["axis"]}.{o["field"]}', {}).get("join") == "min"
                        and o.get("condition") != c["value"]):
                    errs.append(f"{where}: threshold is {c['value']!r}, so cell #{m} {o['axis']}.{o['field']} "
                                f"must carry condition = {c['value']!r} - otherwise it sets the baseline floor")
        for t in c.get("tags", []):
            if t.get("mode") not in schema["tag_modes"]:
                errs.append(f"{where}: tag mode {t.get('mode')!r} unknown")
        for p in c.get("p", []):
            if p not in schema["principles"]:
                errs.append(f"{where}: principle {p!r} unknown")

        ist = instrument_state(insts[c["instrument"]], today)
        if ist in ("bill", "dead") and (c.get("from") or c.get("from_by")):
            errs.append(f"{where}: instrument is a {ist} - a cell under it cannot have a commencement date")
        if c.get("from") and c.get("from_by"):
            errs.append(f"{where}: `from` and `from_by` are mutually exclusive")
        if c.get("from_by") and today > c["from_by"]:
            warns.append(f"DUE: {where} passed from_by {c['from_by']} - record the actual `from` date")
        if c.get("from") and c.get("until") and c["until"] <= c["from"]:
            errs.append(f"{where}: until <= from")
        if c["field"] != NOTE and ist not in ("bill", "dead") and not c.get("from_by"):
            start = c.get("from") or insts[c["instrument"]].get("in_force")
            if start is not None or ist == "in-force":
                lo = start or dt.date.min
                hi = c.get("until") or dt.date.max
                is_stage = c["field"] == "stage"  # a view shows one cell per stage, whatever its condition
                slot = intervals.setdefault((c.get("scope", ""), key, None if is_stage else c.get("condition"),
                                             c.get("stage"), c.get("audience"), c.get("entity")), [])
                for (a, b, m) in slot:
                    if lo < b and a < hi:
                        errs.append(f"{where}: in-force interval overlaps cell #{m}{' for the same stage' if is_stage else ''}"
                                    " - close the earlier one with `until`")
                slot.append((lo, hi, n))

    if not errs:
        errs += stage_timeline_errors(rec, today)
    cur = currency(rec, today)
    if cur is None:
        errs.append(f"{rid}: no dated instrument/watch check - currency cannot be derived")
    elif (today - cur).days > schema["stale_days"]:
        warns.append(f"STALE ({(today - cur).days}d): {rid} - oldest watch/instrument check is {cur}")
    return errs, warns


# ---------- floor ----------

def join(spec: dict, items: list[tuple[str, object]]):
    """Fold (regime, value) pairs. Returns (floor value, [setter regimes])."""
    j = spec.get("join", "none")
    if j == "none" or not items:
        return None, []
    if j == "union":
        merged: dict[str, list[str]] = {}
        for regime, vals in items:
            for v in vals:
                merged.setdefault(v, []).append(regime)
        return sorted(merged), sorted({r for rs in merged.values() for r in rs})
    if j == "rank":
        score = lambda v: spec["values"].index(v)
    elif j == "min":
        score = lambda v: -v
    elif j == "max":
        score = lambda v: v
    elif j == "any":
        score = lambda v: int(bool(v))
    else:
        raise ValueError(f"unknown join {j}")
    best = max(score(v) for _, v in items)
    winners = [(r, v) for r, v in items if score(v) == best]
    return winners[0][1], sorted(r for r, _ in winners)


def fired_overlays(recs: list[dict], regimes: set[str], data: set[str], overlays: set[str],
                   places: set[str] | None = None, place_countries: frozenset = frozenset()) -> list[dict]:
    """Sectoral records that join the fold: named explicitly, or whose S0 data class was
    asked for AND whose `where` matches a selected regime AND, for an overlay confined to
    sub-national places (`trigger.within`), one of those places is selected. `places=None`
    means the caller made no place selection (a whole-suite fold), so nothing is filtered.
    The entity-class half of S0 cannot be decided by a tool - the caller must confirm it
    from the trigger text."""
    known = sorted(r["id"] for r in recs if is_sectoral(r))
    if unknown := sorted(set(overlays) - set(known)):
        raise ValueError(f"unknown overlay(s) {', '.join(unknown)}; known: {', '.join(known)}")
    codes = (set().union(*(where_codes(r) for r in regimes)) if regimes else set()) | set(place_countries)
    out = []
    for rec in recs:
        if not is_sectoral(rec):
            continue
        t = rec["trigger"]
        hit = sorted(data & set(t["data"]))
        if rec["id"] in overlays:
            why = "named with --overlays"
        elif hit and codes & set(t["where"]) and (places is None or not t.get("within") or places & set(t["within"])):
            at = sorted(places & set(t["within"])) if places is not None and t.get("within") else sorted(codes & set(t["where"]))
            why = f"data class {', '.join(hit)} in {', '.join(at)}"
        else:
            continue
        out.append({"id": rec["id"], "why": why, "confirm": t["text"]})
    return out


def floor(recs: list[dict], schema: dict, today: dt.date, regimes: set[str] | None = None,
          data: set[str] | None = None, overlays: set[str] | None = None,
          places: set[str] | None = None) -> dict:
    views, where = {}, {}
    for rec in recs:
        if is_sectoral(rec):
            continue
        for s in scopes(rec):
            rg = regime_id(rec, s)
            if (regimes is None or rg in regimes) and variant_live(rec, s, today):
                views[rg] = view(rec, s, today)
                where[rg] = (rec, s)
    countries = frozenset(schema["place"][p]["country"] for p in (places or ()) if p in schema.get("place", {}))
    fired = fired_overlays(recs, set(views), data or set(), overlays or set(), places, countries)
    by_id = {r["id"]: r for r in recs}
    for f in fired:
        views[f["id"]] = view(by_id[f["id"]], "", today)
        where[f["id"]] = (by_id[f["id"]], "")
    cond = {rg: view(rec, s, today, conditional=True) for rg, (rec, s) in where.items()}
    out = {}
    for key, spec in schema["fields"].items():
        items = [(rg, v[key]["value"]) for rg, v in views.items() if key in v]
        value, setters = join(spec, items)
        if setters:
            flagged = sorted(rg for rg in setters if is_flagged(views[rg][key]))
            # A floor is only in doubt when no clean cell supports it.
            unverified = flagged if len(flagged) == len(setters) else []
            out[key] = {"floor": value, "set_by": setters, "join": spec["join"],
                        "regimes_with_value": len(items), "setter_not_verified": unverified}
            extra = [(rg, v[key]["value"]) for rg, v in cond.items() if key in v]
            tier, tier_by = join(spec, items + extra)
            if extra and tier != value:
                out[key]["conditional"] = {
                    "floor": tier, "set_by": tier_by,
                    "when": {rg: _threshold_text(*where[rg], cond[rg][key], schema) for rg in tier_by if key in cond[rg]}}
    return {"as_of": today.isoformat(), "regimes": sorted(views), "overlays": fired, "fields": out}


def _threshold_text(rec: dict, scope: str, c: dict, schema: dict) -> str:
    """The threshold a conditional cell is tied to: the same record, scope and instrument's
    `threshold` cell on that axis."""
    for o in rec.get("cell", []):
        if (o.get("axis") == c["axis"] and o.get("field") == "threshold" and o.get("instrument") == c["instrument"]
                and o.get("scope", "") == scope and "value" in o):
            return o["value"]
    return f"above a {c['condition']} threshold"


def _tier_note(f: dict) -> str:
    t = f.get("conditional")
    if not t:
        return ""
    return f"; {_fmt_value(t['floor'])} above a size threshold ({', '.join(t['set_by'])})"


# ---------- rendering (deterministic: no dependence on today's date) ----------

def _fmt_value(v) -> str:
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, list):
        return ", ".join(v) if v else "(none)"
    return str(v)


def _when(c: dict, insts: dict) -> str:
    inst = insts[c["instrument"]]
    if inst.get("died"):
        return f"dead bill ({inst['id']})"
    if not inst.get("enacted") and not inst.get("in_force"):
        return f"**proposed** ({inst['id']}, not law)"
    if c.get("from_by"):
        return f"**enacted, in force by {c['from_by']}** (date not yet fixed)"
    start = c.get("from") or inst.get("in_force")
    if start is None:
        return "**enacted, commencement not fixed**"
    s = f"from {start}"
    return s + (f" until {c['until']}" if c.get("until") else "")


def _flag(c: dict) -> str:
    v = verification(c)
    if not is_flagged(c):
        return ""
    if v == "VERIFY":
        return f" `[VERIFY - {c['doubt']}]`"
    if v == "UNVERIFIED":
        return " `[UNVERIFIED - confirm against primary source]`"
    return " *not located*"


def _cell_line(c: dict, insts: dict, show_axis: bool = False) -> str:
    scope = f"[{c['scope']}] " if c.get("scope") else ""
    head = f"- {scope}" + (f"**{c['axis']}** " if show_axis else "")
    if c["field"] == "stage":
        head += f"`stage {c['stage']} -> {c['audience']}` ({c.get('after', 'trigger')} + **{c['value']} h**)"
    elif c["field"] != NOTE:
        head += f"`{c['field']}:` " + (f"**{_fmt_value(c['value'])}**" if "value" in c
                                         else "**none**" if c.get("absent") else "")
    bits = [head.rstrip()]
    if c.get("text"):
        bits.append(("- " if "value" in c or c.get("absent") else "") + c["text"].strip())
    if c.get("cite"):
        bits.append(f"({c['cite']})")
    line = " ".join(bits) + _flag(c)
    meta = [_when(c, insts)]
    if c.get("condition"):
        meta.append(f"binds only above a {c['condition']} threshold - conditional tier, not the baseline floor")
    if c.get("p"):
        meta.append("/".join(c["p"]))
    for t in c.get("tags", []):
        meta.append(f"`{t['mode']}`" + (f" when {t['when']}" if t.get("when") else ""))
    if c.get("evidence", "none") != "none":
        src = c["source"]
        link = f"[{c['evidence']}]({src})" if src.startswith("http") else f"{c['evidence']}: `{src}`"
        meta.append(f"{link}, {c['checked']}")
    return line + "  \n  <sub>" + " · ".join(meta) + "</sub>"


def render(rec: dict, schema: dict) -> str:
    insts = {i["id"]: i for i in rec["instrument"]}
    cur = currency(rec, dt.date.max)
    sectoral = is_sectoral(rec)
    kind = "Sectoral Record" if sectoral else "Record"
    profile = "sectoral overlay S0-S5" if sectoral else "structured cells"
    L = [f"# {kind}: {rec['title']}", "",
         f"> **GENERATED** from `taxonomy/data/{rec['id']}.toml` by `tools/subrosa.py render`. "
         "Edit the data file, not this page.", "",
         "| | |", "|---|---|",
         f"| **Record** | `{rec['id']}` · **Schema:** v{rec['schema']} ({profile}, ADR-0004) |",
         f"| **Current as of** | {cur} (derived: oldest instrument/watch check) |"]
    if rec.get("variant"):
        L.append("| **Variants** | " + " · ".join(f"`{v['id']}` {v['name']}" + (" *(not yet in force)*" if "instrument" in v else "") for v in rec["variant"]) + " |")
    L += ["", "## Instruments", "", "| id | instrument | dates | checked |", "|---|---|---|---|"]
    for i in rec["instrument"]:
        dates = " · ".join(f"{k.replace('_', ' ')} {i[k]}" for k in
                           ("introduced", "enacted", "in_force", "in_force_by", "died", "repealed") if i.get(k))
        chk = f"{i['checked']} ([source]({i['source']}))" if i.get("checked") else "-"
        L.append(f"| `{i['id']}` | {i['name']}" + (f" - {i['note']}" if i.get("note") else "") + f" | {dates} | {chk} |")
    if rec.get("watch"):
        L += ["", "## Standing watches", "", "| watch | finding | checked |", "|---|---|---|"]
        for w in rec["watch"]:
            L.append(f"| {w['question']} | {w['finding']} | {w['checked']} ([source]({w['source']})) |")
    if rec.get("summary"):
        L += ["", rec["summary"].strip()]
    cells = rec.get("cell", [])
    if not sectoral:
        for axis in omnibus_axes(schema):
            L += ["", f"## {axis} - {schema['axis'][axis]['name']}", ""]
            mine = [c for c in cells if c["axis"] == axis]
            L += [_cell_line(c, insts) for c in mine] or ["*not populated*"]
        return "\n".join(L) + "\n"

    t = rec["trigger"]
    L += ["", "## S0 - Scope trigger", "",
          f"**Data:** {', '.join(t['data'])} · **Where:** {', '.join(t['where'])}"
          + (f" · **Within:** {', '.join(f'{schema['place'][x]['name']} ({x})' for x in t['within'])}" if t.get("within") else "")
          + (f" · ({t['cite']})" if t.get("cite") else ""), "", t["text"].strip()]
    L += ["", "## S1 - Enforcement", ""]
    L += [_cell_line(c, insts) for c in cells if c["axis"] == "A1"] or ["*not populated*"]
    L += ["", "## S2 - Obligation spine", ""]
    L += [_cell_line(c, insts) for c in cells if c["axis"] == "S2"] or ["*not populated*"]
    L += ["", "## S3 - Overlay map (values imposed when S0 fires)", ""]
    s3 = [c for c in cells if c["axis"] not in ("A1", "S2", "S5")]
    order = {a: n for n, a in enumerate(schema["axis"])}
    L += [_cell_line(c, insts, show_axis=True) for c in sorted(s3, key=lambda c: order[c["axis"]])] or ["*not populated*"]
    L += ["", "## S4 - Interactions", ""]
    for it in rec.get("interaction", []):
        other = f" `{it['other']}`" if it.get("other") else ""
        L.append(f"- **{it['kind']}**{other} - {it['text'].strip()}" + (f" ({it['cite']})" if it.get("cite") else ""))
    if not rec.get("interaction"):
        L.append("*not populated*")
    L += ["", "## S5 - Defined lists", ""]
    L += [_cell_line(c, insts) for c in cells if c["axis"] == "S5"] or ["*not populated*"]
    return "\n".join(L) + "\n"


def md_path(rec: dict) -> Path:
    return ROOT / "taxonomy" / f"regulatory-taxonomy--{rec['id']}.md"


# ---------- sweep agenda ----------

DERIVED_PAGES = {"floor", "floor-computed", "conflicts", "arch-rollup", "stubs"}


def agenda(recs: list[dict], schema: dict, today: dt.date, within: int = 120) -> dict:
    """Everything a currency sweep has to look at, oldest first. Pure function of data + date."""
    import re
    limit = schema["stale_days"]
    checks, upcoming, flagged, overdue = [], [], [], []
    horizon_end = today + dt.timedelta(days=within)
    for rec in recs:
        insts = {i["id"]: i for i in rec.get("instrument", [])}
        for i in rec.get("instrument", []):
            st = instrument_state(i, today)
            if st in ("dead", "superseded"):
                continue
            q = {"bill": "Has this passed, changed, or died?",
                 "enacted": "Has a commencement date been fixed? Any delegated rules issued?",
                 "in-force": "Amended, superseded, or new implementing rules since the last check?"}[st]
            checks.append({"record": rec["id"], "kind": "instrument", "id": i["id"], "state": st,
                           "question": f"{i['name']}: {q}", "checked": i["checked"],
                           "age": (today - i["checked"]).days, "source": i["source"]})
            for k in ("in_force", "in_force_by"):
                if i.get(k) and today < i[k] <= horizon_end:
                    upcoming.append({"date": i[k], "record": rec["id"],
                                     "what": f"{i['name']} - {k.replace('_', ' ')}"})
        for w in rec.get("watch", []):
            checks.append({"record": rec["id"], "kind": "watch", "id": w["id"], "state": "",
                           "question": w["question"], "checked": w["checked"],
                           "age": (today - w["checked"]).days, "source": w["source"],
                           "last_finding": w["finding"]})
        for c in rec.get("cell", []):
            key = f'{c["axis"]}.{c["field"]}'
            label = c.get("text", "")[:90] if c["field"] == NOTE else f"{key} = {_fmt_value(c.get('value'))}"
            for k in ("from", "from_by"):
                if c.get(k) and today < c[k] <= horizon_end:
                    verb = "goes live" if k == "from" else "must have commenced by this date"
                    upcoming.append({"date": c[k], "record": rec["id"], "what": f"{label} - {verb}"})
            if c.get("from_by") and today > c["from_by"]:
                overdue.append({"record": rec["id"], "why": f"{key} passed from_by {c['from_by']} with no `from` recorded"})
            if is_flagged(c):
                flagged.append({"record": rec["id"], "cell": key, "state": verification(c),
                                "doubt": c.get("doubt", "")})
    checks.sort(key=lambda x: -x["age"])
    upcoming.sort(key=lambda x: x["date"])
    for ch in checks:
        if ch["age"] > limit:
            overdue.append({"record": ch["record"], "why": f"{ch['kind']} `{ch['id']}` last checked {ch['age']}d ago"})
    structured = {r["id"] for r in recs}
    prose = []
    for p in sorted((ROOT / "taxonomy").glob("regulatory-taxonomy--*.md")):
        rid = p.stem.split("--", 1)[1]
        if rid in structured or rid in DERIVED_PAGES:
            continue
        line = next((l for l in p.read_text().splitlines() if "urrent as of" in l), "")
        m = re.search(r"20\d\d-\d\d-\d\d", line)
        if m:
            age = (today - dt.date.fromisoformat(m.group(0))).days
            prose.append({"record": rid, "stamped": m.group(0), "age": age})
            if age > limit:
                overdue.append({"record": rid, "why": f"prose record stamped {age}d ago (not structured: the stamp is unsupported)"})
    return {"as_of": today, "stale_days": limit, "overdue": overdue, "checks": checks,
            "upcoming": upcoming, "flagged": flagged, "prose": prose}


def agenda_text(ag: dict, md: bool = False) -> str:
    h = (lambda t: f"\n## {t}\n") if md else (lambda t: f"\n== {t} ==")
    L = [f"Currency sweep agenda as of {ag['as_of']} (stale after {ag['stale_days']} days)"]
    if md:
        L += ["", "Generated by `tools/subrosa.py sweep --md`. Protocol: `.fable/04-currency-sweep.md`. "
                  "Close this issue by landing a PR that updates the `checked`, `source` and `finding` "
                  "fields - not by editing a date."]
    L.append(h(f"Overdue ({len(ag['overdue'])})"))
    L += [f"- `{o['record']}` - {o['why']}" for o in ag["overdue"]] or ["- nothing overdue"]
    L.append(h(f"Going live in the look-ahead window ({len(ag['upcoming'])})"))
    L += [f"- {u['date']} `{u['record']}` - {u['what']}" for u in ag["upcoming"]] or ["- nothing"]
    L.append(h("Checks, oldest first"))
    for c in ag["checks"]:
        last = f" Last finding: {c['last_finding']}" if c.get("last_finding") else ""
        L.append(f"- [{c['age']}d] `{c['record']}` {c['kind']} `{c['id']}` - {c['question']}{last} ([last source]({c['source']}))"
                 if md else f"- [{c['age']:>3}d] {c['record']:<18} {c['kind']:<10} {c['id']:<22} {c['question'][:110]}")
    L.append(h(f"Flagged cells ({len(ag['flagged'])})"))
    for f in ag["flagged"]:
        L.append(f"- `{f['record']}` {f['cell']} - {f['state']}" + (f": {f['doubt']}" if f["doubt"] else ""))
    L.append(h(f"Prose records not yet structured ({len(ag['prose'])})"))
    L += [f"- `{p['record']}` - stamped {p['stamped']} ({p['age']}d)" for p in ag["prose"]]
    return "\n".join(L)


# ---------- CLI ----------

def check_all(today: dt.date) -> tuple[list[str], list[str], list[dict], dict]:
    schema = load_schema()
    recs = load_records()
    errs, warns = [], []
    seen = set()
    for r in recs:
        if r.get("id") in seen:
            errs.append(f"duplicate record id {r.get('id')}")
        seen.add(r.get("id"))
        e, w = validate(r, schema, today)
        errs += e
        warns += w
    if not errs:
        crates = load_crates()
        errs += validate_crates(crates, schema)
        errs += validate_conflicts(load_conflicts(), recs, schema, crates)
        errs += validate_questions(load_questions(), recs, schema, today)
        errs += validate_places(load_places(), load_map(), recs)
        errs += validate_changes(load_changes(), recs, today)
    return errs, warns, recs, schema


# ---------- provenance, scoping, export ----------

GRADE = ["primary", "secondary", "suite", "VERIFY", "UNVERIFIED", "not-located"]


def _regime_cell(by_id: dict, regime: str, key: str, today: dt.date) -> dict:
    rid, _, scope = regime.partition("/")
    return view(by_id[rid], scope, today)[key]


def provenance(recs: list[dict], schema: dict, today: dt.date, res: dict) -> dict:
    """For each floor value in `res` (a floor() result): the evidence behind it.
    `best` is the strongest grade among the setters. For a union it is the weakest
    element's best grade - a union is only as well sourced as its least-sourced member."""
    by_id = {r["id"]: r for r in recs}
    out = {}
    for key, f in res["fields"].items():
        cells = {rg: _regime_cell(by_id, rg, key, today) for rg in f["set_by"]}
        rank = lambda rg: GRADE.index(verification(cells[rg]))
        entry = lambda rg: {"regime": rg, "grade": verification(cells[rg]), "cite": cells[rg].get("cite", ""),
                            "source": cells[rg].get("source", ""), "checked": str(cells[rg].get("checked", ""))}
        order = sorted(cells, key=lambda rg: (rank(rg), rg))
        row = {"best": verification(cells[order[0]]), "setters": [entry(rg) for rg in order]}
        if f["join"] == "union":
            elems = {}
            for e in f["floor"]:
                holders = [rg for rg in order if e in cells[rg]["value"]]
                elems[e] = {"best": verification(cells[holders[0]]), "regime": holders[0],
                            "cite": cells[holders[0]].get("cite", "")}
            weakest = max(elems, key=lambda e: (GRADE.index(elems[e]["best"]), e))
            row.update(elements=elems, best=elems[weakest]["best"], weakest_element=weakest)
        out[key] = row
    return out


def resolve_markets(recs: list[dict], markets: set[str], schema: dict | None = None
                    ) -> tuple[set[str], list[str], list[str], set[str]]:
    """Market codes or regime ids -> regimes and places. A code selects a base regime by its
    country prefix and a variant by its scope code; it never pulls in a variant by country
    alone, because a variant is not always sub-national (eu-gdpr-uk/uk). `<country>-<state>` also
    selects a record that is that state's own law (`us-ca` -> us-ca-ccpa). A place code (schema
    `place`) selects that place and the omnibus regimes that govern it; a bare country code
    selects every place in the country. Returns (regimes, unknown codes, variants left out
    that share a selected record, places)."""
    all_rg = {regime_id(r, s): r for r in recs if not is_sectoral(r) for s in scopes(r)}
    place = (schema or {}).get("place", {})
    if not markets:
        raise ValueError(f"no market given; known: {', '.join(market_codes(recs, schema))}")
    # A bare code that is also a country prefix means the country (`ca` is Canada, `in` is India);
    # the state or province of the same letters is reached as `<country>-<code>` (`us-ca`, `us-in`).
    countries = {rg.split("-")[0] for rg in all_rg if "/" not in rg}
    picked, unknown, places = set(), [], set()
    for m in sorted(markets):
        hit = {rg for rg in all_rg if rg == m
               or ("/" not in rg and rg.split("-")[0] == m)
               or ("/" in rg and rg.split("/")[1] == m and m not in countries)
               or ("/" in rg and m == f'{rg.split("-")[0]}-{rg.split("/")[1]}')
               or ("-" in m and rg.startswith(m + "-") and not all_rg[rg].get("variant"))}
        for p, spec in place.items():
            if m in (p, f'{spec["country"]}-{p}'):
                hit |= set(spec["regimes"])
                places.add(p)
            elif any("/" in rg and rg == m and rg.split("-")[0] == spec["country"] and rg.split("/")[1] == p for rg in hit):
                places.add(p)
        places |= {p for p, spec in place.items() if spec["country"] == m}
        if not hit and m not in places:
            unknown.append(m)
        picked |= hit
    left = sorted(rg for rg in all_rg if "/" in rg and rg not in picked and rg.split("/")[0] in picked)
    return picked, unknown, left, places


def market_codes(recs: list[dict], schema: dict | None = None) -> list[str]:
    codes = set((schema or {}).get("place", {}))
    for r in recs:
        if not is_sectoral(r):
            codes.add(r["id"].split("-")[0])
            codes |= {v["id"] for v in r.get("variant", [])}
    return sorted(codes)


def scope_report(recs: list[dict], schema: dict, today: dt.date, markets: set[str],
                 data: set[str], within: int = 365) -> dict:
    regimes, unknown, left, places = resolve_markets(recs, markets, schema)
    if unknown:
        raise ValueError(f"unknown market code(s) {', '.join(unknown)}; known: {', '.join(market_codes(recs, schema))}")
    bad = sorted(data - set(schema["trigger_data"]))
    if bad:
        raise ValueError(f"unknown data class(es) {', '.join(bad)}; known: {', '.join(schema['trigger_data'])}")
    res = floor(recs, schema, today, regimes, data, places=places)
    prov = provenance(recs, schema, today, res)
    fired = {o["id"] for o in res["overlays"]}
    codes = (set().union(*(where_codes(r) for r in regimes)) if regimes else set()) | {
        schema["place"][p]["country"] for p in places}
    dormant = [{"id": r["id"], "data": [] if data & set(r["trigger"]["data"]) else r["trigger"]["data"],
                "needs_place": sorted(set(r["trigger"].get("within", [])) - places)
                if r["trigger"].get("within") and not places & set(r["trigger"]["within"]) else []}
               for r in recs
               if is_sectoral(r) and r["id"] not in fired and codes & set(r["trigger"]["where"])]
    in_scope = {rg.partition("/")[0] for rg in regimes} | fired
    horizon, limit = [], today + dt.timedelta(days=within)
    for rec in recs:
        if rec["id"] not in in_scope:
            continue
        insts = {i["id"]: i for i in rec["instrument"]}
        for c in rec.get("cell", []):
            rg = regime_id(rec, c.get("scope", ""))
            if c.get("scope") and rg not in regimes:
                continue
            st = cell_state(c, insts, today)
            if st not in ("pending", "proposed"):
                continue
            start = c.get("from") or c.get("from_by") or insts[c["instrument"]].get("in_force")
            if st == "pending" and start and start > limit:
                continue
            horizon.append({"regime": rg, "state": st, "cell": f'{c["axis"]}.{c["field"]}',
                            "value": c.get("value"), "when": _when(c, insts).replace("**", ""),
                            "text": c.get("text", "")})
    horizon.sort(key=lambda x: (x["state"], x["regime"], x["cell"]))
    required = [k for k, sp in schema["fields"].items() if sp.get("required")]
    conflicts = applicable_conflicts(conflict_view(load_conflicts(), recs, schema, today), regimes | fired, data)
    code = [{"crate": n, "axis": sv["axis"], "claim": sv["claim"], "system_must": sv["system_must"]}
            for n, meta in load_crates().items() for sv in meta.get("serves", [])]
    return {"as_of": today.isoformat(), "markets": sorted(markets), "data": sorted(data),
            "conflicts": conflicts, "code": code,
            "regimes": sorted(regimes), "places": sorted(places),
            "regimes_not_yet_in_force": sorted(rg for rg in regimes if not variant_live(
                next(r for r in recs if r["id"] == rg.partition("/")[0]), rg.partition("/")[2], today)), "variants_not_selected": left, "overlays_fired": res["overlays"],
            "overlays_dormant": dormant, "floor": res["fields"], "provenance": prov,
            "unanswered": [k for k in required if k not in res["fields"] and schema["fields"][k]["join"] != "none"],
            "horizon": horizon,
            "disclaimer": "Not legal advice. A floor is a design target, not a compliance finding; "
                          "overlays fire on data class and place only - confirm the entity test yourself."}


def scope_text(rep: dict, md: bool = False) -> str:
    h = (lambda t: f"\n## {t}\n") if md else (lambda t: f"\n== {t} ==")
    L = [f"{'# ' if md else ''}Scope as of {rep['as_of']}: markets {', '.join(rep['markets'])}"
         + (f"; data {', '.join(rep['data'])}" if rep["data"] else "")]
    L += [h("Regimes in scope"), ", ".join(rep["regimes"]) or "none"]
    if rep["regimes_not_yet_in_force"]:
        L.append(f"Not yet in force (nothing folds from these until they commence; see Changes ahead): "
                 f"{', '.join(rep['regimes_not_yet_in_force'])}")
    if rep["places"]:
        L.append(f"Sub-national places in scope: {', '.join(rep['places'])}")
    if rep["variants_not_selected"]:
        L.append(f"Not selected (add the code after the slash to include): {', '.join(rep['variants_not_selected'])}")
    L.append(h("Sectoral overlays"))
    for o in rep["overlays_fired"]:
        L.append(f"- FIRED {o['id']} ({o['why']}). Confirm: {o['confirm'].splitlines()[0][:220]}")
    for o in rep["overlays_dormant"]:
        need = ([f"--data {'|'.join(o['data'])}"] if o["data"] else []) + (
            [f"market {'|'.join(o['needs_place'])}"] if o["needs_place"] else [])
        L.append(f"- dormant {o['id']} - fires with {' and '.join(need)}")
    if not rep["overlays_fired"] and not rep["overlays_dormant"]:
        L.append("none for these markets")
    L.append(h("Design floor"))
    if md:
        L += ["| Field | Build to | Set by | Evidence | Anchor |", "|---|---|---|---|---|"]
    for key, f in rep["floor"].items():
        p = rep["provenance"][key]
        top = p["setters"][0]
        who = ", ".join(f["set_by"][:4]) + (f" +{len(f['set_by']) - 4}" if len(f["set_by"]) > 4 else "")
        ev = p["best"] + (f" (weakest: {p['weakest_element']})" if "weakest_element" in p else "")
        anchor = f"{top['regime']} {top['cite']}".strip()
        val = _fmt_value(f["floor"]) + _tier_note(f)
        L.append(f"| {key} | {val} | {who} | {ev} | {anchor} |" if md
                 else f"  {key:<28} {val}\n      set by {who}; evidence {ev}; anchor {anchor}")
    if rep["unanswered"]:
        L += [h("No answer in any selected regime"), ", ".join(rep["unanswered"])]
    if rep["conflicts"]:
        L.append(h("Conflicts to design around"))
        for c in rep["conflicts"]:
            who = f"; your parties: {', '.join(c['your_parties'][:5])}" if c["your_parties"] else ""
            code = f"; reference code: {', '.join(c['crates'])}" if c["crates"] else ""
            L.append(f"- {c['id']} {c['title']} [{c['kind']}; {', '.join(c['modes']) or 'no single mode - see the entry'}]{who}{code}")
    if rep["code"]:
        L.append(h("Reference code (primitives, not discharges)"))
        L += [f"- {x['crate']} serves {x['axis']}: {x['claim']} The system must still: {x['system_must']}" for x in rep["code"]]
    if rep["horizon"]:
        L.append(h("Changes ahead"))
        for x in rep["horizon"]:
            val = _fmt_value(x["value"]) if x["value"] is not None else x["text"][:90]
            L.append(f"- {x['regime']} {x['cell']}: {val} [{x['state']}; {x['when']}]")
    L += ["", rep["disclaimer"]]
    return "\n".join(L) + "\n"


EXPORT_FORMAT = "1.3"  # 1.1 adds `conflicts`, `code` and `places`; 1.2 adds the floor's `conditional` tier;
                       # 1.3 adds `stage`, `audience`, `after` and `entity` to stage cells


# ---------- breach clock (ADR-0012) ----------

CLOCK_START_NOTE = {
    "constructive-discovery": "this clock may have started BEFORE the time you gave: it runs from when the breach "
                              "would have been known with reasonable diligence",
    "classification": "this clock runs from classifying the incident (a later start, so the date shown is early)",
    "determination": "this clock runs from determining that a breach occurred (a later start, so the date shown is early)",
    "occurrence": "this clock may have started BEFORE the time you gave: the law can count it from when the breach "
                  "happened, not from when anyone noticed",
    None: "the record does not say what starts this clock, so it may have started BEFORE the time you gave: read the text",
}


def clock_starts(rec: dict, scope: str, today: dt.date) -> dict:
    """audience (None: every audience) -> what starts its clock, base overlaid by `scope`."""
    insts = {i["id"]: i for i in rec.get("instrument", [])}
    out = {}
    for layer in ([""] if not scope else ["", scope]):
        for c in rec.get("cell", []):
            if c["field"] == "clock_start" and c.get("scope", "") == layer and "value" in c \
                    and cell_state(c, insts, today) == "in-force":
                out[c.get("audience")] = c["value"]
    return out


def stage_view(rec: dict, scope: str, today: dt.date) -> dict:
    """audience:stage -> in-force stage cell, base overlaid by `scope`."""
    insts = {i["id"]: i for i in rec.get("instrument", [])}
    out = {}
    for layer in ([""] if not scope else ["", scope]):
        for c in rec.get("cell", []):
            if c.get("field") == "stage" and c.get("scope", "") == layer and cell_state(c, insts, today) == "in-force":
                out[stage_key(c)] = c
    return out

BREACH_ORDER = {"fixed": 0, "conditional": 0, "promptness": 2, "none": 3, "not-recorded": 4, "not-in-force": 5}


# Zones whose clocks a regulator may count calendar days on, by record prefix: one per rule for
# changing the clocks. The EU changes everywhere at the same instant, so Brussels stands for it.
LAW_ZONES = {
    "ae": ["Asia/Dubai"], "au": ["Australia/Sydney", "Australia/Adelaide", "Australia/Lord_Howe"], "br": ["America/Sao_Paulo"],
    "ca": ["America/St_Johns", "America/Halifax", "America/Toronto", "America/Winnipeg", "America/Edmonton",
           "America/Vancouver", "America/Resolute", "America/Cambridge_Bay"],
    "ch": ["Europe/Zurich"], "cl": ["America/Santiago", "America/Punta_Arenas"], "cn": ["Asia/Shanghai"],
    "eu": ["Europe/Brussels"], "in": ["Asia/Kolkata"], "jp": ["Asia/Tokyo"], "kr": ["Asia/Seoul"],
    "my": ["Asia/Kuala_Lumpur"], "ng": ["Africa/Lagos"], "sg": ["Asia/Singapore"], "th": ["Asia/Bangkok"],
    "uk": ["Europe/London"],
    "us": ["America/New_York", "America/Chicago", "America/Denver", "America/Los_Angeles", "America/Anchorage",
           "America/Adak"],
    "vn": ["Asia/Ho_Chi_Minh"], "za": ["Africa/Johannesburg"],
}


def law_zones(record_id: str) -> list[dt.tzinfo]:
    """The regulator's zones; every listed zone for a country not in the table, which only makes dates earlier."""
    from zoneinfo import ZoneInfo
    every = [z for zones in LAW_ZONES.values() for z in zones]
    return [ZoneInfo(z) for z in LAW_ZONES.get(record_id.split("-")[0], every)]


def at_place(naive: dt.datetime, zone: dt.tzinfo) -> dt.datetime:
    """A local time in `zone`. An hour that happened twice means the first; one the clocks skipped is refused."""
    when = naive.replace(tzinfo=zone)
    if when.astimezone(dt.timezone.utc).astimezone(zone).replace(tzinfo=None) != naive:
        raise ValueError(f"{naive.isoformat()} did not happen in {zone}: the clocks skipped that hour. "
                         "Check the time, or give it with its UTC offset")
    return when


def observes_local_time(tz: dt.tzinfo | None) -> bool:
    """Whether `tz` is a place's zone, which knows its daylight-saving changes. An offset or UTC does not."""
    key = getattr(tz, "key", None) or ""
    return "/" in key and not key.startswith("Etc/")


def due_at(start: dt.datetime, hours: int, zones: list[dt.tzinfo] = ()) -> dt.datetime:
    """The deadline `hours` after `start`, in UTC, on the reading that is never later than the law's.

    A cell records a clock in hours (A8.authority_deadline_hours) but not the unit the law uses:
    HIPAA's 60 calendar days is stored as 1,440 hours. Across a daylight-saving change, elapsed
    hours and calendar days on a local clock differ by an hour. Where `hours` is a whole number
    of days, the earliest is returned of the elapsed hours and the calendar days on the clocks of
    `start` and of `zones`, the regulator's (ADR-0012 F1). A start given as an offset or UTC hides
    the reader's daylight-saving changes, so an hour is taken off for them."""
    utc = dt.timezone.utc
    elapsed = start.astimezone(utc) + dt.timedelta(hours=hours)
    if hours % 24 or not hours:
        return elapsed
    known = observes_local_time(start.tzinfo)
    readings = [elapsed if known else elapsed - dt.timedelta(hours=1)]
    for zone in ([start.tzinfo] if known else []) + list(zones):
        there = start.astimezone(zone) + dt.timedelta(days=hours // 24)
        # Two folds: a deadline inside an hour the clocks skip or repeat has two readings.
        readings += [there.replace(fold=fold).astimezone(utc) for fold in (0, 1)]
    return min(readings)


def evidence(c: dict) -> dict:
    return {"grade": verification(c), "flagged": is_flagged(c), "cite": c.get("cite", ""),
            "source": c.get("source", ""), "checked": str(c.get("checked", "")), "text": c.get("text", ""),
            "doubt": c.get("doubt", "")}


def is_stale(rec: dict, schema: dict, today: dt.date) -> bool:
    cur = currency(rec, today)
    return cur is None or (today - cur).days > schema["stale_days"]


def breach_rows(rec: dict, s: str, law: dt.date, schema: dict, discovered: dt.datetime, overlay: bool) -> list[dict]:
    """One regime's rows under the law of one date: its dated reports, or why there is no date, and its rule."""
    rg, rows, zones = regime_id(rec, s), [], law_zones(rec["id"])
    insts = {i["id"]: i for i in rec.get("instrument", [])}
    a8 = [c for c in rec.get("cell", []) if c["axis"] == "A8" and c.get("scope", "") in ("", s)]
    if not variant_live(rec, s, law):
        return [{"regime": rg, "kind": "not-in-force", "law_on": None}]
    v, cv = view(rec, s, law), view(rec, s, law, conditional=True)
    model = v.get("A8.clock_model")
    base = {"regime": rg, "law_on": None, "overlay": overlay,
            "clock_model": model["value"] if model else None,
            "threshold": (v.get("A8.threshold") or {}).get("value"),
            "threshold_kind": (v.get("A8.threshold_kind") or {}).get("value")}

    starts = clock_starts(rec, s, law)

    def started(audience):
        start = starts.get(audience, starts.get(None))
        return {"clock_start": start, **({"start_note": CLOCK_START_NOTE[start]} if start in CLOCK_START_NOTE else {})}

    base.update(started("authority"), entity=None)
    stages = stage_view(rec, s, law)
    due = {}

    def resolve(k):
        if k not in due:
            c = stages[k]
            ref = after_key(c)
            if ref is None:
                due[k] = due_at(discovered, int(c["value"]), zones), c["audience"]
            else:
                earlier, first = resolve(ref)
                due[k] = due_at(earlier.astimezone(discovered.tzinfo), int(c["value"]), zones), first
        return due[k]

    # An authority date for any kind of organisation; one that also holds whatever the size of the breach.
    made = always = False
    shown = set()  # hours from the trigger already dated for everyone
    for k, c in stages.items():
        d, first = resolve(k)
        row = dict({k: x for k, x in base.items() if k != "start_note"}, **started(first))
        if c.get("condition"):
            row["only_if"] = _threshold_text(rec, s, c, schema)
        if c.get("entity"):
            row.update(entity=c["entity"], entity_label=schema["entities"][c["entity"]])
        rows.append(dict(row, kind="conditional" if c.get("condition") else "fixed", stage=c["stage"], audience=c["audience"],
                         after=c.get("after", "trigger"), chained=c.get("after", "trigger") != "trigger",
                         hours=int(c["value"]), due_utc=d.isoformat(),
                         due_local=d.astimezone(discovered.tzinfo).isoformat(), **evidence(c)))
        if c["audience"] == "authority":
            made, always = made or not c.get("entity"), always or binds_everyone(c)
            if binds_everyone(c) and after_key(c) is None:
                shown.add(c["value"])
    for key_view, conditional in ((v, False), (cv, True)):
        c = key_view.get("A8.authority_deadline_hours")
        if not c or (c["value"] in shown and not conditional):
            continue
        due = due_at(discovered, int(c["value"]), zones)
        row = dict(base, kind="conditional" if conditional else "fixed", hours=int(c["value"]),
                   audience="authority", stage=None, chained=False,
                   due_utc=due.isoformat(), due_local=due.astimezone(discovered.tzinfo).isoformat(),
                   **evidence(c))
        if conditional:
            row["only_if"] = _threshold_text(rec, s, c, schema)
        rows.append(row)
        made, always = True, always or not conditional
    if always or (made and base["clock_model"] != "promptness-standard"):
        if model:
            rows.append({"regime": rg, "kind": "rule", "law_on": None, "clock_model": model["value"], **evidence(model)})
        return rows
    if model is None:
        split = sorted(x["id"] for x in rec.get("variant", []) if not s and any(
            c["axis"] == "A8" and c.get("scope") == x["id"] for c in rec.get("cell", [])))
        rows.append(dict(base, kind="not-recorded", per_variant=split,
                         ahead=any(cell_state(c, insts, law) in ("pending", "proposed") for c in a8),
                         notes=[evidence(c) for c in a8 if c["field"] == NOTE and cell_state(c, insts, law) == "in-force"]))
    elif model["value"] == "none":
        rows.append(dict(base, kind="none", **evidence(model)))
    else:
        # promptness-standard, or a fixed-clock regime whose hours are not recorded: no number, no date.
        rows.append(dict(base, kind="promptness", **evidence(model)))
    return rows


def breach_report(recs: list[dict], schema: dict, today: dt.date, markets: set[str], data: set[str],
                  overlays: set[str], discovered: dt.datetime) -> dict:
    """Every clock for one incident, soonest first. Law is read as of the discovery date. At any moment the date
    differs around the world, so a rule that changes on one of those dates is shown in both versions. `today` is
    used only for currency. Nothing is computed from a regime with no fixed number."""
    if discovered.tzinfo is None:
        raise ValueError("--discovered needs a UTC offset or --tz; a deadline cannot be computed from a time "
                         "with no zone")
    regimes, unknown, left, places = resolve_markets(recs, markets, schema)
    if unknown:
        raise ValueError(f"unknown market code(s) {', '.join(unknown)}; known: {', '.join(market_codes(recs, schema))}")
    bad = sorted(data - set(schema["trigger_data"]))
    if bad:
        raise ValueError(f"unknown data class(es) {', '.join(bad)}; known: {', '.join(schema['trigger_data'])}")
    law = discovered.date()
    # Clocks run from UTC-12 to UTC+14, so these are all the dates it can be anywhere.
    days = sorted({(discovered.astimezone(dt.timezone.utc) + dt.timedelta(hours=h)).date() for h in (-12, 0, 14)})
    fired = floor(recs, schema, law, regimes, data, overlays, places)["overlays"]
    every = floor(recs, schema, law, regimes, set(schema["trigger_data"]), overlays, places)["overlays"]
    by_id = {r["id"]: r for r in recs}
    left_out = [{"id": o["id"], "data": by_id[o["id"]]["trigger"]["data"]}
                for o in every if o["id"] not in {x["id"] for x in fired}]
    rows, ahead, stale, changing = [], [], [], []
    for rg in sorted(regimes | {o["id"] for o in fired}):
        rid, _, s = rg.partition("/")
        rec = by_id[rid]
        if is_stale(rec, schema, today):
            stale.append({"regime": rg, "current_as_of": str(currency(rec, today))})
        insts = {i["id"]: i for i in rec.get("instrument", [])}
        a8 = [c for c in rec.get("cell", []) if c["axis"] == "A8" and c.get("scope", "") in ("", s)]
        for c in a8:
            if cell_state(c, insts, days[-1]) in ("pending", "proposed"):
                ahead.append({"regime": rg, "state": cell_state(c, insts, days[-1]), "field": c["field"],
                              "value": c.get("value"), "when": _when(c, insts).replace("**", ""),
                              "text": c.get("text", "")})
        versions = {day: breach_rows(rec, s, day, schema, discovered, rid in {o["id"] for o in fired}) for day in days}
        if all(v == versions[days[0]] for v in versions.values()):
            rows += versions[days[0]]
        else:
            changing.append(rg)
            merged = []
            for day in days:
                merged += [r for r in versions[day] if r not in merged]
            for r in merged:
                on = [day.isoformat() for day in days if r in versions[day]]
                rows.append(dict(r, law_on=None if len(on) == len(days) else on))
    rules = [r for r in rows if r["kind"] == "rule"]
    rows = [r for r in rows if r["kind"] != "rule"]
    rows.sort(key=lambda r: (BREACH_ORDER[r["kind"]], r.get("due_utc", ""), r["regime"]))
    return {"discovered": discovered.isoformat(), "law_as_of": law.isoformat(), "law_changes": changing,
            "as_of": today.isoformat(), "markets": sorted(markets), "data": sorted(data), "overlays_fired": fired,
            "overlays_not_included": left_out, "rows": rows, "rules": rules,
            "zone_note": None if observes_local_time(discovered.tzinfo) else (
                "deadlines of whole days are shown an hour or more early, because the time zone given does not show "
                "your daylight-saving changes; give your place with --tz (e.g. America/Toronto) for the exact time"),
            "variants_not_selected": left,
            "changes_ahead": sorted(ahead, key=lambda x: (x["regime"], x["field"])), "stale": stale,
            "disclaimer": "Not legal advice. Each clock runs from its own trigger (awareness, discovery, "
                          "classification, determination): read its text. A date is the earliest reading of "
                          "the recorded hours from the time you gave. A date is given only where the record holds a "
                          "number for that report; the other duties are in the rule's own text. Overlays fire on data class and place only - "
                          "confirm the entity test yourself."}


def breach_text(rep: dict, md: bool = False) -> str:
    h = (lambda t: f"\n## {t}\n") if md else (lambda t: f"\n== {t} ==")
    fmt = lambda iso: dt.datetime.fromisoformat(iso).strftime("%Y-%m-%d %H:%M %Z").strip()
    out = [("# " if md else "") + f"Breach clock: discovered {rep['discovered']} (law as of {rep['law_as_of']})",
           rep["disclaimer"]]
    if rep["law_changes"]:
        out.append(f"THE LAW CHANGES within a day of the time you gave: {', '.join(rep['law_changes'])}. The date differs "
                   "around the world at that moment, so the rules before and after are both shown. Lines marked 'only under the "
                   "law of' a date belong to one of them. Unless you know which date applied, keep the earliest deadline")
    only_under = lambda r: f"    only under the law of {' and '.join(r['law_on'])}" if r["law_on"] else None
    own_words = lambda r: "    " + r["text"] + (f" [VERIFY - {r['doubt']}]" if r["doubt"] else "")
    def counted_from(r):
        audience, _, stage = r["after"].rpartition(":")
        audience = audience or r["audience"]
        return f"the {stage} to the {audience}"
    for s in rep["stale"]:
        out.append(f"STALE: {s['regime']} last checked {s['current_as_of']} - re-check before relying on it")
    for o in rep["overlays_fired"]:
        out.append(f"OVERLAY {o['id']} fired ({o['why']}). Confirm the entity class first.")
    if rep["overlays_not_included"]:
        out.append("NOT INCLUDED: " + ", ".join(f"{o['id']} ({', '.join(o['data'])})" for o in rep["overlays_not_included"])
                   + " - laws for these kinds of data in the places you gave. If the breach involved any, "
                     "add the kind with --data")
    if rep["zone_note"]:
        out.append(f"NOTE: {rep['zone_note']}")
    if rep["variants_not_selected"]:
        hint = (" (a state whose code is also a country, like ca or in, is us-ca, us-in)"
                if any(v.startswith("us-") for v in rep["variants_not_selected"]) else "")
        out.append(f"NOT SELECTED: {', '.join(rep['variants_not_selected'])} - add the codes where affected people live{hint}")
    groups = [("Regulator deadlines, soonest first", ("fixed", "conditional"), True),
              ("Individuals, media and others, soonest first", ("fixed",), False),
              ("No fixed number of hours (regulator)", ("promptness",), None),
              ("No breach clock recorded", ("none", "not-recorded", "not-in-force"), None)]
    for title, kinds, to_authority in groups:
        sel = [r for r in rep["rows"] if r["kind"] in kinds
               and (to_authority is None or (r.get("audience") == "authority") == to_authority)]
        if not sel:
            continue
        out.append(h(title))
        for r in sel:
            flag = f" [{r['grade']}]" if r.get("grade") else ""
            at = len(out) + 1
            if r["kind"] in ("fixed", "conditional"):
                what = f"{r['stage']} -> {r['audience']}" if r.get("stage") else "report"
                after = (f"{r['hours']} h after {counted_from(r)}, at the latest" if r.get("chained")
                         else f"{r['hours']} h from {r.get('clock_start') or 'the trigger'}")
                out.append(f"- {fmt(r['due_local'])} ({fmt(r['due_utc'])})  {r['regime']}  {what}, {after}{flag}  "
                           f"{r['cite']}, checked {r['checked']}")
                if r.get("start_note"):
                    out.append(f"    NOTE: {r['start_note']}")
                if r.get("chained"):
                    out.append(f"    counted from the date shown for {counted_from(r)}; sooner if you send that sooner")
                if r["entity"]:
                    out.append(f"    only for: {r['entity_label']}")
                if r["kind"] == "conditional":
                    out.append(f"    only if: {r['only_if']}")
                out.append(own_words(r))
            elif r["kind"] == "promptness":
                label = r["clock_model"] if r["clock_model"] != "fixed-clock" else "no regulator clock (other clocks fixed)"
                out.append(f"- {r['regime']}  {label}{flag}  {r['cite']}, checked {r['checked']}")
                out.append(own_words(r))
            elif r["kind"] == "none":
                out.append(f"- {r['regime']}: none in this record{flag} ({r['cite']}). Another law may still apply.")
                out.append(own_words(r))
            elif r["kind"] == "not-recorded" and r.get("per_variant"):
                out.append(f"- {r['regime']}: set per variant ({', '.join(r['per_variant'])}) - select them by code")
            elif r["kind"] == "not-recorded":
                if r["ahead"]:
                    out.append(f"- {r['regime']}: no breach clock recorded in force; one is pending or proposed. Not 'no duty': "
                               "another law may still apply")
                elif r["notes"]:
                    out.append(f"- {r['regime']}: no clock recorded, but the record says:")
                else:
                    out.append(f"- {r['regime']}: no A8 cell yet - not located, not 'no duty'")
                for n in r["notes"]:
                    out.append(f"    [{n['grade']}] {n['text']}")
            else:
                out.append(f"- {r['regime']}: not in force")
            if only_under(r):
                out.insert(at, only_under(r))
    if rep["rules"]:
        out.append(h("Each rule in its record's words (a duty with no date above may be only here)"))
        for r in rep["rules"]:
            out.append(f"- {r['regime']} [{r['grade']}]  {r['cite']}, checked {r['checked']}")
            out += [only_under(r)] * bool(r["law_on"]) + [own_words(r)]
    if rep["changes_ahead"]:
        out.append(h("Changes ahead (not in force yet)"))
        for a in rep["changes_ahead"]:
            what = _fmt_value(a["value"]) if a["value"] is not None else a["text"]
            out.append(f"- {a['regime']} A8.{a['field']}: {what} ({a['state']}; {a['when']})")
    return "\n".join(out) + "\n"


# ---------- leverage view (ADR-0011) ----------

LETTER_PATH = ROOT / "taxonomy" / "letters" / "request.toml"
LETTER_CUT = "-------- the letter starts below this line --------\n"
LEVERAGE_NOTES = [
    "Not legal advice. Confirm for yourself that each law covers you (where you live or are) and covers the "
    "organisation (its size, its kind, where it operates, and whether it decides how your data is used).",
    "The organisation may have grounds to refuse, to charge a fee or to ask who you are. The records do not hold "
    "those grounds as data.",
    "No date is worked out here. The periods are the records' own words; read who and what each one covers.",
    "Some laws want another step before you complain to a regulator: an appeal inside the organisation, its "
    "grievance process, or a complaint to it. The records do not hold these steps as data, so look for them in "
    "each record's text and in the law.",
]


def load_letter(path: Path = LETTER_PATH) -> dict:
    return tomllib.loads(path.read_text())


def rights_cells(rec: dict, scope: str, today: dt.date) -> tuple[dict, list[dict]]:
    """In-force A6 cells and the authority, base overlaid by `scope`: (field -> cell, notes).
    Unlike `view`, it keeps cells with no value: the text of an absent period is the answer here."""
    insts = {i["id"]: i for i in rec.get("instrument", [])}
    fields, notes = {}, []
    for layer in ([""] if not scope else ["", scope]):
        for c in rec.get("cell", []):
            if c.get("scope", "") != layer or cell_state(c, insts, today) != "in-force":
                continue
            if c["axis"] != "A6" and (c["axis"], c["field"]) != ("A1", "authority"):
                continue
            if c["field"] == NOTE or c.get("condition"):
                notes.append(c)
            else:
                fields[c["field"]] = c
    return fields, notes


def leverage_report(recs: list[dict], schema: dict, today: dt.date, markets: set[str], data: set[str],
                    rights: set[str]) -> dict:
    """What a person can ask for in each regime, in the records' own words. The stored number of
    days is left out on purpose: it has lost the unit, the right and the organisation it binds."""
    regimes, unknown, left, places = resolve_markets(recs, markets, schema)
    if unknown:
        raise ValueError(f"unknown market code(s) {', '.join(unknown)}; known: {', '.join(market_codes(recs, schema))}")
    for given, known, what in ((data, schema["trigger_data"], "data class(es)"),
                               (rights, schema["fields"]["A6.rights"]["values"], "right(s)")):
        if bad := sorted(given - set(known)):
            raise ValueError(f"unknown {what} {', '.join(bad)}; known: {', '.join(known)}")
    by_id = {r["id"]: r for r in recs}
    fired = floor(recs, schema, today, regimes, data, places=places)["overlays"]
    every = floor(recs, schema, today, regimes, set(schema["trigger_data"]), places=places)["overlays"]
    selected = {o["id"] for o in fired}
    left_out = [{"id": o["id"], "data": by_id[o["id"]]["trigger"]["data"]} for o in every
                if o["id"] not in selected and any(c["axis"] == "A6" for c in by_id[o["id"]].get("cell", []))]
    rows, ahead, stale = [], [], []
    for rg in sorted(regimes | selected):
        rid, _, s = rg.partition("/")
        rec = by_id[rid]
        insts = {i["id"]: i for i in rec.get("instrument", [])}
        old = is_stale(rec, schema, today)
        if old:
            stale.append({"regime": rg, "current_as_of": str(currency(rec, today))})
        for c in rec.get("cell", []):
            key, state = f'{c["axis"]}.{c["field"]}', cell_state(c, insts, today)
            if (c["axis"] == "A6" or key == "A1.authority") and c.get("scope", "") in ("", s) \
                    and state in ("pending", "proposed"):
                ahead.append({"regime": rg, "field": key, "state": state, "value": None if key == "A6.response_days"
                              else c.get("value"), "when": _when(c, insts).replace("**", ""), "text": c.get("text", ""),
                              "inherited_from": rid if s and not c.get("scope") else None})
        live = variant_live(rec, s, today)
        fields, notes = rights_cells(rec, s, today) if live else ({}, [])

        def shown(c, value=False):
            if c is None:
                return None
            return {**evidence(c), "inherited_from": rid if s and not c.get("scope") else None,
                    **({"value": c.get("value")} if value else {}),
                    **({"only_above_threshold": c["condition"]} if c.get("condition") else {})}

        have = fields.get("rights")
        variant = next((v for v in rec.get("variant", []) if v["id"] == s), None)
        authority = fields.get("authority")
        per_variant = sorted({c["scope"] for c in rec.get("cell", []) if c.get("scope") and
                              (c["axis"], c["field"]) == ("A1", "authority")}) if live and not s and not authority else []
        # A variant's own cell can sit under the base record's instrument, so only its own name is safe.
        law = re.sub(r" \(\d{4}-[^)]*\)$", "", variant["name"].partition(" - ")[0]) if variant else \
            re.split(r"\s*;|\s*\((?=[^)]*;)", insts[have["instrument"]]["name"])[0] if have and not per_variant else rec["title"]
        rows.append({
            "regime": rg, "law": law, "stale": old,
            "kind": "not-in-force" if not live else "rights" if notes or fields.keys() - {"authority"}
                    else "not-yet" if any((a["regime"], a["field"], a["state"]) == (rg, "A6.rights", "pending") for a in ahead)
                    else "not-recorded",
            "starts": None if live else _when({"instrument": variant["instrument"]}, insts).replace("**", ""),
            "rights": shown(have, value=True),
            "not_recorded": sorted(rights - set(have["value"])) if have and "value" in have else [],
            "response": shown(fields.get("response_days")), "notes": [shown(c) for c in notes],
            "complain": shown(authority, value=True),
            "per_variant": per_variant})
    return {"as_of": today.isoformat(), "markets": sorted(markets), "data": sorted(data), "asked": sorted(rights),
            "regimes": rows, "overlays_fired": fired, "overlays_not_included": left_out, "variants_not_selected": left,
            "changes_ahead": sorted(ahead, key=lambda x: (x["regime"], x["field"])), "stale": stale,
            "notes": LEVERAGE_NOTES}


def _leverage_top(rep: dict) -> list[str]:
    out = [f"STALE: {s['regime']} last checked {s['current_as_of']} - re-check before relying on it" for s in rep["stale"]]
    out += [f"SECTOR LAW {o['id']} added ({o['why']}). Confirm that the organisation is the kind it covers. "
            "It may apply instead of the general law or together with it; the records do not settle which."
            for o in rep["overlays_fired"]]
    if rep["overlays_not_included"]:
        out.append("NOT INCLUDED: " + ", ".join(f"{o['id']} ({', '.join(o['data'])})" for o in rep["overlays_not_included"])
                   + " - laws that also say something about your rights over these kinds of data. Add the kind with --data")
    if rep["variants_not_selected"]:
        out.append(f"NOT SELECTED: {', '.join(rep['variants_not_selected'])} - add the code for where you live "
                   "(a US state whose code is also a country, like ca or in, is us-ca, us-in)")
    return out


def leverage_text(rep: dict, md: bool = False) -> str:
    h = (lambda t: f"\n## {t}\n") if md else (lambda t: f"\n== {t} ==")

    def lines(label, e, regime, value=""):
        doubt = f" [VERIFY - {e['doubt']}]" if e["doubt"] else ""
        meta = ", ".join(x for x in (e["cite"], f"checked {e['checked']}" if e["checked"] else "", e["source"]) if x)
        grade = e["grade"] + (f", for {e['inherited_from']}" if e["inherited_from"] else "")
        out = [f"- {label}: {value}".rstrip().rstrip(":") + f" [{grade}]" + (f"  ({meta})" if meta else "")]
        if e.get("only_above_threshold"):
            out.append(f"    only above a {e['only_above_threshold']} threshold")
        if e["inherited_from"]:
            out.append(f"    read for {e['inherited_from']}, not for {regime}: check this law's own text")
        if e["text"] or doubt:
            out.append(f"    {e['text'].strip()}{doubt}")
        return out

    out = [("# " if md else "") + f"Your rights, as of {rep['as_of']}: {', '.join(rep['markets'])}"]
    out += [f"- {n}" for n in rep["notes"]] + _leverage_top(rep)
    for r in rep["regimes"]:
        if r["kind"] == "not-recorded":
            continue
        out.append(h(f"{r['regime']}: {r['law']}") if r["law"] else h(r["regime"]))
        if r["stale"]:
            out.append("STALE: this record is overdue for a check")
        if r["kind"] == "not-in-force":
            out.append(f"- Not in force on {rep['as_of']} ({r['starts']})")
            continue
        if r["kind"] == "not-yet":
            out.append(f"- No right is in force on {rep['as_of']}: see the changes ahead")
        elif r["rights"]:
            out += lines("You can ask for", r["rights"], r["regime"], _fmt_value(r["rights"]["value"] or []))
        else:
            out.append("- Rights: not recorded as a list; read the notes")
        if r["not_recorded"]:
            out.append(f"- Not recorded here: {', '.join(r['not_recorded'])}")
        if r["response"]:
            out += lines("Time to answer", r["response"], r["regime"])
        elif r["kind"] == "rights":
            out.append("- Time to answer: not recorded on its own; read the notes")
        for n in r["notes"]:
            out += lines("Note", n, r["regime"])
        if r["complain"]:
            out += lines("Where to complain", r["complain"], r["regime"], _fmt_value(r["complain"]["value"]))
        elif r["per_variant"]:
            out.append(f"- Where to complain: set per place ({', '.join(r['per_variant'])}) - select yours by code")
        else:
            out.append("- Where to complain: not recorded")
    none = [r["regime"] for r in rep["regimes"] if r["kind"] == "not-recorded"]
    if none or not rep["regimes"]:
        out += [h("No rights recorded"), f"- {', '.join(none) or 'no law in the records covers these places'}: "
                                         "not located, not 'no rights'"]
    if rep["changes_ahead"]:
        out.append(h("Changes ahead (not in force yet)"))
        for a in rep["changes_ahead"]:
            value = f"{_fmt_value(a['value'])}. " if a["value"] is not None else ""
            base = f" [read for {a['inherited_from']}: check whether it changes {a['regime']}]" if a["inherited_from"] else ""
            out.append(f"- {a['regime']} {a['field']}{base}: {value}{a['text']} ({a['state']}; {a['when']})")
    return "\n".join(out) + "\n"


def _place_check(regime: str, rep: dict) -> list[str]:
    """A bare country code reaches laws of single places in it; say so for each one the letter names."""
    country, _, rest = regime.partition("-")
    if country not in rep["markets"] or "/" in regime:
        return []
    left = [rg.partition("/") for rg in rep["variants_not_selected"]]
    if own := [f"{country}-{v}" for base, _, v in left if base == regime]:
        return [f"{regime}: if you live in one of these places, use its code instead, or the letter names the wrong law: "
                + ", ".join(own)]
    place = rest.partition("-")[0]
    if any(base.split("-")[0] == country and v == place for base, _, v in left):
        return [f"{regime}: this is the law of one place ({country}-{place}); take it out if you do not live there"]
    return []


def letter_view(rep: dict, tpl: dict) -> dict:
    """The letter, and what was left out of it. A law is cited only where its record lists a right
    asked for; an inherited cell's article numbers belong to another law, so they are not printed."""
    if not rep["asked"]:
        raise ValueError("--letter needs --rights, e.g. --rights access,erasure")
    laws, authorities, checks, asked = [], [], [], set()
    for r in rep["regimes"]:
        have = r["rights"]
        hit = set(have["value"] or []) & set(rep["asked"]) if have else set()
        if r["per_variant"]:
            checks.append(f"{r['regime']}: left out; choose your place by code ({', '.join(r['per_variant'])})")
            continue
        if not hit:
            checks.append(f"{r['regime']}: left out; " + ("its rights are not in force" if r["kind"] in ("not-in-force", "not-yet") else
                          "its record does not list the rights you asked for" if have else "its record has no list of rights"))
            continue
        asked |= hit
        cite = f" ({have['cite']})" if have["cite"] and not have["inherited_from"] else ""
        laws.append(f"- {r['law']}{cite}")
        checks += _place_check(r["regime"], rep)
        if have["inherited_from"]:
            checks.append(f"{r['regime']}: named without article numbers, because the rights were read for "
                          f"{have['inherited_from']}; check that this law gives them")
        if have["flagged"]:
            checks.append(f"{r['regime']}: its rights are marked {have['grade']}"
                          + (f" - {have['doubt']}" if have["doubt"] else ""))
        if r["not_recorded"]:
            checks.append(f"{r['regime']}: its record does not list {', '.join(r['not_recorded'])}")
        if to := r["complain"]:
            authorities.append(f"- {to['value']}")
            if to["inherited_from"]:
                checks.append(f"{r['regime']}: where to complain was read for {to['inherited_from']}; check who enforces this law")
            if to["flagged"]:
                checks.append(f"{r['regime']}: where to complain is marked {to['grade']}" + (f" - {to['doubt']}" if to["doubt"] else ""))
    if not asked:
        raise ValueError(f"no record in scope lists {', '.join(rep['asked'])}, so there is no law for the letter to name")
    asks = [text for right, text in tpl["ask"].items() if right in asked]
    if "erasure" in asked and asked & {"access", "portability"}:
        asks.append(tpl["copy_first"])
    letter = tpl["body"]
    for blank, rows in (("$laws", laws), ("$asks", [f"{n}. {a}" for n, a in enumerate(asks, 1)]),
                        ("$authorities", list(dict.fromkeys(authorities)))):
        letter = letter.replace(blank, "\n".join(rows))
    return {"letter": letter, "letter_checks": checks}


def letter_text(rep: dict) -> str:
    out = [f"Request letter, laws read as of {rep['as_of']}"] + [f"- {n}" for n in rep["notes"]] + _leverage_top(rep)
    out += [f"CHECK {x}" for x in rep["letter_checks"]]
    out.append("Fill in the [blanks] in your own editor, and keep a copy with the day you sent it.")
    return "\n".join(out) + "\n\n" + LETTER_CUT + "\n" + rep["letter"]


def _plain(v):
    if isinstance(v, (dt.date, dt.datetime)):
        return v.isoformat()
    if isinstance(v, dict):
        return {k: _plain(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, set)):
        return [_plain(x) for x in (sorted(v) if isinstance(v, set) else v)]
    return v


def export_doc(recs: list[dict], schema: dict, today: dt.date) -> dict:
    """The whole taxonomy with every derived value resolved, as one JSON-ready document.
    A pure function of the data files and `today`. Shape: taxonomy/export.schema.json."""
    records = []
    for rec in recs:
        insts = {i["id"]: i for i in rec.get("instrument", [])}
        label, got, need = depth(rec, schema, today)
        cells = []
        for c in rec.get("cell", []):
            row = {"regime": regime_id(rec, c.get("scope", "")), "axis": c["axis"], "field": c["field"],
                   "state": cell_state(c, insts, today), "verification": verification(c),
                   "instrument": c["instrument"]}
            for k in ("value", "absent", "text", "cite", "evidence", "source", "checked", "doubt",
                      "tags", "p", "from", "from_by", "until", "condition", "native", "stage", "audience", "after", "entity"):
                if k in c:
                    row[k] = _plain(c[k])
            cells.append(row)
        r = {"id": rec["id"], "title": rec["title"], "kind": "sectoral" if is_sectoral(rec) else "omnibus",
             "depth": label, "required_answered": got, "required_total": need,
             "current_as_of": _plain(currency(rec, today)),
             "regimes": [regime_id(rec, s) for s in scopes(rec)],
             "live_regimes": [regime_id(rec, s) for s in scopes(rec) if variant_live(rec, s, today)],
             "instruments": [{**_plain(i), "state": instrument_state(i, today)} for i in rec.get("instrument", [])],
             "watches": _plain(rec.get("watch", [])), "cells": cells}
        if is_sectoral(rec):
            r["trigger"] = _plain(rec["trigger"])
            r["interactions"] = _plain(rec.get("interaction", []))
        records.append(r)
    base = floor(recs, schema, today)
    every = floor(recs, schema, today, overlays={r["id"] for r in recs if is_sectoral(r)})
    fields = {k: {x: _plain(sp[x]) for x in ("type", "join", "values", "required") if x in sp}
              for k, sp in schema["fields"].items()}
    return {"format": "subrosa-taxonomy", "format_version": EXPORT_FORMAT, "schema_version": schema["version"],
            "as_of": today.isoformat(), "notice": "Not legal advice. Check `verification` and `checked` on every cell you rely on.",
            "fields": fields, "records": records, "places": _plain(schema.get("place", {})),
            "conflicts": conflict_view(load_conflicts(), recs, schema, today),
            "code": [{"crate": n, **_plain(m)} for n, m in load_crates().items()],
            "floor": {"omnibus": _plain(base), "all_overlays": _plain(every),
                      "provenance": provenance(recs, schema, today, base)}}


def horizon_rows(recs: list[dict], today: dt.date) -> list[dict]:
    """Every pending or proposed cell: what changes ahead, and when."""
    rows = []
    for rec in recs:
        insts = {i["id"]: i for i in rec["instrument"]}
        for c in rec.get("cell", []):
            st = cell_state(c, insts, today)
            if st in ("pending", "proposed"):
                rows.append({"regime": regime_id(rec, c.get("scope", "")), "state": st,
                             "cell": f'{c["axis"]}.{c["field"]}', "value": _plain(c.get("value")),
                             "when": _when(c, insts).replace("**", ""), "text": c.get("text", "")})
    rows.sort(key=lambda x: (x["state"], x["regime"], x["cell"]))
    return rows


# ---------- change feed ----------

CHANGES_PATH = ROOT / "taxonomy" / "changes.toml"
FEED_HOME = "https://fevra-dev.github.io/Subrosa/"  # the published site (.github/workflows/pages.yml)
FEED_REPO = "https://github.com/fevra-dev/Subrosa"
CHANGE_KINDS = ("correction", "reading", "new-record", "takes-effect", "watch")
FEED_DAYS = 400


def load_changes(path: Path = CHANGES_PATH) -> dict:
    return tomllib.loads(path.read_text()) if path.exists() else {}


def validate_changes(doc: dict, recs: list[dict], today: dt.date) -> list[str]:
    """Hand-written change entries: a known regime, a kind, an evidence grade, a checked date
    no earlier than the change and an http(s) source. Entries dated after the as-of date are
    left out of the feed, not refused, so a build for an earlier date stays valid."""
    errs, ids = [], {r["id"] for r in recs}
    seen = set()
    for i, c in enumerate(doc.get("change", [])):
        at = f"changes.toml change {i + 1}"
        for k in ("id", "date", "regime", "kind", "title", "summary", "evidence", "checked", "source"):
            if k not in c:
                errs.append(f"{at}: missing {k}")
        if c.get("id") in seen:
            errs.append(f"{at}: duplicate id {c.get('id')}")
        seen.add(c.get("id"))
        if c.get("regime") not in ids:
            errs.append(f"{at}: unknown regime {c.get('regime')}")
        if c.get("kind") not in CHANGE_KINDS:
            errs.append(f"{at}: kind must be one of {', '.join(CHANGE_KINDS)}")
        if c.get("evidence") not in GRADE[:3]:
            errs.append(f"{at}: evidence must be primary, secondary or suite")
        for k in ("date", "checked"):
            if k in c and not isinstance(c[k], dt.date):
                errs.append(f"{at}: {k} must be a date")
        if isinstance(c.get("date"), dt.date) and isinstance(c.get("checked"), dt.date) and c["checked"] < c["date"]:
            errs.append(f"{at}: checked is before the change date")
        if not str(c.get("source", "")).startswith(("https://", "http://")):
            errs.append(f"{at}: source must be an http(s) URL")
    return errs


def feed_entries(recs: list[dict], changes: dict, today: dt.date) -> list[dict]:
    """What changed or is about to: the hand-written entries (corrections, readings, new
    records), plus entries derived from the data: instruments taking effect within FEED_DAYS
    either side of `today`, and open watch items. Each entry keeps its evidence grade and the
    date it was last checked, so a reader can see how far to trust it. Newest first."""
    out = []
    titles = {r["id"]: r.get("title", r["id"]) for r in recs}
    for c in changes.get("change", []):
        if c["date"] > today:
            continue
        out.append({"id": f"change/{c['id']}", "date": c["date"], "regime": c["regime"],
                    "place": titles[c["regime"]], "kind": c["kind"], "title": c["title"],
                    "summary": c["summary"], "evidence": c["evidence"], "checked": c["checked"],
                    "source": c["source"]})
    for r in recs:
        for i in r.get("instrument", []):
            d = i.get("in_force")
            if not isinstance(d, dt.date) or abs((d - today).days) > FEED_DAYS:
                continue
            ahead = d > today
            out.append({"id": f"in-force/{r['id']}/{i['id']}", "date": min(i.get("checked", today), today) if ahead else d,
                        "regime": r["id"], "place": titles[r["id"]], "kind": "takes-effect",
                        "title": f"{'Takes effect' if ahead else 'In force'} {d.isoformat()}: {i.get('name', i['id'])}",
                        "summary": (f"Scheduled to take effect on {d.isoformat()}." if ahead else f"In force since {d.isoformat()}.")
                                   + (f" {i['note']}" if i.get("note") else ""),
                        "evidence": "primary" if i.get("source") else "suite", "checked": i.get("checked", today),
                        "source": i.get("source", FEED_REPO), "effective": d})
        for w in r.get("watch", []):
            if not isinstance(w, dict) or "checked" not in w or w["checked"] > today:
                continue
            out.append({"id": f"watch/{r['id']}/{w.get('id', w.get('question', '')[:24])}", "date": w["checked"],
                        "regime": r["id"], "place": titles[r["id"]], "kind": "watch",
                        "title": f"Watching: {w.get('question', '')}", "summary": w.get("finding", ""),
                        "evidence": "secondary", "checked": w["checked"],
                        "source": w.get("source", FEED_REPO)})
    out.sort(key=lambda e: (e["date"], e["id"]), reverse=True)
    return out


def _esc(s: str) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def feed_atom(entries: list[dict], today: dt.date) -> str:
    """Atom 1.0. Ids are tag URIs, so they stay stable when the site moves."""
    stamp = lambda d: f"{d.isoformat()}T00:00:00Z"
    rows = ['<?xml version="1.0" encoding="utf-8"?>',
            '<feed xmlns="http://www.w3.org/2005/Atom">',
            "  <title>Subrosa: privacy-law changes</title>",
            "  <subtitle>What changed in the readings, what takes effect, and what is being watched. Each entry carries its evidence grade and checked date. Information, not legal advice.</subtitle>",
            "  <id>tag:subrosa.fevra.dev,2026:feed</id>",
            f'  <link rel="self" href="{FEED_HOME}feed.xml"/>',
            f'  <link rel="alternate" href="{FEED_HOME}"/>',
            f'  <link rel="related" href="{FEED_REPO}"/>',
            f"  <updated>{stamp(today)}</updated>",
            "  <author><name>Subrosa</name></author>",
            "  <rights>CC BY 4.0</rights>"]
    for e in entries:
        body = f"{e['summary']} [Evidence: {e['evidence']}. Checked {e['checked'].isoformat()}.]"
        rows += ["  <entry>",
                 f"    <id>tag:subrosa.fevra.dev,2026:{_esc(e['id'])}</id>",
                 f"    <title>{_esc(e['place'])} — {_esc(e['title'])}</title>",
                 f"    <updated>{stamp(e['date'])}</updated>",
                 f'    <link rel="related" href="{_esc(e["source"])}"/>',
                 f'    <category term="{e["kind"]}"/>',
                 f'    <category term="{_esc(e["regime"])}" label="regime"/>',
                 f'    <category term="evidence:{e["evidence"]}"/>',
                 f"    <summary>{_esc(body)}</summary>",
                 "  </entry>"]
    rows.append("</feed>")
    return "\n".join(rows) + "\n"


def feed_json(entries: list[dict], today: dt.date) -> str:
    """JSON Feed 1.1, with the structured fields under `_subrosa`."""
    items = [{"id": e["id"], "title": f"{e['place']} — {e['title']}", "content_text": e["summary"],
              "date_published": f"{e['date'].isoformat()}T00:00:00Z", "external_url": e["source"],
              "tags": [e["kind"], e["regime"], f"evidence:{e['evidence']}"],
              "_subrosa": {"regime": e["regime"], "kind": e["kind"], "evidence": e["evidence"],
                           "checked": e["checked"].isoformat(),
                           **({"effective": e["effective"].isoformat()} if e.get("effective") else {})}}
             for e in entries]
    doc = {"version": "https://jsonfeed.org/version/1.1", "title": "Subrosa: privacy-law changes",
           "home_page_url": FEED_HOME, "feed_url": f"{FEED_HOME}feed.json", "description": "Information, not legal advice. CC BY 4.0.",
           "_subrosa": {"as_of": today.isoformat()}, "items": items}
    return json.dumps(doc, indent=1, ensure_ascii=False) + "\n"


QUESTIONS_PATH = ROOT / "taxonomy" / "questions.toml"


def load_questions(path: Path = QUESTIONS_PATH) -> dict:
    return tomllib.loads(path.read_text()) if path.exists() else {"group": [], "question": [], "names": {}}


def _field_values(recs: list[dict], key: str, today: dt.date) -> list:
    """Every value the general laws hold in force for `key`, conditional tiers included."""
    vals = []
    for rec in recs:
        if is_sectoral(rec):
            continue
        for sc in scopes(rec):
            for cond in (False, True):
                c = view(rec, sc, today, conditional=cond).get(key)
                if c is not None:
                    vals.append(c["value"])
    return vals


def _token(v) -> str:
    """A value as the browsing page writes it with String(): true/false, 72, consent-centric."""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)


def answer_tokens(recs: list[dict], q: dict, today: dt.date) -> dict[str, str]:
    """regime -> the answer token the page shades it by, as the page computes it: the conditional
    tier if there is one, else the field, else the fallback field; "absent" where the law says
    the rule is absent. Base readings are overlaid by the regime's own scope."""
    out = {}
    for rec in recs:
        if is_sectoral(rec):
            continue
        insts = {i["id"]: i for i in rec.get("instrument", [])}
        for sc in scopes(rec):
            if not variant_live(rec, sc, today):
                continue
            eff, cond = {}, {}
            for layer in ([""] if not sc else ["", sc]):
                for c in rec.get("cell", []):
                    if c.get("scope", "") != layer or c["field"] == NOTE:
                        continue
                    if ("value" in c or c.get("absent")) and cell_state(c, insts, today) == "in-force":
                        (cond if c.get("condition") else eff)[f'{c["axis"]}.{c["field"]}'] = c
            c = cond.get(q["field"]) or eff.get(q["field"])
            if c is None and q.get("fallback"):
                c = eff.get(q["fallback"])
            if c is not None:
                out[regime_id(rec, sc)] = "absent" if "value" not in c else _token(c["value"])
    return out


_NUM = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)(?:\s*(%|hours?|days?|h\b))?")


def summary_numbers_ok(summary: str, values: list, key: str) -> list[str]:
    """Numbers in a hand-written summary that the readings do not hold. A number counts as held
    if it equals a value, appears as a number inside a text value, or - for an hours field
    written in days - equals a value divided by 24."""
    bad = []
    nums = [v for v in values if isinstance(v, (int, float)) and not isinstance(v, bool)]
    texts = [v for v in values if isinstance(v, str)]
    for m in _NUM.finditer(summary):
        n, unit = float(m.group(1)), (m.group(2) or "")
        held = n in nums or any(re.search(rf"(?<![\d.]){re.escape(m.group(1))}(?![\d])", t) for t in texts)
        if not held and key.endswith("_hours") and unit.startswith("day"):
            held = n * 24 in nums
        if not held:
            bad.append(m.group(0).strip())
    return bad


def validate_questions(doc: dict, recs: list[dict], schema: dict, today: dt.date) -> list[str]:
    errs, w = [], "taxonomy/questions.toml"
    groups = {g["id"] for g in doc.get("group", [])}
    regimes = {regime_id(r, sc) for r in recs for sc in scopes(r)}
    seen = set()
    for q in doc.get("question", []):
        where = f"{w} question {q.get('id', '?')}"
        for k in ("id", "group", "text", "field", "summary"):
            if not q.get(k):
                errs.append(f"{where}: missing `{k}`")
        if q.get("id") in seen:
            errs.append(f"{where}: duplicate id")
        seen.add(q.get("id"))
        if q.get("group") not in groups:
            errs.append(f"{where}: group {q.get('group')!r} not declared")
        for fk in ("field", "fallback"):
            key = q.get(fk)
            if key and key not in schema["fields"]:
                errs.append(f"{where}: {fk} {key!r} not in schema")
        keys = [q[k] for k in ("field", "fallback") if q.get(k) in schema["fields"]]
        allowed = {"absent"}
        for key in keys:
            sp = schema["fields"][key]
            if sp["type"] == "bool":
                allowed |= {"true", "false"}
            allowed |= set(sp.get("values", []))
        for lab in q.get("labels", {}):
            if lab not in allowed:
                errs.append(f"{where}: label for {lab!r}, which no field here can hold")
        if "deeper" in q:
            d = q["deeper"]
            if not isinstance(d, list) or not all(isinstance(t, str) for t in d) or len(set(d)) != len(d):
                errs.append(f"{where}: `deeper` must list distinct strings, least demanding first")
            else:
                numeric = any(schema["fields"][k]["type"] in ("int", "float") for k in keys)
                for t in d:
                    if t not in allowed and not (numeric and re.fullmatch(r"\d+(\.\d+)?", t)):
                        errs.append(f"{where}: `deeper` lists {t!r}, which no field here can hold")
                if keys and q.get("field") in schema["fields"]:
                    for rg, t in sorted(answer_tokens(recs, q, today).items()):
                        if t not in d:
                            errs.append(f"{where}: {rg} answers {t!r}, which `deeper` does not place")
        if q.get("field") in schema["fields"] and q.get("summary"):
            for n in summary_numbers_ok(q["summary"], _field_values(recs, q["field"], today), q["field"]):
                errs.append(f"{where}: summary says {n!r}, but no reading of {q['field']} in force holds it")
    for rg in doc.get("names", {}):
        if rg not in regimes:
            errs.append(f"{w}: name given for unknown regime {rg!r}")
    return errs


PLACES_PATH = ROOT / "taxonomy" / "places.toml"
MAP_PATH = ROOT / "taxonomy" / "geo" / "map.json"


def load_places(path: Path = PLACES_PATH) -> dict:
    return tomllib.loads(path.read_text()) if path.exists() else {"regions": {}, "dots": {}}


def load_map(path: Path = MAP_PATH) -> dict:
    return json.loads(path.read_text()) if path.exists() else {"world": {"shapes": {}}, "us": {"shapes": {}}}


GROUPS = {"@US": "US-", "@CA": "CA-"}


def expand_places(codes: list[str], regions: dict, shapes: set[str]) -> list[str]:
    """Group tokens to shape codes: @US and @CA by prefix, @EU as eu-gdpr-uk's places."""
    out = []
    for c in codes:
        if c in GROUPS:
            out += sorted(x for x in shapes if x.startswith(GROUPS[c]))
        elif c == "@EU":
            out += regions.get("eu-gdpr-uk", [])
        else:
            out.append(c)
    return sorted(set(out))


def validate_places(doc: dict, geo: dict, recs: list[dict]) -> list[str]:
    errs, w = [], "taxonomy/places.toml"
    general = {regime_id(r, sc) for r in recs if not is_sectoral(r) for sc in scopes(r)}
    sectoral = {r["id"] for r in recs if is_sectoral(r)}
    shapes = set(geo["world"]["shapes"])
    regions, dots = doc.get("regions", {}), doc.get("dots", {})
    for rid, codes in doc.get("also", {}).items():
        if rid not in sectoral:
            errs.append(f"{w}: [also] lists {rid!r}, which is not a sectoral law")
        for code in codes:
            if code.startswith("@") and code not in GROUPS and code != "@EU":
                errs.append(f"{w}: {rid} lists unknown group {code!r}")
            elif not code.startswith("@") and code not in shapes:
                errs.append(f"{w}: {rid} lists {code!r}, which taxonomy/geo/map.json does not draw")
    for rg, codes in regions.items():
        if rg not in general:
            errs.append(f"{w}: places given for {rg!r}, which is not a general law")
        for code in codes:
            if code not in shapes:
                errs.append(f"{w}: {rg} lists {code!r}, which taxonomy/geo/map.json does not draw")
    for rg, pt in dots.items():
        if rg not in general:
            errs.append(f"{w}: dot given for {rg!r}, which is not a general law")
        if not (isinstance(pt, list) and len(pt) == 2 and -180 <= pt[0] <= 180 and -90 <= pt[1] <= 90):
            errs.append(f"{w}: dot for {rg} must be [longitude, latitude]")
    for rg in sorted(general):
        if not regions.get(rg) and rg not in dots:
            errs.append(f"{w}: {rg} has no place on the map")
    return errs


def _map_payload() -> dict:
    """The outlines plus each regime's places, with dots projected into the world layer."""
    if str(ROOT / "tools") not in sys.path:
        sys.path.insert(0, str(ROOT / "tools"))
    import mapdata  # noqa: E402  (stdlib-only sibling module)
    geo, places = load_map(), load_places()
    layer = lambda k: {"box": geo[k]["box"], "shapes": geo[k]["shapes"], "names": geo[k]["names"]}
    dots = {rg: mapdata.project_point(geo["world"], mapdata.equal_earth, *pt) for rg, pt in places.get("dots", {}).items()}
    regions, shapes = places.get("regions", {}), set(geo["world"]["shapes"])
    also = {rid: expand_places(codes, regions, shapes) for rid, codes in places.get("also", {}).items()}
    return {"world": layer("world"), "us": layer("us"), "ca": layer("ca"), "regions": regions, "dots": dots, "also": also}


SITE_PAGES = {"index.html": ROOT / "tools" / "site.html", "reference.html": ROOT / "tools" / "site-reference.html"}
SITE_SLOT = "/*__SUBROSA_DATA__*/"


def site_pages(recs: list[dict], schema: dict, today: dt.date) -> dict[str, str]:
    """The browsing site: index.html (plain questions and countries) and reference.html (every
    reading, matrix, fields, compare, conflicts, timeline). Each page is self-contained and
    carries the same data: the export plus axis names, the horizon and the questions. A pure
    function of the data and `today`. The pages load nothing from the network; their CSP forbids it."""
    doc = export_doc(recs, schema, today)
    doc["axes"] = {k: v["name"] for k, v in schema["axis"].items()}
    doc["horizon"] = horizon_rows(recs, today)
    doc["questions"] = _plain(load_questions())
    out = {}
    for name, template in SITE_PAGES.items():
        if name == "index.html":
            doc["map"] = _map_payload()
        else:
            doc.pop("map", None)
        data = json.dumps(doc, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        # Inside <script>, "</" could close the element early; "<!--" could open a comment state.
        data = data.replace("</", "<\\/").replace("<!--", "<\\u0021--")
        page = template.read_text()
        if page.count(SITE_SLOT) != 1:
            raise ValueError(f"{template} must contain {SITE_SLOT} exactly once")
        out[name] = page.replace(SITE_SLOT, data).replace("__AS_OF__", today.isoformat())
    return out


ID_RE = re.compile(r"^[a-z]{2}(-[a-z0-9]+)+$")


def scaffold(schema: dict, rid: str, title: str, instrument: str, source: str, today: dt.date,
             in_force: dt.date | None = None, sectoral: bool = False, data: list[str] | None = None) -> str:
    """A new record file: one instrument and an empty cell for every required field, so `status`
    shows exactly what is left to find. Every TODO must go before `check` passes."""
    if not ID_RE.match(rid):
        raise ValueError(f"id {rid!r} must look like cc-name (lower case, country prefix first), e.g. nz-privacy-act")
    if not source.startswith(("http://", "https://")):
        raise ValueError("--source must be the URL you read the instrument's status from")
    bad = sorted(set(data or []) - set(schema["trigger_data"]))
    if bad:
        raise ValueError(f"unknown data class(es) {', '.join(bad)}; known: {', '.join(schema['trigger_data'])}")
    if sectoral and not data:
        raise ValueError("a sectoral record needs --data (the data classes that trigger it)")
    q = lambda v: json.dumps(v, ensure_ascii=False)
    L = [f'schema = "{schema["version"]}"', f"id = {q(rid)}", f"title = {q(title)}"]
    if sectoral:
        L.append('kind = "sectoral"')
    L += ['summary = "TODO: one paragraph - what is distinctive about this regime."', ""]
    if sectoral:
        L += ["[trigger]", f"data = {q(sorted(data))}", f"where = {q([rid.split('-')[0]])}",
              'cite = "TODO: the scope section"',
              'text = "TODO: data class x entity class x place. State the entity test the reader must confirm."', ""]
    L += ["[[instrument]]", f"id = {q(rid)}", f"name = {q(instrument)}"]
    L.append(f"in_force = {in_force.isoformat()}" if in_force else f"# in_force = YYYY-MM-DD   # or enacted = ..., introduced = ...")
    L += [f"checked = {today.isoformat()}", f"source = {q(source)}", ""]
    L += ["# Fill each cell: value, cite, evidence (primary | secondary), source, checked.",
          "# Leave a cell empty if you could not find the answer - it shows as *not located*.",
          "# Use `absent = true` with `text` when the regime has no such rule.", ""]
    axes = ["A1"] if sectoral else omnibus_axes(schema)
    for key, spec in schema["fields"].items():
        ax, name = key.split(".")
        if ax in axes and spec.get("required"):
            hint = f"   # {spec['type']}" + (f": {' | '.join(spec['values'])}" if spec.get("values") else "")
            L += ["[[cell]]", f'axis = "{ax}"', f'field = "{name}"{hint}', f"instrument = {q(rid)}", ""]
    return "\n".join(L)


# ---------- conflicts (typed register), code links, diff ----------

CONFLICTS_PATH = ROOT / "taxonomy" / "conflicts.toml"
CONFLICTS_PAGE = ROOT / "taxonomy" / "regulatory-taxonomy--conflicts.md"
CRATES_DIR = ROOT / "code" / "crates"
MATCH_OPS = {"has", "eq", "in", "min", "exists"}


def load_conflicts(path: Path = CONFLICTS_PATH) -> dict:
    return tomllib.loads(path.read_text()) if path.exists() else {"conflict": []}


def all_regimes(recs: list[dict]) -> dict[str, tuple[dict, str]]:
    """regime id -> (record, scope), overlays included under their record id."""
    return {regime_id(r, s): (r, s) for r in recs for s in scopes(r)}


def _matches(m: dict, rec: dict, cells: dict, schema: dict) -> bool:
    if "trigger_data" in m:
        return is_sectoral(rec) and m["trigger_data"] in rec["trigger"]["data"]
    c = cells.get(m["field"])
    if c is None:
        return False
    v = c["value"]
    if "has" in m:
        return m["has"] in v
    if "eq" in m:
        return v == m["eq"]
    if "in" in m:
        return v in m["in"]
    if "min" in m:
        order = schema["fields"][m["field"]]["values"]
        return order.index(v) >= order.index(m["min"])
    return True  # exists


def side_parties(side: dict, recs: list[dict], schema: dict, today: dt.date) -> list[str]:
    """Regimes on this side: named ones, plus every regime whose in-force cells satisfy a matcher.
    This is what makes a new record join a conflict without anyone editing the register."""
    got = {n["regime"] for n in side.get("named", [])}
    for rg, (rec, scope) in all_regimes(recs).items():
        cells = view(rec, scope, today)
        if any(_matches(m, rec, cells, schema) for m in side.get("match", [])):
            got.add(rg)
    return sorted(got)


def validate_conflicts(doc: dict, recs: list[dict], schema: dict, crates: dict) -> list[str]:
    errs, seen, known = [], set(), all_regimes(recs)
    for c in doc.get("conflict", []):
        w = f"conflicts.toml {c.get('id', '?')}"
        if c.get("id") in seen:
            errs.append(f"{w}: duplicate id")
        seen.add(c.get("id"))
        for k in ("id", "title", "kind", "modes", "principles", "side", "part"):
            if k not in c:
                errs.append(f"{w}: missing `{k}`")
        if c.get("kind") not in ("incompatible", "tension"):
            errs.append(f"{w}: kind must be incompatible or tension")
        errs += [f"{w}: mode {m!r} not in {schema['tag_modes']}" for m in c.get("modes", []) if m not in schema["tag_modes"]]
        errs += [f"{w}: principle {x!r} unknown" for x in c.get("principles", []) if x not in schema["principles"]]
        errs += [f"{w}: data class {x!r} unknown" for x in c.get("data", []) if x not in schema["trigger_data"]]
        errs += [f"{w}: crate {x!r} not found in code/crates" for x in c.get("crates", []) if x not in crates]
        if len(c.get("side", [])) != 2:
            errs.append(f"{w}: exactly two sides required")
        for sd in c.get("side", []):
            if not (sd.get("design") or sd.get("match") or sd.get("named")):
                errs.append(f"{w}: side {sd.get('label')!r} has no design, match or named party")
            for n in sd.get("named", []):
                if n.get("regime") not in known:
                    errs.append(f"{w}: named regime {n.get('regime')!r} does not exist")
            for m in sd.get("match", []):
                if "trigger_data" in m:
                    if m["trigger_data"] not in schema["trigger_data"]:
                        errs.append(f"{w}: trigger_data {m['trigger_data']!r} unknown")
                    continue
                ops = set(m) - {"field"}
                if m.get("field") not in schema["fields"]:
                    errs.append(f"{w}: matcher field {m.get('field')!r} not in schema")
                elif len(ops) != 1 or not ops <= MATCH_OPS:
                    errs.append(f"{w}: matcher on {m['field']} needs exactly one of {sorted(MATCH_OPS)}")
                elif "min" in m and m["min"] not in schema["fields"][m["field"]].get("values", []):
                    errs.append(f"{w}: `min` value {m['min']!r} is not in the field's ranked values")
    # The crate-conflict link is declared on both ends; they must agree.
    for name, meta in crates.items():
        listed = sorted(c["id"] for c in doc.get("conflict", []) if name in c.get("crates", []))
        if sorted(meta.get("conflicts", [])) != listed:
            errs.append(f"code/crates/{name}/Cargo.toml: conflicts {sorted(meta.get('conflicts', []))} "
                        f"disagree with conflicts.toml {listed}")
    return errs


def conflict_view(doc: dict, recs: list[dict], schema: dict, today: dt.date) -> list[dict]:
    out = []
    for c in doc.get("conflict", []):
        sides = [{"label": sd["label"], "design": sd.get("design", ""),
                  "parties": side_parties(sd, recs, schema, today)} for sd in c["side"]]
        out.append({"id": c["id"], "title": c["title"], "kind": c["kind"], "modes": c["modes"],
                    "principles": c["principles"], "crates": c.get("crates", []), "data": c.get("data", []),
                    "sides": sides})
    return out


def applicable_conflicts(cv: list[dict], selected: set[str], data: set[str]) -> list[dict]:
    """Conflicts a product in these regimes should design around. A side is present when it is a
    design condition (always possible) or one of its parties is selected. A conflict with a data
    gate needs that data class; one with no regime party at all applies only through its gate."""
    out = []
    for c in cv:
        hits = [sorted(set(sd["parties"]) & selected) for sd in c["sides"]]
        present = [bool(h) or bool(sd["design"]) for h, sd in zip(hits, c["sides"])]
        gated = bool(c["data"])
        if gated and not (set(c["data"]) & data):
            continue
        if all(present) and (any(hits) or gated):
            out.append({**{k: c[k] for k in ("id", "title", "kind", "modes", "crates")},
                        "your_parties": sorted(set().union(*hits))})
    return out


def conflicts_page(doc: dict, recs: list[dict], schema: dict, as_of: dt.date) -> str:
    cv = {c["id"]: c for c in conflict_view(doc, recs, schema, as_of)}
    L = [f"# {doc['title']}", "", "<!-- GENERATED by tools/subrosa.py render from taxonomy/conflicts.toml - do not edit. -->", "",
         f"> {doc['review']}", "", doc["intro"], "",
         f"{_ASOF}{as_of.isoformat()}**: the \"Parties in the data\" lines are derived from record cells in force on that "
         "date, so a new record joins a conflict by its cells.", "", "---", ""]
    for c in doc["conflict"]:
        L.append(f"## {c['id']} — {c['title']}")
        L += [f"{pt['label']}{' ' if pt['text'] and not pt['text'].startswith(chr(10)) else ''}{pt['text']}" for pt in c["part"]]
        for sd in cv[c["id"]]["sides"]:
            who = ", ".join(sd["parties"]) if sd["parties"] else "none modelled"
            L.append(f"**Parties in the data — {sd['label']}:** {who}" + (f" · design condition: {sd['design']}" if sd["design"] else ""))
        if c.get("crates"):
            L.append("**Reference code:** " + ", ".join(f"`{x}`" for x in c["crates"])
                     + " (a primitive a compliant system must wrap; not a discharge)")
        L.append("")
    L += ["---", "", doc["rule"], ""]
    for h in doc.get("history", []):
        L += [h, ""]
    return "\n".join(L).rstrip("\n") + "\n"


def load_crates(crates_dir: Path = CRATES_DIR) -> dict:
    """crate name -> its `[package.metadata.subrosa]` table (empty dict if undeclared)."""
    out = {}
    if crates_dir.exists():
        for d in sorted(crates_dir.iterdir()):
            f = d / "Cargo.toml"
            if f.exists():
                t = tomllib.loads(f.read_text())
                out[t["package"]["name"]] = t["package"].get("metadata", {}).get("subrosa", {})
    return out


def validate_crates(crates: dict, schema: dict) -> list[str]:
    errs = []
    for name, meta in crates.items():
        w = f"code/crates/{name}/Cargo.toml"
        if not meta.get("serves"):
            errs.append(f"{w}: no [package.metadata.subrosa] `serves` entries - every crate must say what it serves")
            continue
        if not meta.get("denies"):
            errs.append(f"{w}: `denies` (the property its negative test rejects) is required")
        for sv in meta["serves"]:
            if sv.get("axis") not in schema["axis"]:
                errs.append(f"{w}: serves axis {sv.get('axis')!r} not in schema")
            if sv.get("principle") not in schema["principles"]:
                errs.append(f"{w}: serves principle {sv.get('principle')!r} unknown")
            if not sv.get("claim") or not sv.get("system_must"):
                errs.append(f"{w}: each `serves` entry needs `claim` and `system_must` (a library is not a system)")
    return errs


def diff_report(recs: list[dict], schema: dict, d1: dt.date, d2: dt.date,
                regimes: set[str] | None = None, data: set[str] | None = None,
                places: set[str] | None = None) -> dict:
    """What changes between two dates: floor values, cells changing state, instruments changing state."""
    f1 = floor(recs, schema, d1, regimes, data, places=places)["fields"]
    f2 = floor(recs, schema, d2, regimes, data, places=places)["fields"]
    fl = []
    for k in schema["fields"]:
        a, b = f1.get(k), f2.get(k)
        if (a or {}).get("floor") != (b or {}).get("floor"):
            fl.append({"field": k, "from": a["floor"] if a else None, "to": b["floor"] if b else None,
                       "set_by": (b or a)["set_by"]})
    keep = None if regimes is None else {rg.partition("/")[0] for rg in regimes}
    cells, insts_out = [], []
    for rec in recs:
        if keep is not None and rec["id"] not in keep and not (data and is_sectoral(rec)):
            continue
        insts = {i["id"]: i for i in rec.get("instrument", [])}
        for i in rec.get("instrument", []):
            a, b = instrument_state(i, d1), instrument_state(i, d2)
            if a != b:
                insts_out.append({"record": rec["id"], "instrument": i["id"], "from": a, "to": b})
        for c in rec.get("cell", []):
            rg = regime_id(rec, c.get("scope", ""))
            if regimes is not None and c.get("scope") and rg not in regimes:
                continue
            a, b = cell_state(c, insts, d1), cell_state(c, insts, d2)
            if a != b:
                cells.append({"regime": rg, "cell": f'{c["axis"]}.{c["field"]}', "from": a, "to": b,
                              "value": c.get("value"), "text": c.get("text", ""), "cite": c.get("cite", "")})
    cells.sort(key=lambda x: (x["regime"], x["cell"]))
    return {"from": d1.isoformat(), "to": d2.isoformat(), "floor": fl, "instruments": insts_out, "cells": cells,
            "note": "Only dated facts already in the records move. A commencement with no fixed date, and anything "
                    "not yet recorded, cannot appear here."}


def diff_text(rep: dict, md: bool = False) -> str:
    L = [f"{'# ' if md else ''}Changes from {rep['from']} to {rep['to']}", ""]
    L.append(f"{'## ' if md else ''}Floor")
    L += [f"- {x['field']}: {_fmt_value(x['from']) if x['from'] is not None else 'no value'} -> "
          f"{_fmt_value(x['to']) if x['to'] is not None else 'no value'} (set by {', '.join(x['set_by'][:4])})"
          for x in rep["floor"]] or ["- no floor value changes"]
    L += ["", f"{'## ' if md else ''}Instruments"]
    L += [f"- {x['record']} / {x['instrument']}: {x['from']} -> {x['to']}" for x in rep["instruments"]] or ["- none"]
    L += ["", f"{'## ' if md else ''}Cells ({len(rep['cells'])})"]
    for x in rep["cells"]:
        val = _fmt_value(x["value"]) if x["value"] is not None else x["text"][:90]
        L.append(f"- {x['regime']} {x['cell']}: {x['from']} -> {x['to']}: {val}" + (f" ({x['cite']})" if x["cite"] else ""))
    L += ["", rep["note"]]
    return "\n".join(L) + "\n"


FLOOR_PAGE = ROOT / "taxonomy" / "regulatory-taxonomy--floor-computed.md"
_ASOF = "**Computed as of "


def floor_page(recs: list[dict], schema: dict, as_of: dt.date) -> str:
    """The floor and the enforcement-mode roll-up as a page. A pure function of the data
    files and `as_of`, so `render --check` can regenerate it at the date the page states."""
    base = floor(recs, schema, as_of)
    every = floor(recs, schema, as_of, overlays={r["id"] for r in recs if is_sectoral(r)})
    prov = provenance(recs, schema, as_of, base)
    cell = lambda v: _fmt_value(v).replace("|", "\\|")
    who = lambda f: ", ".join(f["set_by"][:6]) + (f" +{len(f['set_by']) - 6} more" if len(f["set_by"]) > 6 else "")
    n_omni = len(base["regimes"])
    L = ["# Computed floor and enforcement-mode roll-up", "",
         "<!-- GENERATED by tools/subrosa.py floor-page - do not edit. -->", "",
         f"{_ASOF}{as_of.isoformat()}** from `taxonomy/data/*.toml` ({len(recs)} records, {n_omni} omnibus regimes "
         f"including variants, {len(every['overlays'])} sectoral overlays). Cells that are proposed or pending on that "
         "date are not folded. Not legal advice.", "",
         "The hand-written pages `--floor.md`, `--conflicts.md` and `--arch-rollup.md` carry the reasoning and the "
         "design levers. This page carries the values. Where they disagree, this page is the current one.", "",
         "## Floor", "",
         "`?` marks a floor whose every setter is unverified or flagged. \"Evidence\" is the strongest grade behind "
         "the value; for a union it is the grade of the least-sourced member. \"Overlays on\" folds every sectoral record "
         "in; it applies only where that overlay's trigger is met. A value after `;` is the conditional tier: "
         "a stricter value that binds only above a size threshold (a headcount or volume), shown with its setter "
         "instead of setting the baseline.", "",
         "| Field | Join | Floor (omnibus) | Set by | Evidence | Coverage | With overlays on | Overlay setters |",
         "|---|---|---|---|---|---|---|---|"]
    for key, f in base["fields"].items():
        g = every["fields"][key]
        changed = g["floor"] != f["floor"]
        extra = [x for x in g["set_by"] if x not in f["set_by"]]
        L.append(f"| {key} | {f['join']} | {cell(f['floor'])}{' ?' if f['setter_not_verified'] else ''}{cell(_tier_note(f))} | {who(f)} | "
                 f"{prov[key]['best']}{' (weakest: ' + prov[key]['weakest_element'] + ')' if 'weakest_element' in prov[key] else ''} | "
                 f"{f['regimes_with_value']}/{n_omni} | {cell(g['floor']) + cell(_tier_note(g)) if changed else 'same'} | "
                 f"{', '.join(extra) if extra else '-'} |")
    for key, g in every["fields"].items():
        if key not in base["fields"]:
            L.append(f"| {key} | {g['join']} | - | - | - | 0/{n_omni} | {cell(g['floor'])} | {', '.join(g['set_by'])} |")
    L += ["", "## Enforcement-mode roll-up", "",
          "Counts of in-force cells carrying each tag, per axis, across all records. A cell can carry more than one "
          "tag. This replaces hand-counted shares.", "",
          "| Axis | " + " | ".join(schema["tag_modes"]) + " | Tagged cells |", "|---|" + "---|" * (len(schema["tag_modes"]) + 1)]
    counts, tagged = {}, {}
    for rec in recs:
        insts = {i["id"]: i for i in rec.get("instrument", [])}
        for c in rec.get("cell", []):
            if not c.get("tags") or cell_state(c, insts, as_of) != "in-force":
                continue
            tagged[c["axis"]] = tagged.get(c["axis"], 0) + 1
            for m in {t["mode"] for t in c["tags"]}:
                counts[(c["axis"], m)] = counts.get((c["axis"], m), 0) + 1
    tot = {m: 0 for m in schema["tag_modes"]}
    for ax in sorted(tagged, key=lambda a: (a[0], int(a[1:]))):
        row = [counts.get((ax, m), 0) for m in schema["tag_modes"]]
        for m, n in zip(schema["tag_modes"], row):
            tot[m] += n
        L.append(f"| {ax} {schema['axis'][ax]['name']} | " + " | ".join(str(n) for n in row) + f" | {tagged[ax]} |")
    crates = load_crates()
    all_tags = sum(tot.values()) or 1
    L.append("| **All** | " + " | ".join(f"{tot[m]} ({round(100 * tot[m] / all_tags)}%)" for m in schema["tag_modes"])
             + f" | {sum(tagged.values())} |")
    if crates:
        L += ["", "## Reference code", "",
              "Each crate is a primitive a compliant system must wrap. It serves an axis; it does not discharge it. "
              "Declared in each crate's `Cargo.toml` under `[package.metadata.subrosa]`.", "",
              "| Crate | Axis | Principle | What it provides | What the system must still guarantee | Denies |", "|---|---|---|---|---|---|"]
        for name, meta in crates.items():
            for sv in meta.get("serves", []):
                L.append(f"| `{name}` | {sv['axis']} | {sv['principle']} | {sv['claim']} | {sv['system_must']} | {meta.get('denies', '')} |")
    return "\n".join(L) + "\n"


def _stamped_stale(path: Path, build) -> bool:
    """A generated page that states its own as-of date: regenerate at that date and compare."""
    if not path.exists():
        return True
    text = path.read_text()
    i = text.find(_ASOF)
    if i < 0:
        return True
    try:
        as_of = dt.date.fromisoformat(text[i + len(_ASOF):i + len(_ASOF) + 10])
    except ValueError:
        return True
    return text != build(as_of)


def floor_page_stale(recs: list[dict], schema: dict) -> bool:
    return _stamped_stale(FLOOR_PAGE, lambda d: floor_page(recs, schema, d))


def conflicts_page_stale(recs: list[dict], schema: dict) -> bool:
    doc = load_conflicts()
    return bool(doc["conflict"]) and _stamped_stale(CONFLICTS_PAGE, lambda d: conflicts_page(doc, recs, schema, d))


def stale_renders(recs: list[dict], schema: dict) -> list[str]:
    bad = [r["id"] for r in recs
           if not md_path(r).exists() or md_path(r).read_text() != render(r, schema)]
    return (bad + (["floor-computed"] if floor_page_stale(recs, schema) else [])
            + (["conflicts"] if conflicts_page_stale(recs, schema) else []))


def refuse_stale(rep: dict, allowed: bool) -> bool:
    if not rep["stale"] or allowed:
        return False
    for s in rep["stale"]:
        print(f"error: {s['regime']} is stale (last checked {s['current_as_of']}); "
              f"re-check it or pass --allow-stale", file=sys.stderr)
    return True


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="subrosa", description=__doc__.splitlines()[0])
    ap.add_argument("--as-of", type=dt.date.fromisoformat, default=dt.date.today())
    ap.add_argument("--json", action="store_true")
    common = argparse.ArgumentParser(add_help=False)  # so the flags also work after the subcommand
    common.add_argument("--as-of", type=dt.date.fromisoformat, default=argparse.SUPPRESS)
    common.add_argument("--json", action="store_true", default=argparse.SUPPRESS)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", parents=[common])
    r = sub.add_parser("render", parents=[common])
    r.add_argument("--check", action="store_true")
    sub.add_parser("status", parents=[common])
    f = sub.add_parser("floor", parents=[common])
    f.add_argument("--regimes", help="comma-separated regime ids, e.g. jp-appi,ca-pipeda-law25/qc")
    f.add_argument("--data", help="data classes in play, e.g. health,children - fires matching sectoral overlays")
    f.add_argument("--overlays", help="sectoral records to apply regardless of --data, e.g. us-hipaa")
    f.add_argument("--places", help="sub-national places in scope, e.g. on,il - needed by overlays confined to a place "
                                    "when --regimes is given")
    f.add_argument("--provenance", action="store_true", help="show the evidence behind each floor value")
    sc = sub.add_parser("scope", parents=[common], help="what applies to a product: regimes, overlays, floor, changes ahead")
    sc.add_argument("--markets", required=True, help="market codes or regime ids, e.g. jp,eu,uk,qc,us-ca-ccpa")
    sc.add_argument("--data", default="", help="data classes in play, e.g. health,children")
    sc.add_argument("--within", type=int, default=365, help="look-ahead window in days for changes")
    sc.add_argument("--md", action="store_true")
    br = sub.add_parser("breach", parents=[common], help="every regulator's breach deadline for one incident")
    br.add_argument("--discovered", required=True, help="when you became aware, ISO 8601, e.g. 2026-12-13T09:00")
    br.add_argument("--tz", help="IANA zone, e.g. America/Toronto; needed when --discovered has no offset")
    br.add_argument("--markets", required=True, help="market codes or regime ids, e.g. eu,ca,jp")
    br.add_argument("--data", default="", help="data classes in play, e.g. health,financial")
    br.add_argument("--overlays", default="", help="sectoral records to apply regardless of --data, e.g. eu-nis2")
    br.add_argument("--md", action="store_true")
    br.add_argument("--allow-stale", action="store_true", help="print even when a record in scope is stale")
    lv = sub.add_parser("leverage", parents=[common],
                        help="your rights, how fast the law wants an answer and where to complain")
    lv.add_argument("--markets", required=True, help="market codes or regime ids where you live, e.g. eu,uk,us-co")
    lv.add_argument("--rights", default="", help="only these rights, e.g. access,erasure")
    lv.add_argument("--data", default="", help="kinds of data the organisation holds, e.g. health - adds sector laws")
    lv.add_argument("--allow-stale", action="store_true", help="print even when a record in scope is stale")
    how = lv.add_mutually_exclusive_group()
    how.add_argument("--letter", action="store_true", help="print a request letter with blanks for your details")
    how.add_argument("--md", action="store_true")
    nw = sub.add_parser("new", parents=[common], help="scaffold a new record file")
    nw.add_argument("id", help="cc-name, e.g. nz-privacy-act")
    nw.add_argument("--title", required=True)
    nw.add_argument("--instrument", required=True, help="the statute's name and number")
    nw.add_argument("--source", required=True, help="URL the instrument's status was read from")
    nw.add_argument("--in-force", type=dt.date.fromisoformat)
    nw.add_argument("--sectoral", action="store_true")
    nw.add_argument("--data", default="", help="trigger data classes for a sectoral record")
    cf = sub.add_parser("conflicts", parents=[common], help="the conflict register with parties derived from the data")
    cf.add_argument("--markets", help="limit to conflicts that apply to these markets")
    cf.add_argument("--data", default="")
    df = sub.add_parser("diff", parents=[common], help="what changes between two dates")
    df.add_argument("--from", dest="d1", type=dt.date.fromisoformat, required=True)
    df.add_argument("--to", dest="d2", type=dt.date.fromisoformat, required=True)
    df.add_argument("--markets", help="limit to these markets")
    df.add_argument("--data", default="")
    df.add_argument("--md", action="store_true")
    ex = sub.add_parser("export", parents=[common], help="the whole taxonomy as one JSON document")
    ex.add_argument("--out", help="write here instead of stdout")
    q = sub.add_parser("query", parents=[common])
    q.add_argument("field", help="AXIS.FIELD, e.g. A9.child_age")
    sub.add_parser("horizon", parents=[common])
    st = sub.add_parser("site", parents=[common], help="build the browsing site: self-contained HTML pages")
    st.add_argument("--out", default=str(ROOT / "site"), help="directory to write index.html and reference.html into")
    fd = sub.add_parser("feed", parents=[common], help="the change feed as Atom (default) or JSON Feed")
    fd.add_argument("--format", choices=["atom", "json", "text"], default="text")
    fd.add_argument("--regime", action="append", help="only these regimes (repeatable)")
    fd.add_argument("--kind", action="append", choices=CHANGE_KINDS, help="only these kinds (repeatable)")
    sw = sub.add_parser("sweep", parents=[common], help="the currency-sweep agenda: what is overdue, what to re-check")
    sw.add_argument("--md", action="store_true", help="markdown, for an issue body")
    sw.add_argument("--within", type=int, default=120, help="look-ahead window in days for commencements")
    sw.add_argument("--fail-if-due", action="store_true", help="exit 3 when anything is overdue")
    sw.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)
    today = args.as_of

    errs, warns, recs, schema = check_all(today)
    if args.cmd == "check":
        for w in warns:
            print(f"WARN: {w}")
        for e in errs:
            print(f"FAIL: {e}")
        print(f"{len(recs)} structured records, {len(errs)} failures, {len(warns)} warnings")
        return 1 if errs else 0
    if errs:
        print("data fails `check`; fix that first", file=sys.stderr)
        return 1

    if args.cmd == "render":
        if args.check:
            bad = stale_renders(recs, schema)
            for b in bad:
                print(f"FAIL: regulatory-taxonomy--{b}.md is out of date - run `tools/subrosa.py render`")
            return 1 if bad else 0
        for rec in recs:
            md_path(rec).write_text(render(rec, schema))
            print(f"wrote {md_path(rec).relative_to(ROOT)}")
        FLOOR_PAGE.write_text(floor_page(recs, schema, today))
        print(f"wrote {FLOOR_PAGE.relative_to(ROOT)}")
        cdoc = load_conflicts()
        if cdoc["conflict"]:
            CONFLICTS_PAGE.write_text(conflicts_page(cdoc, recs, schema, today))
            print(f"wrote {CONFLICTS_PAGE.relative_to(ROOT)}")
        return 0

    if args.cmd == "status":
        rows = []
        for rec in recs:
            label, got, need = depth(rec, schema, today)
            census = {}
            for c in rec.get("cell", []):
                v = verification(c)
                census[v] = census.get(v, 0) + 1
            rows.append({"record": rec["id"], "depth": label, "required": f"{got}/{need}",
                         "current_as_of": str(currency(rec, today)), "cells": census})
        if args.json:
            print(json.dumps(rows, indent=2))
        else:
            for x in rows:
                print(f"{x['record']:<20} {x['depth']:<9} required {x['required']:<6} "
                      f"current {x['current_as_of']}  {x['cells']}")
        return 0

    if args.cmd == "floor":
        csv = lambda v: set(v.split(",")) if v else None
        regimes = csv(args.regimes)
        places = (csv(args.places) or set()) if regimes is not None else csv(args.places)
        try:
            if bad := sorted((csv(args.data) or set()) - set(schema["trigger_data"])):
                raise ValueError(f"unknown data class(es) {', '.join(bad)}; known: {', '.join(schema['trigger_data'])}")
            res = floor(recs, schema, today, regimes, csv(args.data), csv(args.overlays), places)
        except ValueError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        derived = DERIVED_PAGES
        total = sum(1 for p in (ROOT / "taxonomy").glob("regulatory-taxonomy--*.md")
                    if p.stem.split("--", 1)[1] not in derived)
        res["coverage_note"] = (f"{len(recs)} of {total} records are structured; the rest are still prose "
                                f"and are NOT in this fold - the floor is PARTIAL until they migrate")
        prov = provenance(recs, schema, today, res) if args.provenance else None
        if prov:
            res["provenance"] = prov
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(f"floor as of {res['as_of']} over {', '.join(res['regimes'])}")
            print(f"NOTE: {res['coverage_note']}")
            for o in res["overlays"]:
                print(f"OVERLAY {o['id']} fired ({o['why']}). Confirm the entity class: {o['confirm'].splitlines()[0][:200]}")
            for k, v in res["fields"].items():
                flag = f"  [flagged: {', '.join(v['setter_not_verified'])}]" if v["setter_not_verified"] else ""
                print(f"  {k:<28} {_fmt_value(v['floor'])}   <- {', '.join(v['set_by'])} "
                      f"({v['regimes_with_value']}/{len(res['regimes'])} regimes have a value){flag}")
                if v.get("conditional"):
                    t = v["conditional"]
                    for rg, w in t["when"].items():
                        print(f"      conditional: {_fmt_value(t['floor'])} <- {rg}, only above: {w[:160]}")
                if prov:
                    top = prov[k]["setters"][0]
                    weak = f"; weakest member {prov[k]['weakest_element']}" if "weakest_element" in prov[k] else ""
                    print(f"      evidence: {prov[k]['best']}{weak}; best anchor {top['regime']} {top['cite']} {top['source']}")
        return 0

    if args.cmd == "query":
        if args.field not in schema["fields"]:
            print(f"unknown field {args.field}", file=sys.stderr)
            return 1
        rows = []
        for rec in recs:
            insts = {i["id"]: i for i in rec["instrument"]}
            for c in rec.get("cell", []):
                if f'{c["axis"]}.{c["field"]}' == args.field:
                    rows.append({"regime": regime_id(rec, c.get("scope", "")),
                                 "value": c.get("value"), "state": cell_state(c, insts, today),
                                 "when": _when(c, insts).replace("**", ""), "cite": c.get("cite"),
                                 "verification": verification(c)})
        if args.json:
            print(json.dumps(rows, indent=2, default=str))
        else:
            for x in rows:
                print(f"{x['regime']:<22} {_fmt_value(x['value']) if x['value'] is not None else '-':<22} "
                      f"{x['state']:<9} {x['verification']:<11} {x['cite'] or ''}  [{x['when']}]")
        return 0

    if args.cmd == "sweep":
        ag = agenda(recs, schema, today, args.within)
        if not args.quiet:
            print(json.dumps(ag, indent=2, default=str) if args.json else agenda_text(ag, args.md))
        return 3 if args.fail_if_due and ag["overdue"] else 0

    if args.cmd == "scope":
        csv = lambda v: {x.strip() for x in v.split(",") if x.strip()}
        try:
            rep = scope_report(recs, schema, today, csv(args.markets), csv(args.data), args.within)
        except ValueError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        sys.stdout.write(json.dumps(_plain(rep), indent=2) + "\n" if args.json else scope_text(rep, args.md))
        return 0

    if args.cmd == "breach":
        csv = lambda v: {x.strip() for x in v.split(",") if x.strip()}
        try:
            when = dt.datetime.fromisoformat(args.discovered)
            if args.tz:
                from zoneinfo import ZoneInfo
                zone = ZoneInfo(args.tz)
                when = at_place(when, zone) if when.tzinfo is None else when.astimezone(zone)
            rep = breach_report(recs, schema, today, csv(args.markets), csv(args.data), csv(args.overlays), when)
        except (ValueError, KeyError, OverflowError) as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        if refuse_stale(rep, args.allow_stale):
            return 3
        sys.stdout.write(json.dumps(_plain(rep), indent=2) + "\n" if args.json else breach_text(rep, args.md))
        return 0

    if args.cmd == "leverage":
        csv = lambda v: {x.strip() for x in v.split(",") if x.strip()}
        try:
            rep = leverage_report(recs, schema, today, csv(args.markets), csv(args.data), csv(args.rights))
            if args.letter:
                rep.update(letter_view(rep, load_letter()))
        except ValueError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        if refuse_stale(rep, args.allow_stale):
            return 3
        sys.stdout.write(json.dumps(_plain(rep), indent=2) + "\n" if args.json
                         else letter_text(rep) if args.letter else leverage_text(rep, args.md))
        return 0

    if args.cmd == "new":
        path = DATA_DIR / f"{args.id}.toml"
        if path.exists():
            print(f"error: {path.relative_to(ROOT)} already exists", file=sys.stderr)
            return 2
        try:
            text = scaffold(schema, args.id, args.title, args.instrument, args.source, today, args.in_force,
                            args.sectoral, [x for x in args.data.split(",") if x])
        except ValueError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        path.write_text(text)
        print(f"wrote {path.relative_to(ROOT)}\n"
              f"next: fill the cells, replace every TODO, then `tools/subrosa.py check && tools/subrosa.py render`\n"
              f"registry row for taxonomy/regulatory-taxonomy.md:\n"
              f"| {args.title} | `regulatory-taxonomy--{args.id}.md` | TIER | structured (v2.0) — depth derived |")
        return 0

    if args.cmd in ("conflicts", "diff"):
        csv = lambda v: {x.strip() for x in (v or "").split(",") if x.strip()}
        regimes = places = None
        if args.markets:
            try:
                regimes, unknown, _, places = resolve_markets(recs, csv(args.markets), schema)
            except ValueError as e:
                print(f"error: {e}", file=sys.stderr)
                return 2
            if unknown:
                print(f"error: unknown market code(s) {', '.join(unknown)}; known: {', '.join(market_codes(recs, schema))}", file=sys.stderr)
                return 2
        data = csv(args.data)
        if args.cmd == "diff":
            if args.d2 < args.d1:
                print("error: --to is before --from", file=sys.stderr)
                return 2
            rep = diff_report(recs, schema, args.d1, args.d2, regimes, data, places)
            sys.stdout.write(json.dumps(_plain(rep), indent=2) + "\n" if args.json else diff_text(rep, args.md))
            return 0
        cv = conflict_view(load_conflicts(), recs, schema, today)
        if regimes is not None:
            fired = {o["id"] for o in floor(recs, schema, today, regimes, data, places=places)["overlays"]}
            ids = {c["id"] for c in applicable_conflicts(cv, regimes | fired, data)}
            cv = [c for c in cv if c["id"] in ids]
        if args.json:
            print(json.dumps(cv, indent=2))
        else:
            for c in cv:
                print(f"{c['id']} {c['title']} [{c['kind']}; {', '.join(c['modes']) or '-'}]")
                for sd in c["sides"]:
                    print(f"    {sd['label']}: {', '.join(sd['parties']) or '-'}" + (f"  (design: {sd['design']})" if sd["design"] else ""))
        return 0

    if args.cmd == "site":
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        for name, text in site_pages(recs, schema, today).items():
            (out / name).write_text(text)
            print(f"wrote {out / name} ({len(text)} bytes)")
        ents = feed_entries(recs, load_changes(), today)
        for name, text in (("feed.xml", feed_atom(ents, today)), ("feed.json", feed_json(ents, today))):
            (out / name).write_text(text)
            print(f"wrote {out / name} ({len(ents)} entries)")
        return 0
    if args.cmd == "export":
        text = json.dumps(export_doc(recs, schema, today), indent=1, ensure_ascii=False, sort_keys=True) + "\n"
        if args.out:
            Path(args.out).write_text(text)
            print(f"wrote {args.out} ({len(text)} bytes)")
        else:
            sys.stdout.write(text)
        return 0

    if args.cmd == "feed":
        ents = [e for e in feed_entries(recs, load_changes(), today)
                if (not args.regime or e["regime"] in args.regime) and (not args.kind or e["kind"] in args.kind)]
        if args.format == "atom":
            sys.stdout.write(feed_atom(ents, today))
        elif args.format == "json":
            sys.stdout.write(feed_json(ents, today))
        else:
            for e in ents:
                print(f"{e['date']} {e['kind']:<12} {e['regime']:<16} {e['title'][:80]}  [{e['evidence']}, checked {e['checked']}]")
        return 0
    if args.cmd == "horizon":
        rows = horizon_rows(recs, today)
        if args.json:
            print(json.dumps(rows, indent=2, default=str))
        else:
            for x in rows:
                val = _fmt_value(x["value"]) if x["value"] is not None else x["text"][:70]
                print(f"{x['state']:<9} {x['regime']:<20} {x['cell']:<24} {val}  [{x['when']}]")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
