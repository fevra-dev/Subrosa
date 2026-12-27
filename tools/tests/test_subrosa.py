"""Tests for the structured-cell engine (ADR-0004). Stdlib unittest.

Run: python3 -m unittest discover -s tools/tests
`deny_*` tests assert a specific rejection, per ADR-0002 rule 3.
"""
import copy
import json
import datetime as dt
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import subrosa  # noqa: E402

D = dt.date
TODAY = D(2026, 11, 12)
SCHEMA = subrosa.load_schema()
URL = "https://example.test/src"


def record(**over):
    r = {
        "schema": SCHEMA["version"], "id": "xx-test", "title": "Test",
        "instrument": [{"id": "act", "name": "Act", "enacted": D(2020, 1, 1), "in_force": D(2021, 1, 1),
                        "checked": D(2026, 11, 1), "source": URL}],
        "watch": [],
        "cell": [],
    }
    r.update(over)
    return r


def cell(axis, field, value=None, **kw):
    c = {"axis": axis, "field": field, "instrument": "act"}
    if value is not None:
        c["value"] = value
    c.update(kw)
    return c


def errors(rec, today=TODAY):
    return subrosa.validate(rec, SCHEMA, today)[0]


def warnings(rec, today=TODAY):
    return subrosa.validate(rec, SCHEMA, today)[1]


class DerivedState(unittest.TestCase):
    def test_instrument_state_is_a_function_of_dates(self):
        i = {"introduced": D(2026, 6, 15)}
        self.assertEqual(subrosa.instrument_state(i, TODAY), "bill")
        i["enacted"] = D(2026, 7, 17)
        self.assertEqual(subrosa.instrument_state(i, TODAY), "enacted")
        i["in_force"] = D(2028, 7, 17)
        self.assertEqual(subrosa.instrument_state(i, TODAY), "enacted")
        self.assertEqual(subrosa.instrument_state(i, D(2028, 7, 17)), "in-force")
        self.assertEqual(subrosa.instrument_state({"died": D(2025, 1, 6)}, TODAY), "dead")

    def test_cell_goes_live_with_the_clock_and_no_edit(self):
        r = record()
        r["instrument"].append({"id": "amend", "name": "Amendment", "enacted": D(2026, 7, 17),
                                "checked": D(2026, 11, 1), "source": URL})
        r["cell"] = [cell("A9", "child_age", 16, instrument="amend", **{"from": D(2027, 1, 17)})]
        self.assertEqual(errors(r), [])
        self.assertNotIn("A9.child_age", subrosa.view(r, "", D(2027, 1, 16)))
        self.assertEqual(subrosa.view(r, "", D(2027, 1, 17))["A9.child_age"]["value"], 16)

    def test_currency_is_the_oldest_live_check(self):
        r = record(watch=[{"id": "w", "question": "q", "finding": "f", "checked": D(2026, 7, 17), "source": URL}])
        self.assertEqual(subrosa.currency(r, TODAY), D(2026, 7, 17))
        self.assertTrue(any(w.startswith("STALE (118d)") for w in warnings(r)))

    def test_verification_is_derived_from_evidence(self):
        self.assertEqual(subrosa.verification(cell("A9", "child_age")), "not-located")
        self.assertEqual(subrosa.verification(cell("A9", "child_age", 13)), "UNVERIFIED")
        c = cell("A9", "child_age", 13, evidence="secondary", source=URL, checked=TODAY)
        self.assertEqual(subrosa.verification(c), "secondary")
        self.assertEqual(subrosa.verification({**c, "doubt": "old numbering"}), "VERIFY")

    def test_absent_rule_is_located_but_never_folded(self):
        # "No fixed period" is a finding, not a gap: it counts toward depth and stays out of the floor.
        r = record(cell=[cell("A6", "response_days", absent=True, text="without delay",
                              evidence="secondary", source=URL, checked=TODAY)])
        self.assertEqual(errors(r), [])
        self.assertEqual(subrosa.verification(r["cell"][0]), "secondary")
        self.assertNotIn("A6.response_days", subrosa.floor([r], SCHEMA, TODAY)["fields"])
        bad = record(cell=[cell("A6", "response_days", 30, absent=True, text="x")])
        self.assertTrue(any("means the regime has no such rule" in e for e in errors(bad)))

    def test_commencement_date_without_signing_date_is_enacted_not_a_bill(self):
        future = {"id": "x", "in_force": D(2027, 7, 1)}
        self.assertEqual(subrosa.instrument_state(future, TODAY), "enacted")
        self.assertEqual(subrosa.instrument_state(future, D(2027, 7, 1)), "in-force")
        # A bill that states its own commencement date is still a bill.
        self.assertEqual(subrosa.instrument_state({"id": "b", "introduced": D(2026, 1, 1), "in_force": D(2027, 7, 1)}, TODAY), "bill")

    def test_deny_variant_folding_before_its_own_law_is_in_force(self):
        # A state law signed but not yet in force must not inherit the base and fold as if it applied.
        recs = subrosa.load_records()
        us = next(r for r in recs if r["id"] == "us-states")
        self.assertEqual(subrosa.view(us, "ok", D(2026, 11, 13)), {})
        self.assertEqual(subrosa.view(us, "ok", D(2027, 1, 1))["A1.penalty_ceiling"]["value"], "USD 7,500 per violation")
        self.assertNotIn("us-states/ok", subrosa.floor(recs, SCHEMA, D(2026, 11, 13))["regimes"])
        self.assertIn("us-states/ok", subrosa.floor(recs, SCHEMA, D(2027, 1, 1))["regimes"])
        self.assertNotIn("us-states/vt", subrosa.floor(recs, SCHEMA, D(2027, 12, 31))["regimes"])
        rep = subrosa.scope_report(recs, SCHEMA, D(2026, 11, 13), {"us-states/ok"}, set())
        self.assertEqual((rep["regimes_not_yet_in_force"], rep["floor"]), (["us-states/ok"], {}))
        bad = copy.deepcopy(us); bad["variant"][-1]["instrument"] = "nope"
        self.assertTrue(any("does not exist" in e for e in subrosa.validate(bad, SCHEMA, TODAY)[0]))

    def test_deny_variant_inheriting_a_rule_it_says_is_absent(self):
        base = {"axis": "A3", "field": "test_type", "instrument": "act", "value": "necessity",
                "evidence": "primary", "source": URL, "checked": D(2026, 11, 1)}
        gone = {"axis": "A3", "field": "test_type", "scope": "xx", "instrument": "act", "absent": True,
                "text": "No such duty.", "evidence": "primary", "source": URL, "checked": D(2026, 11, 1)}
        rec = record(variant=[{"id": "xx", "name": "X"}], cell=[base, gone])
        self.assertIn("A3.test_type", subrosa.view(rec, "", TODAY))
        self.assertNotIn("A3.test_type", subrosa.view(rec, "xx", TODAY))
        ia = next(r for r in subrosa.load_records() if r["id"] == "us-states")
        self.assertNotIn("A3.test_type", subrosa.view(ia, "ia", TODAY))
        self.assertEqual(subrosa.view(ia, "ia", TODAY)["A6.response_days"]["value"], 90)

    def test_variant_overlays_base(self):
        r = record(variant=[{"id": "qc", "name": "Quebec"}])
        r["cell"] = [cell("A12", "dpia_model", "none"),
                     cell("A12", "dpia_model", "mandatory-triggered", scope="qc")]
        self.assertEqual(errors(r), [])
        self.assertEqual(subrosa.view(r, "", TODAY)["A12.dpia_model"]["value"], "none")
        self.assertEqual(subrosa.view(r, "qc", TODAY)["A12.dpia_model"]["value"], "mandatory-triggered")


class Floor(unittest.TestCase):
    def test_each_join(self):
        f = SCHEMA["fields"]
        self.assertEqual(subrosa.join(f["A8.authority_deadline_hours"], [("a", 720), ("b", 72)]), (72, ["b"]))
        self.assertEqual(subrosa.join(f["A9.child_age"], [("a", 13), ("b", 16)]), (16, ["b"]))
        self.assertEqual(subrosa.join(f["A8.clock_model"], [("a", "promptness-standard"), ("b", "fixed-clock")]),
                         ("fixed-clock", ["b"]))
        self.assertEqual(subrosa.join(f["A0.extraterritorial"], [("a", False), ("b", True)]), (True, ["b"]))
        self.assertEqual(subrosa.join(f["A6.rights"], [("a", ["access"]), ("b", ["erasure"])]),
                         (["access", "erasure"], ["a", "b"]))
        self.assertEqual(subrosa.join(f["A1.authority"], [("a", "x")]), (None, []))

    def deny_proposed_and_pending_cells_in_floor(self):
        r = record()
        r["instrument"] += [
            {"id": "bill", "name": "Bill", "introduced": D(2026, 6, 15), "checked": D(2026, 11, 1), "source": URL},
            {"id": "amend", "name": "Amendment", "enacted": D(2026, 7, 17), "checked": D(2026, 11, 1), "source": URL},
        ]
        r["cell"] = [cell("A9", "child_age", 13),
                     cell("A9", "child_age", 18, instrument="bill"),
                     cell("A9", "child_age", 16, instrument="amend", from_by=D(2028, 7, 17))]
        self.assertEqual(errors(r), [])
        res = subrosa.floor([r], SCHEMA, TODAY)
        self.assertEqual(res["fields"]["A9.child_age"]["floor"], 13)

    test_deny_proposed_and_pending_cells_in_floor = deny_proposed_and_pending_cells_in_floor

    @staticmethod
    def big_incident_regime():
        r = record(id="yy-big")
        r["cell"] = [cell("A8", "authority_deadline_hours", 4, condition="scale"),
                     cell("A8", "threshold", "1 million or more people"),
                     cell("A8", "threshold_kind", "scale")]
        return r

    def deny_size_limited_clock_as_baseline(self):
        # A clock that binds only above 1 million people must not become everyone's floor;
        # it is reported as a conditional tier with the threshold that limits it.
        base = record()
        base["cell"] = [cell("A8", "authority_deadline_hours", 72), cell("A8", "threshold_kind", "risk")]
        big = self.big_incident_regime()
        self.assertEqual(errors(big), [])
        f = subrosa.floor([base, big], SCHEMA, TODAY)["fields"]["A8.authority_deadline_hours"]
        self.assertEqual((f["floor"], f["set_by"]), (72, ["xx-test"]))
        self.assertEqual(f["conditional"], {"floor": 4, "set_by": ["yy-big"],
                                            "when": {"yy-big": "1 million or more people"}})
        self.assertIn("| 72 ?; 4 above a size threshold (yy-big) |", subrosa.floor_page([base, big], SCHEMA, TODAY))

    test_deny_size_limited_clock_as_baseline = deny_size_limited_clock_as_baseline

    def test_no_tier_when_the_conditional_value_is_not_stricter(self):
        base = record()
        base["cell"] = [cell("A8", "authority_deadline_hours", 2)]
        f = subrosa.floor([base, self.big_incident_regime()], SCHEMA, TODAY)["fields"]["A8.authority_deadline_hours"]
        self.assertEqual(f["floor"], 2)
        self.assertNotIn("conditional", f)


def overlay(**over):
    r = record(id="xx-sector", kind="sectoral",
               trigger={"data": ["health"], "where": ["xx"], "text": "PHI x covered entity"})
    r["cell"] = [cell("A8", "authority_deadline_hours", 48), cell("S2", "note", text="spine")]
    r.update(over)
    return r


class Sectoral(unittest.TestCase):
    def base(self):
        return record(cell=[cell("A8", "authority_deadline_hours", 72)])

    def test_overlay_is_silent_until_its_data_class_is_in_play(self):
        recs = [self.base(), overlay()]
        self.assertEqual(errors(recs[1]), [])
        plain = subrosa.floor(recs, SCHEMA, TODAY)
        self.assertEqual(plain["fields"]["A8.authority_deadline_hours"]["floor"], 72)
        self.assertEqual(plain["overlays"], [])
        fired = subrosa.floor(recs, SCHEMA, TODAY, data={"health"})
        self.assertEqual(fired["fields"]["A8.authority_deadline_hours"]["floor"], 48)
        self.assertEqual(fired["fields"]["A8.authority_deadline_hours"]["set_by"], ["xx-sector"])
        self.assertEqual([o["id"] for o in fired["overlays"]], ["xx-sector"])

    def test_deny_overlay_from_another_jurisdiction(self):
        other = overlay(trigger={"data": ["health"], "where": ["zz"], "text": "elsewhere"})
        res = subrosa.floor([self.base(), other], SCHEMA, TODAY, data={"health"})
        self.assertEqual(res["overlays"], [])
        self.assertEqual(res["fields"]["A8.authority_deadline_hours"]["floor"], 72)

    def test_named_overlay_fires_without_a_data_class(self):
        res = subrosa.floor([self.base(), overlay()], SCHEMA, TODAY, overlays={"xx-sector"})
        self.assertEqual([o["id"] for o in res["overlays"]], ["xx-sector"])

    def test_variant_scope_is_a_where_code(self):
        self.assertEqual(subrosa.where_codes("eu-gdpr-uk/uk"), {"eu", "uk"})
        self.assertEqual(subrosa.where_codes("us-ca-ccpa"), {"us"})

    def test_deny_sectoral_without_trigger(self):
        r = overlay()
        del r["trigger"]
        self.assertTrue(any("needs [trigger]" in e for e in errors(r)))

    def test_deny_spine_axis_on_omnibus_record(self):
        r = record(cell=[cell("S2", "note", text="x")])
        self.assertTrue(any("only legal on a sectoral record" in e for e in errors(r)))

    def test_deny_interaction_with_unknown_record(self):
        r = overlay(interaction=[{"kind": "displaces", "other": "no-such-record", "text": "x"}])
        self.assertTrue(any("does not exist" in e for e in errors(r)))

    def test_superseded_cell_closes_when_its_successor_opens(self):
        # us-coppa S5: the PI definition before and after the 2026-04-22 compliance date.
        coppa = next(r for r in subrosa.load_records() if r["id"] == "us-coppa")
        before = subrosa.view(coppa, "", D(2026, 4, 21))["S5.identifiers"]["value"]
        after = subrosa.view(coppa, "", D(2026, 4, 22))["S5.identifiers"]["value"]
        self.assertNotIn("biometric-identifiers", before)
        self.assertIn("biometric-identifiers", after)

    def test_repo_overlays_compose(self):
        recs = subrosa.load_records()
        us = subrosa.floor(recs, SCHEMA, TODAY, {"us-ca-ccpa"}, data={"health"})
        self.assertEqual([o["id"] for o in us["overlays"]], ["us-hipaa"])
        self.assertEqual(us["fields"]["A8.authority_deadline_hours"]["floor"], 1440)
        self.assertEqual(us["fields"]["A11.standard"]["floor"], "prescriptive")
        eu = subrosa.floor(recs, SCHEMA, TODAY, {"eu-gdpr-uk"}, data={"financial", "critical-infrastructure"})
        self.assertEqual(sorted(o["id"] for o in eu["overlays"]), ["eu-dora", "eu-nis2"])
        self.assertEqual(eu["fields"]["A8.authority_deadline_hours"]["floor"], 4)
        self.assertEqual(eu["fields"]["A8.authority_deadline_hours"]["set_by"], ["eu-dora"])
        uk = subrosa.floor(recs, SCHEMA, TODAY, {"eu-gdpr-uk/uk"}, data={"children"})
        self.assertEqual([o["id"] for o in uk["overlays"]], ["uk-osa"])
        self.assertEqual(uk["fields"]["A9.child_age"]["floor"], 18)
        ca = subrosa.floor(recs, SCHEMA, TODAY, {"ca-pipeda-law25"}, data={"health"})
        self.assertEqual([o["id"] for o in ca["overlays"]], ["ca-on-phipa"])
        self.assertEqual(ca["fields"]["A3.test_type"]["floor"], "proportionality+necessity")


class Sweep(unittest.TestCase):
    def test_agenda_surfaces_stale_checks_and_upcoming_commencements(self):
        r = record(watch=[{"id": "w", "question": "q?", "finding": "f", "checked": D(2026, 7, 17), "source": URL}])
        r["instrument"].append({"id": "amend", "name": "Amendment", "enacted": D(2026, 7, 17),
                                "checked": D(2026, 11, 1), "source": URL})
        r["cell"] = [cell("A9", "child_age", 16, instrument="amend", **{"from": D(2027, 1, 17)})]
        ag = subrosa.agenda([r], SCHEMA, TODAY)
        self.assertTrue(any("watch `w` last checked 118d ago" in o["why"] for o in ag["overdue"]))
        self.assertEqual(ag["checks"][0]["id"], "w")  # oldest first
        self.assertTrue(any(u["date"] == D(2027, 1, 17) for u in ag["upcoming"]))

    def test_fresh_record_is_not_overdue(self):
        ag = subrosa.agenda([record()], SCHEMA, TODAY)
        self.assertEqual([o for o in ag["overdue"] if o["record"] == "xx-test"], [])


class Deny(unittest.TestCase):
    """Each asserts one specific rejection."""

    def assertRejected(self, rec, fragment, today=TODAY):
        errs = errors(rec, today)
        self.assertTrue(any(fragment in e for e in errs), f"expected {fragment!r} in {errs}")

    def test_deny_scale_threshold_with_unconditioned_clock(self):
        r = Floor.big_incident_regime()
        del r["cell"][0]["condition"]
        self.assertRejected(r, "must carry condition = 'scale'")

    def test_deny_condition_without_its_threshold(self):
        r = Floor.big_incident_regime()
        r["cell"][2]["value"] = "risk"
        self.assertRejected(r, "needs a threshold_kind = 'scale' cell")
        r["cell"][0]["condition"] = "size"
        self.assertRejected(r, "condition 'size' not in")

    def test_deny_currency_without_evidence(self):
        # The day-one test: a "current as of" claim with no source behind it.
        r = record()
        del r["instrument"][0]["source"]
        self.assertRejected(r, "requires both `source` and `checked`")
        r = record()
        del r["instrument"][0]["checked"]
        self.assertRejected(r, "requires both `source` and `checked`")

    def test_deny_future_dated_check(self):
        r = record()
        r["instrument"][0]["checked"] = D(2026, 12, 1)
        self.assertRejected(r, "is in the future")

    def test_deny_verified_looking_cell_without_source(self):
        r = record(cell=[cell("A9", "child_age", 13, evidence="primary")])
        self.assertRejected(r, "requires both `source` and `checked`")

    def test_deny_unverified_cell_dressed_as_checked(self):
        r = record(cell=[cell("A9", "child_age", 13, checked=TODAY)])
        self.assertRejected(r, "evidence=none must not carry source/checked")

    def test_deny_suite_evidence_that_does_not_resolve(self):
        r = record(cell=[cell("A9", "child_age", 13, evidence="suite", source="skills/nope.md", checked=TODAY)])
        self.assertRejected(r, "needs a repo path that resolves")

    def test_deny_off_enum_value(self):
        # The prose CA record carried `test_type: necessity + non-indiscriminate`, outside the frozen enum.
        r = record(cell=[cell("A3", "test_type", "necessity + non-indiscriminate")])
        self.assertRejected(r, "not in enum")

    def test_deny_bill_with_commencement_date(self):
        r = record()
        r["instrument"].append({"id": "bill", "name": "Bill", "introduced": D(2026, 6, 15),
                                "checked": D(2026, 11, 1), "source": URL})
        r["cell"] = [cell("A9", "child_age", 18, instrument="bill", **{"from": D(2027, 1, 1)})]
        self.assertRejected(r, "instrument is a bill")

    def test_deny_two_values_in_force_at_once(self):
        r = record(cell=[cell("A9", "child_age", 13),
                         cell("A9", "child_age", 16, **{"from": D(2027, 1, 17)})])
        self.assertRejected(r, "overlaps cell #0")
        r["cell"][0]["until"] = D(2027, 1, 17)
        self.assertEqual(errors(r), [])

    def test_deny_undeclared_scope_and_instrument(self):
        self.assertRejected(record(cell=[cell("A9", "child_age", 13, scope="qc")]), "not a declared variant")
        self.assertRejected(record(cell=[cell("A9", "child_age", 13, instrument="ghost")]), "not declared")

    def test_missed_commencement_deadline_is_surfaced(self):
        r = record()
        r["instrument"].append({"id": "amend", "name": "Amendment", "enacted": D(2026, 7, 17),
                                "checked": D(2026, 11, 1), "source": URL})
        r["cell"] = [cell("A9", "child_age", 16, instrument="amend", from_by=D(2028, 7, 17))]
        self.assertEqual(warnings(r), [])
        self.assertTrue(any("passed from_by 2028-07-17" in w for w in warnings(r, D(2028, 7, 18))))


class Repo(unittest.TestCase):
    def test_committed_data_is_valid_and_rendered(self):
        errs, _, recs, schema = subrosa.check_all(dt.date.today())
        self.assertEqual(errs, [])
        self.assertEqual(subrosa.stale_renders(recs, schema), [])

    def test_tier1_fold_reproduces_the_hand_derived_floor(self):
        # regulatory-taxonomy--floor.md, Tier-1 rows, as of the migration date.
        tier1 = {"ca-pipeda-law25", "ca-pipeda-law25/qc", "eu-gdpr-uk", "eu-gdpr-uk/uk", "us-ca-ccpa"}
        f = subrosa.floor(subrosa.load_records(), SCHEMA, TODAY, tier1)["fields"]
        self.assertEqual(f["A8.authority_deadline_hours"]["floor"], 72)
        self.assertEqual(f["A8.authority_deadline_hours"]["set_by"], ["eu-gdpr-uk", "eu-gdpr-uk/uk"])
        self.assertEqual(f["A2.sensitive_consent"]["floor"], "opt-in-explicit")
        self.assertEqual(f["A3.test_type"]["floor"], "proportionality+necessity")
        self.assertEqual(f["A6.response_days"]["floor"], 30)
        self.assertEqual(f["A12.dpia_model"]["floor"], "mandatory-triggered")
        for right in ("de-indexing", "opt-out-of-sale", "limit-sensitive", "restriction", "adm"):
            self.assertIn(right, f["A6.rights"]["floor"])

    def test_deny_proposed_omnibus_clock_in_floor(self):
        # The Digital Omnibus would lengthen the GDPR breach clock; a proposal must not move the floor.
        f = subrosa.floor(subrosa.load_records(), SCHEMA, dt.date(2030, 1, 1), {"eu-gdpr-uk"})["fields"]
        self.assertEqual(f["A8.authority_deadline_hours"]["floor"], 72)

    def test_render_does_not_depend_on_the_clock(self):
        for rec in subrosa.load_records():
            a = subrosa.render(copy.deepcopy(rec), SCHEMA)
            self.assertNotIn(dt.date.today().isoformat() + " (today)", a)
            self.assertEqual(a, subrosa.render(copy.deepcopy(rec), SCHEMA))

    def test_deny_india_phase3_cells_before_commencement(self):
        # DPDP Act duties commence 2027-05-13; until then they are pending and must not fold.
        recs = subrosa.load_records()
        before = subrosa.floor(recs, SCHEMA, D(2026, 11, 13), {"in-dpdpa"})["fields"]
        after = subrosa.floor(recs, SCHEMA, D(2027, 5, 13), {"in-dpdpa"})["fields"]
        self.assertNotIn("A9.child_age", before)
        self.assertNotIn("A8.authority_deadline_hours", before)
        self.assertEqual(after["A8.authority_deadline_hours"]["floor"], 72)
        self.assertEqual(after["A6.response_days"]["floor"], 90)

    def test_floor_page_is_a_pure_function_of_data_and_date(self):
        recs = subrosa.load_records()
        a = subrosa.floor_page(recs, SCHEMA, TODAY)
        self.assertEqual(a, subrosa.floor_page(copy.deepcopy(recs), SCHEMA, TODAY))
        self.assertIn("**Computed as of 2026-11-12**", a)

    def test_floor_page_shows_overlay_hardening(self):
        row = next(l for l in subrosa.floor_page(subrosa.load_records(), SCHEMA, TODAY).splitlines()
                   if l.startswith("| A11.standard"))
        self.assertIn("| principles |", row)
        self.assertIn("| prescriptive |", row)
        self.assertIn("us-hipaa", row)

    def test_deny_hand_edited_floor_page(self):
        recs = subrosa.load_records()
        page = subrosa.FLOOR_PAGE
        keep = page.read_text()
        try:
            self.assertIn("| rank |", keep)
            page.write_text(keep.replace("| rank |", "| none |", 1))
            self.assertIn("floor-computed", subrosa.stale_renders(recs, SCHEMA))
        finally:
            page.write_text(keep)
        self.assertEqual(subrosa.stale_renders(recs, SCHEMA), [])


def _check(schema, node, value, path="$"):
    """A small JSON Schema checker: just the keywords export.schema.json uses."""
    if "$ref" in node:
        node = schema["$defs"][node["$ref"].rsplit("/", 1)[1]]
    errs = []
    if "const" in node and value != node["const"]:
        errs.append(f"{path}: not {node['const']!r}")
    if "enum" in node and value not in node["enum"]:
        errs.append(f"{path}: {value!r} not in enum")
    if "type" in node:
        names = {"object": dict, "array": list, "string": str, "integer": int, "boolean": bool, "null": type(None)}
        want = node["type"] if isinstance(node["type"], list) else [node["type"]]
        ok = any(isinstance(value, names[w]) and not (w == "integer" and isinstance(value, bool)) for w in want)
        if not ok:
            return errs + [f"{path}: expected {want}, got {type(value).__name__}"]
    if isinstance(value, dict):
        errs += [f"{path}: missing {k}" for k in node.get("required", []) if k not in value]
        props, extra = node.get("properties", {}), node.get("additionalProperties", True)
        for k, v in value.items():
            if k in props:
                errs += _check(schema, props[k], v, f"{path}.{k}")
            elif extra is False:
                errs.append(f"{path}: unexpected key {k}")
            elif isinstance(extra, dict):
                errs += _check(schema, extra, v, f"{path}.{k}")
    if isinstance(value, list) and "items" in node:
        for i, v in enumerate(value):
            errs += _check(schema, node["items"], v, f"{path}[{i}]")
    return errs


class Product(unittest.TestCase):
    """provenance, scope and export - the surfaces other tools consume."""
    recs = subrosa.load_records()

    def test_union_provenance_is_its_weakest_member(self):
        a = record(id="aa-one", cell=[{"axis": "A6", "field": "rights", "instrument": "act", "value": ["access"],
                                       "evidence": "primary", "source": URL, "checked": D(2026, 11, 1)}])
        b = record(id="bb-two", cell=[{"axis": "A6", "field": "rights", "instrument": "act", "value": ["access", "erasure"],
                                       "evidence": "secondary", "source": URL, "checked": D(2026, 11, 1)}])
        res = subrosa.floor([a, b], SCHEMA, TODAY)
        p = subrosa.provenance([a, b], SCHEMA, TODAY, res)["A6.rights"]
        self.assertEqual(p["elements"]["access"]["best"], "primary")
        self.assertEqual((p["best"], p["weakest_element"]), ("secondary", "erasure"))

    def test_every_floor_value_rests_on_a_primary_source(self):
        res = subrosa.floor(self.recs, SCHEMA, TODAY)
        prov = subrosa.provenance(self.recs, SCHEMA, TODAY, res)
        weak = sorted(k for k, v in prov.items() if v["best"] != "primary")
        # Reached zero on 2026-11-14. A new entry here is a regression: read the law or drop the value.
        self.assertEqual(weak, [])

    def test_market_code_never_pulls_in_a_variant_by_country(self):
        got, unknown, left, _ = subrosa.resolve_markets(self.recs, {"eu"}, SCHEMA)
        self.assertEqual((got, unknown, left), ({"eu-gdpr-uk"}, [], ["eu-gdpr-uk/uk"]))
        got, _, _, _ = subrosa.resolve_markets(self.recs, {"qc", "us-states/tx"}, SCHEMA)
        self.assertEqual(got, {"ca-pipeda-law25/qc", "us-states/tx"})

    def test_deny_place_confined_overlay_firing_outside_its_place(self):
        # Ontario's health law must not fire for a Quebec-only product, nor Illinois BIPA for California.
        fired = lambda m, d: [o["id"] for o in subrosa.scope_report(self.recs, SCHEMA, TODAY, m, d)["overlays_fired"]]
        self.assertEqual(fired({"qc"}, {"health"}), [])
        self.assertEqual(fired({"ab", "bc"}, {"health"}), [])
        self.assertEqual(fired({"on"}, {"health"}), ["ca-on-phipa"])
        self.assertEqual(fired({"qc", "on"}, {"health"}), ["ca-on-phipa"])
        self.assertEqual(fired({"ca"}, {"health"}), ["ca-on-phipa"])  # the whole country includes Ontario
        self.assertEqual(fired({"us-ca-ccpa"}, {"biometric"}), [])
        self.assertEqual(fired({"il"}, {"biometric"}), ["us-il-bipa"])
        rep = subrosa.scope_report(self.recs, SCHEMA, TODAY, {"qc"}, {"health"})
        self.assertEqual([(o["id"], o["needs_place"]) for o in rep["overlays_dormant"] if o["id"] == "ca-on-phipa"],
                         [("ca-on-phipa", ["on"])])

    def test_place_code_selects_the_regimes_that_govern_it(self):
        got, unknown, _, places = subrosa.resolve_markets(self.recs, {"on"}, SCHEMA)
        self.assertEqual((got, unknown, places), ({"ca-pipeda-law25"}, [], {"on"}))

    def test_floor_api_place_selection(self):
        f = lambda places: [o["id"] for o in subrosa.floor(self.recs, SCHEMA, TODAY, {"ca-pipeda-law25"},
                                                           data={"health"}, places=places)["overlays"]]
        self.assertEqual(f(set()), [])
        self.assertEqual(f({"on"}), ["ca-on-phipa"])
        self.assertEqual(f(None), ["ca-on-phipa"])  # no place selection made: nothing filtered

    def test_deny_overlay_confined_to_an_unknown_or_foreign_place(self):
        base = next(r for r in self.recs if r["id"] == "ca-on-phipa")
        a = copy.deepcopy(base); a["trigger"]["within"] = ["zz"]
        b = copy.deepcopy(base); b["trigger"]["within"] = ["il"]
        self.assertTrue(any("not a place" in e for e in subrosa.validate(a, SCHEMA, TODAY)[0]))
        self.assertTrue(any("not in trigger.where" in e for e in subrosa.validate(b, SCHEMA, TODAY)[0]))

    def test_deny_unknown_market_or_data_class(self):
        with self.assertRaisesRegex(ValueError, "unknown market"):
            subrosa.scope_report(self.recs, SCHEMA, TODAY, {"zz"}, set())
        with self.assertRaisesRegex(ValueError, "unknown data class"):
            subrosa.scope_report(self.recs, SCHEMA, TODAY, {"jp"}, {"helth"})

    def test_scope_fires_overlays_and_lists_dormant_ones(self):
        rep = subrosa.scope_report(self.recs, SCHEMA, TODAY, {"us-ca-ccpa"}, {"health"})
        self.assertEqual([o["id"] for o in rep["overlays_fired"]], ["us-hipaa"])
        self.assertIn("us-coppa", [o["id"] for o in rep["overlays_dormant"]])
        self.assertEqual(rep["floor"]["A11.standard"]["floor"], "prescriptive")
        self.assertIn("Not legal advice", subrosa.scope_text(rep))

    def test_scope_horizon_is_limited_to_selected_regimes(self):
        rep = subrosa.scope_report(self.recs, SCHEMA, TODAY, {"jp"}, set())
        self.assertTrue(rep["horizon"])
        self.assertEqual({x["regime"] for x in rep["horizon"]}, {"jp-appi"})

    def test_export_matches_its_schema_and_is_deterministic(self):
        import json
        doc = subrosa.export_doc(self.recs, SCHEMA, TODAY)
        text = json.dumps(doc, sort_keys=True)
        self.assertEqual(text, json.dumps(subrosa.export_doc(subrosa.load_records(), SCHEMA, TODAY), sort_keys=True))
        schema = json.loads((subrosa.ROOT / "taxonomy" / "export.schema.json").read_text())
        self.assertEqual(_check(schema, schema, json.loads(text)), [])
        self.assertEqual(len(doc["records"]), len(self.recs))

    def test_deny_export_that_breaks_the_schema(self):
        import json
        doc = json.loads(json.dumps(subrosa.export_doc(self.recs, SCHEMA, TODAY)))
        doc["records"][0]["cells"][0]["state"] = "live"
        del doc["floor"]["provenance"]
        schema = json.loads((subrosa.ROOT / "taxonomy" / "export.schema.json").read_text())
        errs = _check(schema, schema, doc)
        self.assertTrue(any("not in enum" in e for e in errs) and any("missing provenance" in e for e in errs))


class Register(unittest.TestCase):
    """Typed conflicts, crate links, diff."""
    recs = subrosa.load_records()
    doc = subrosa.load_conflicts()
    crates = subrosa.load_crates()

    def test_new_record_joins_a_conflict_by_its_cells(self):
        new = record(id="zz-new", cell=[{"axis": "A6", "field": "rights", "instrument": "act", "value": ["erasure"],
                                         "evidence": "primary", "source": URL, "checked": D(2026, 11, 1)}])
        c1 = next(c for c in subrosa.conflict_view(self.doc, self.recs + [new], SCHEMA, TODAY) if c["id"] == "C1")
        self.assertIn("zz-new", c1["sides"][0]["parties"])
        before = next(c for c in subrosa.conflict_view(self.doc, self.recs, SCHEMA, TODAY) if c["id"] == "C1")
        self.assertNotIn("zz-new", before["sides"][0]["parties"])

    def test_pending_cells_do_not_make_a_party(self):
        # India's erasure right is enacted but not in force until 2027-05-13.
        c1 = lambda d: next(c for c in subrosa.conflict_view(self.doc, self.recs, SCHEMA, d) if c["id"] == "C1")
        self.assertNotIn("in-dpdpa", c1(D(2026, 11, 13))["sides"][0]["parties"])
        self.assertIn("in-dpdpa", c1(D(2027, 5, 13))["sides"][0]["parties"])

    def test_gated_conflict_needs_its_data_class(self):
        cv = subrosa.conflict_view(self.doc, self.recs, SCHEMA, TODAY)
        ids = lambda data: {c["id"] for c in subrosa.applicable_conflicts(cv, {"eu-gdpr-uk"}, data)}
        self.assertNotIn("C8", ids(set()))
        self.assertIn("C8", ids({"financial"}))
        self.assertNotIn("C5", ids({"children"}))  # no age-assurance overlay selected
        self.assertIn("C5", {c["id"] for c in subrosa.applicable_conflicts(cv, {"eu-gdpr-uk", "uk-osa"}, {"children"})})

    def test_deny_conflict_naming_a_regime_that_does_not_exist(self):
        bad = copy.deepcopy(self.doc)
        bad["conflict"][0]["side"][0]["named"] = [{"regime": "xx-nowhere"}]
        bad["conflict"][1]["side"][1]["match"] = [{"field": "A7.deletion_duty", "eq": "x", "has": "y"}]
        errs = subrosa.validate_conflicts(bad, self.recs, SCHEMA, self.crates)
        self.assertTrue(any("xx-nowhere" in e for e in errs) and any("exactly one of" in e for e in errs))

    def test_deny_crate_without_a_declared_claim_or_system_duty(self):
        errs = subrosa.validate_crates({"subrosa-x": {}, "subrosa-y": {"denies": "d", "serves": [
            {"axis": "A7", "principle": "P4", "claim": "c"}]}}, SCHEMA)
        self.assertTrue(any("subrosa-x" in e and "serves" in e for e in errs))
        self.assertTrue(any("subrosa-y" in e and "system_must" in e for e in errs))

    def test_deny_crate_and_register_disagreeing(self):
        crates = copy.deepcopy(self.crates)
        crates["subrosa-aggregate"]["conflicts"] = ["C1"]
        errs = subrosa.validate_conflicts(self.doc, self.recs, SCHEMA, crates)
        self.assertTrue(any("subrosa-aggregate" in e and "disagree" in e for e in errs))

    def test_conflicts_page_keeps_every_prose_part(self):
        page = subrosa.conflicts_page(self.doc, self.recs, SCHEMA, TODAY)
        for c in self.doc["conflict"]:
            for pt in c["part"]:
                self.assertIn(pt["label"], page)
                self.assertIn(pt["text"].split("\n")[0][:80], page)

    def test_diff_shows_india_commencing(self):
        rep = subrosa.diff_report(self.recs, SCHEMA, D(2026, 11, 13), D(2027, 5, 13), {"in-dpdpa"})
        self.assertIn({"record": "in-dpdpa", "instrument": "phase3", "from": "enacted", "to": "in-force"}, rep["instruments"])
        moved = {x["field"]: (x["from"], x["to"]) for x in rep["floor"]}
        self.assertEqual(moved["A8.authority_deadline_hours"], (None, 72))
        self.assertTrue(all(x["from"] == "pending" and x["to"] == "in-force" for x in rep["cells"]))

    def test_diff_of_a_date_with_itself_is_empty(self):
        rep = subrosa.diff_report(self.recs, SCHEMA, TODAY, TODAY)
        self.assertEqual((rep["floor"], rep["instruments"], rep["cells"]), ([], [], []))


class Contributor(unittest.TestCase):
    def _scaffold(self, **kw):
        import tomllib
        text = subrosa.scaffold(SCHEMA, kw.pop("rid", "nz-privacy-act"), "New Zealand - Privacy Act", "Privacy Act 2020",
                                URL, TODAY, **kw)
        return tomllib.loads(text)

    def test_scaffold_lists_every_required_field_and_is_not_yet_a_record(self):
        rec = self._scaffold(in_force=D(2020, 12, 1))
        have = {f'{c["axis"]}.{c["field"]}' for c in rec["cell"]}
        self.assertEqual(have, {k for k, sp in SCHEMA["fields"].items() if sp.get("required")})
        errs, _ = subrosa.validate(rec, SCHEMA, TODAY)
        self.assertEqual([e for e in errs if "TODO" not in e], [])
        self.assertTrue(any("TODO placeholder" in e for e in errs))
        self.assertEqual(subrosa.depth(rec, SCHEMA, TODAY)[1], 0)

    def test_filled_scaffold_validates(self):
        rec = self._scaffold(in_force=D(2020, 12, 1))
        rec["summary"] = "A principles-based act."
        self.assertEqual(subrosa.validate(rec, SCHEMA, TODAY)[0], [])

    def test_sectoral_scaffold_carries_a_trigger(self):
        rec = self._scaffold(rid="us-vppa", sectoral=True, data=["online-service"], in_force=D(1988, 11, 5))
        self.assertEqual((rec["kind"], rec["trigger"]["where"], rec["trigger"]["data"]), ("sectoral", ["us"], ["online-service"]))

    def test_deny_bad_scaffold_inputs(self):
        for kw, msg in ((dict(rid="NZ_act"), "must look like"), (dict(sectoral=True), "needs --data"),
                        (dict(sectoral=True, data=["helth"]), "unknown data class")):
            with self.assertRaisesRegex(ValueError, msg):
                self._scaffold(**kw)
        with self.assertRaisesRegex(ValueError, "must be the URL"):
            subrosa.scaffold(SCHEMA, "nz-x", "t", "i", "a book", TODAY)


class Map(unittest.TestCase):
    """The map: every general law has a place, every place is drawn, every answer is ordered."""

    def test_shipped_places_and_order_pass(self):
        self.assertEqual(subrosa.validate_places(subrosa.load_places(), subrosa.load_map(), subrosa.load_records()), [])
        self.assertEqual(subrosa.validate_questions(subrosa.load_questions(), subrosa.load_records(), SCHEMA, TODAY), [])

    def test_deny_undrawn_code_missing_place_and_sectoral_law(self):
        places = copy.deepcopy(subrosa.load_places())
        places["regions"]["jp-appi"] = ["XXX"]
        del places["regions"]["ng-ndpa"]
        places["regions"]["us-hipaa"] = ["USA"]
        errs = " | ".join(subrosa.validate_places(places, subrosa.load_map(), subrosa.load_records()))
        self.assertIn("'XXX', which taxonomy/geo/map.json does not draw", errs)
        self.assertIn("ng-ndpa has no place on the map", errs)
        self.assertIn("'us-hipaa', which is not a general law", errs)

    def test_sectoral_laws_are_placed_by_group(self):
        places = copy.deepcopy(subrosa.load_places())
        places["also"]["jp-appi"] = ["JPN"]
        places["also"]["us-hipaa"] = ["@MARS"]
        errs = " | ".join(subrosa.validate_places(places, subrosa.load_map(), subrosa.load_records()))
        self.assertIn("'jp-appi', which is not a sectoral law", errs)
        self.assertIn("unknown group '@MARS'", errs)
        shapes = set(subrosa.load_map()["world"]["shapes"])
        us = subrosa.expand_places(["@US"], {}, shapes)
        self.assertIn("US-TX", us)
        self.assertFalse(any(c.startswith("CA-") for c in us))
        self.assertEqual(subrosa.expand_places(["@EU"], {"eu-gdpr-uk": ["FRA"]}, shapes), ["FRA"])

    def test_deny_answer_the_order_does_not_place(self):
        doc = copy.deepcopy(subrosa.load_questions())
        child = next(q for q in doc["question"] if q["id"] == "child")
        child["deeper"].remove("16")
        doc["question"][0]["deeper"] = ["false", "true", "maybe"]
        errs = " | ".join(subrosa.validate_questions(doc, subrosa.load_records(), SCHEMA, TODAY))
        self.assertIn("eu-gdpr-uk answers '16', which `deeper` does not place", errs)
        self.assertIn("`deeper` lists 'maybe'", errs)

    def test_tokens_follow_the_page(self):
        q = {"field": "A8.authority_deadline_hours", "fallback": "A8.clock_model"}
        toks = subrosa.answer_tokens(subrosa.load_records(), q, TODAY)
        self.assertEqual(toks["eu-gdpr-uk"], "72")
        self.assertEqual(subrosa._token(True), "true")
        self.assertEqual(subrosa._token(72.0), "72")

    def test_only_the_questions_page_carries_the_map(self):
        pages = subrosa.site_pages(subrosa.load_records(), SCHEMA, TODAY)
        def data(page):
            raw = page.split('<script type="application/json" id="data">', 1)[1].split("</script>", 1)[0]
            return json.loads(raw)
        idx, ref = data(pages["index.html"]), data(pages["reference.html"])
        self.assertIn("map", idx)
        self.assertNotIn("map", ref)
        self.assertIn("US-TX", idx["map"]["us"]["shapes"])
        self.assertIn("CA-QC", idx["map"]["ca"]["shapes"])
        self.assertIn("sg-pdpa", idx["map"]["dots"])

    def test_projection(self):
        import mapdata
        self.assertEqual(mapdata.equal_earth(0, 0), (0.0, -0.0))
        x1, y1 = mapdata.equal_earth(100, 40)
        x2, y2 = mapdata.equal_earth(-100, -40)
        self.assertAlmostEqual(x1, -x2)
        self.assertAlmostEqual(y1, -y2)
        line = [(0, 0), (1, 0.01), (2, 0), (3, 5), (4, 0)]
        self.assertEqual(mapdata._simplify(line, 0.5), [(0, 0), (2, 0), (3, 5), (4, 0)])


class Site(unittest.TestCase):
    """The browsing site: self-contained pages, no network loads, script-safe data, stable output."""

    def pages(self, recs=None):
        recs = recs if recs is not None else subrosa.load_records()
        return subrosa.site_pages(recs, SCHEMA, TODAY)

    def test_pages_are_self_contained(self):
        pages = self.pages()
        self.assertEqual(set(pages), {"index.html", "reference.html"})
        for name, page in pages.items():
            with self.subTest(page=name):
                self.assertTrue(page.startswith("<!DOCTYPE html>"))
                self.assertNotIn(subrosa.SITE_SLOT, page)
                self.assertNotIn("__AS_OF__", page)
                self.assertIn("connect-src 'none'", page)
                for bad in ("<script src", "<link", "<iframe", "<img", "@import", "url(http"):
                    self.assertNotIn(bad, page)

    def test_data_round_trips_and_cannot_close_the_script(self):
        recs = subrosa.load_records()
        cell = next(c for r in recs for c in r.get("cell", []) if c.get("text"))
        cell["text"] = "breaks out </script><script>alert(1)</script> <!-- here"
        for name, page in self.pages(recs).items():
            with self.subTest(page=name):
                self.assertEqual(page.count("</script>"), 2)  # the data block and the app script, nothing else
                tag = '<script type="application/json" id="data">'
                start = page.index(tag) + len(tag)
                doc = json.loads(page[start:page.index("</script>", start)])
                self.assertIn(cell["text"], [c.get("text") for r in doc["records"] for c in r["cells"]])
                self.assertEqual(set(doc["axes"]), set(SCHEMA["axis"]))
                self.assertTrue(doc["questions"]["question"])

    def test_pages_are_deterministic(self):
        self.assertEqual(self.pages(), self.pages())

    def test_reader_tools_are_wired(self):
        page = self.pages()["index.html"]
        for needle in ('id="find"', 'role="combobox"', 'href="#vs"', 'href="#glossary"', 'id="csvall"',
                       'h.startsWith("b-")', 'h.startsWith("vs-")', 'h.startsWith("qa-")', "@media print",
                       'tabindex="0" role="group" data-layer', 'class="sr mapsay" aria-live="polite"'):
            with self.subTest(needle=needle):
                self.assertIn(needle, page)

    def test_csv_cells_cannot_become_formulas(self):
        import shutil, subprocess
        node = shutil.which("node")
        if not node:
            self.skipTest("node not installed")
        src = (Path(subrosa.__file__).parent / "site.html").read_text(encoding="utf-8")
        start = src.index("const csvCell = v => {")
        fn = src[start:src.index("};", start) + 2]
        cases = ["=1+1", "+SUM(A1)", "-2", "@cmd", "\tx", "plain", 'say "hi", ok', ["a", "b"], None]
        out = subprocess.run([node, "-e", fn + "\nconsole.log(JSON.stringify(" + json.dumps(cases) + ".map(csvCell)))"],
                             capture_output=True, text=True, check=True).stdout
        self.assertEqual(json.loads(out), ["'=1+1", "'+SUM(A1)", "'-2", "'@cmd", "'\tx", "plain", '"say ""hi"", ok"', "a; b", ""])


class Native(unittest.TestCase):
    """Original-language excerpts: the operative words, in a known language, with an official source."""

    def test_shipped_excerpts_pass_and_reach_the_export(self):
        recs = subrosa.load_records()
        errs = [e for r in recs for i, c in enumerate(r.get("cell", [])) for e in subrosa.native_errors(f"{r['id']} #{i}", c)]
        self.assertEqual(errs, [])
        doc = subrosa.export_doc(recs, SCHEMA, TODAY)
        langs = {c["native"]["lang"] for r in doc["records"] for c in r["cells"] if "native" in c}
        self.assertTrue({"ja", "th", "de", "fr"} <= langs, langs)

    def test_deny_bad_excerpts(self):
        base = {"axis": "A8", "field": "clock_model", "value": "fixed-clock"}
        ok = {"lang": "ja", "text": "報告しなければならない。", "cite": "第二十六条第一項", "source": "https://example.go.jp/x"}
        self.assertEqual(subrosa.native_errors("w", {**base, "native": ok}), [])
        self.assertEqual(subrosa.native_errors("w", {"axis": "A6", "field": "response_days", "absent": True, "native": ok}), [])
        bad = " | ".join(subrosa.native_errors("w", {**base, "native": {**ok, "lang": "xx", "source": "file:///x", "extra": 1}}))
        self.assertIn("native.lang 'xx'", bad)
        self.assertIn("http(s) URL", bad)
        self.assertIn("unknown keys", bad)
        long = subrosa.native_errors("w", {**base, "native": {**ok, "text": "あ" * 500}})
        self.assertTrue(any("operative words only" in e for e in long), long)
        none = subrosa.native_errors("w", {"axis": "A8", "field": "clock_model", "native": ok})
        self.assertTrue(any("must hold a reading" in e for e in none), none)


class Questions(unittest.TestCase):
    """Plain questions: their fields exist, and a summary cannot state a number the readings lack."""

    def test_shipped_questions_pass(self):
        self.assertEqual(subrosa.validate_questions(subrosa.load_questions(), subrosa.load_records(), SCHEMA, TODAY), [])

    def deny_summary_number_not_in_the_data(self):
        doc = copy.deepcopy(subrosa.load_questions())
        q = next(x for x in doc["question"] if x["field"] == "A8.authority_deadline_hours")
        q["summary"] = "Usually within 48 hours."
        errs = subrosa.validate_questions(doc, subrosa.load_records(), SCHEMA, TODAY)
        self.assertTrue(any("'48 hours'" in e for e in errs), errs)

    test_deny_summary_number_not_in_the_data = deny_summary_number_not_in_the_data

    def test_hours_may_be_written_as_days(self):
        self.assertEqual(subrosa.summary_numbers_ok("full report within 30 days", [720], "A8.authority_deadline_hours"), [])
        self.assertEqual(subrosa.summary_numbers_ok("10% of sales", ["up to 10% (KRW 5bn)"], "A1.penalty_ceiling"), [])

    def test_deny_unknown_field_label_and_regime(self):
        doc = copy.deepcopy(subrosa.load_questions())
        doc["question"][0]["field"] = "A8.nope"
        doc["question"][1]["labels"] = {"maybe": "perhaps"}
        doc["names"]["xx-nowhere"] = "Nowhere"
        errs = " | ".join(subrosa.validate_questions(doc, subrosa.load_records(), SCHEMA, TODAY))
        self.assertIn("'A8.nope' not in schema", errs)
        self.assertIn("label for 'maybe'", errs)
        self.assertIn("unknown regime 'xx-nowhere'", errs)


class FeedTests(unittest.TestCase):
    def test_feed_is_well_formed_and_graded(self):
        import xml.etree.ElementTree as ET
        today = dt.date.today()  # the committed corpus is checked as of now, like `check`; a pinned past date rejects every fresh `checked`
        errs, _, recs, _ = subrosa.check_all(today)
        self.assertEqual(errs, [])
        ents = subrosa.feed_entries(recs, subrosa.load_changes(), today)
        self.assertTrue(ents)
        self.assertEqual(ents, sorted(ents, key=lambda e: (e["date"], e["id"]), reverse=True))
        ns = {"a": "http://www.w3.org/2005/Atom"}
        root = ET.fromstring(subrosa.feed_atom(ents, today))
        self.assertEqual(len(root.findall("a:entry", ns)), len(ents))
        for e in root.findall("a:entry", ns):
            self.assertIn("[Evidence: ", e.find("a:summary", ns).text)
        doc = json.loads(subrosa.feed_json(ents, today))
        self.assertEqual(len({i["id"] for i in doc["items"]}), len(ents))
        self.assertTrue(all(i["_subrosa"]["evidence"] in ("primary", "secondary", "suite") for i in doc["items"]))
        earlier = subrosa.feed_entries(recs, subrosa.load_changes(), dt.date(2026, 11, 14))
        self.assertFalse(any(e["date"] > dt.date(2026, 11, 14) for e in earlier))

    def test_feeds_name_their_own_url_and_the_site(self):
        # Readers need the feed's own URL to resubscribe and dedupe, and "home" is the site.
        import xml.etree.ElementTree as ET
        today = dt.date.today()  # the committed corpus is checked as of now, like `check`; a pinned past date rejects every fresh `checked`
        _, _, recs, _ = subrosa.check_all(today)
        ents = subrosa.feed_entries(recs, subrosa.load_changes(), today)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        links = {l.get("rel"): l.get("href") for l in ET.fromstring(subrosa.feed_atom(ents, today)).findall("a:link", ns)}
        self.assertEqual(links.get("self"), "https://fevra-dev.github.io/Subrosa/feed.xml")
        self.assertEqual(links.get("alternate"), "https://fevra-dev.github.io/Subrosa/")
        doc = json.loads(subrosa.feed_json(ents, today))
        self.assertEqual(doc["feed_url"], "https://fevra-dev.github.io/Subrosa/feed.json")
        self.assertEqual(doc["home_page_url"], "https://fevra-dev.github.io/Subrosa/")

    def test_bad_change_entries_are_refused(self):
        today = dt.date.today()  # the committed corpus is checked as of now, like `check`; a pinned past date rejects every fresh `checked`
        _, _, recs, _ = subrosa.check_all(today)
        bad = {"change": [{"id": "x", "date": dt.date(2027, 1, 1), "regime": "nowhere", "kind": "rumour",
                           "title": "t", "summary": "s", "evidence": "VERIFY", "checked": dt.date(2026, 1, 1), "source": "ftp://x"}]}
        msgs = " ".join(subrosa.validate_changes(bad, recs, today))
        for frag in ("unknown regime", "kind must be", "evidence must be", "checked is before", "http(s)"):
            self.assertIn(frag, msgs)



class BreachClock(unittest.TestCase):
    """ADR-0012: `subrosa.py breach`. A date is never later than the law's; no number is invented."""

    TZ = __import__("zoneinfo").ZoneInfo("America/Toronto")

    def at(self, *a):
        return dt.datetime(*a, tzinfo=self.TZ)

    def report(self, recs, markets, when, data=(), overlays=(), today=TODAY):
        return subrosa.breach_report(recs, SCHEMA, today, set(markets), set(data), set(overlays), when)

    def synthetic(self, *cells):
        return record(id="xx-test", cell=list(cells))

    def test_due_at_takes_wall_clock_across_daylight_saving(self):
        # 60 days from 09:00 EST lands at 09:00 EDT; 1,440 elapsed hours would say 10:00 EDT.
        due = subrosa.due_at(self.at(2027, 3, 1, 9), 1440)
        self.assertEqual(due, dt.datetime(2027, 4, 30, 13, tzinfo=dt.timezone.utc))

    def test_due_at_uses_elapsed_hours_for_a_part_day(self):
        due = subrosa.due_at(self.at(2026, 12, 13, 9), 4)
        self.assertEqual(due, dt.datetime(2026, 12, 13, 18, tzinfo=dt.timezone.utc))

    def test_deny_discovery_time_without_a_zone(self):
        with self.assertRaisesRegex(ValueError, "no zone"):
            self.report(subrosa.load_records(), {"eu"}, dt.datetime(2026, 12, 13, 9))

    def test_deny_date_from_a_promptness_standard(self):
        rec = self.synthetic(cell("A8", "clock_model", "promptness-standard", evidence="primary",
                                  source=URL, checked=D(2026, 11, 1), text="as soon as feasible"))
        rows = self.report([rec], {"xx"}, self.at(2026, 12, 13, 9))["rows"]
        self.assertEqual([r["kind"] for r in rows], ["promptness"])
        self.assertNotIn("due_utc", rows[0])

    def test_deny_no_cell_read_as_no_duty(self):
        rows = self.report([self.synthetic()], {"xx"}, self.at(2026, 12, 13, 9))["rows"]
        self.assertEqual(rows[0]["kind"], "not-recorded")

    def test_conditional_clock_carries_its_threshold_and_sorts_by_date(self):
        recs = subrosa.load_records()
        rows = self.report(recs, {"us"}, self.at(2026, 12, 13, 9), data={"health", "financial"})["rows"]
        dated = [r for r in rows if "due_utc" in r and r["audience"] == "authority"]
        self.assertEqual([r["regime"] for r in dated], ["us-glba", "us-hipaa"])
        self.assertEqual(dated[0]["kind"], "conditional")
        self.assertIn("500", dated[0]["only_if"])

    def test_deny_unflagged_verify_cell(self):
        rows = self.report(subrosa.load_records(), {"br"}, self.at(2026, 12, 13, 9))["rows"]
        lgpd = next(r for r in rows if r["regime"] == "br-lgpd")
        self.assertEqual(lgpd["grade"], "VERIFY")
        self.assertTrue(lgpd["flagged"])
        self.assertTrue(json.loads(json.dumps(subrosa._plain(lgpd)))["flagged"])

    def test_law_is_read_as_of_the_discovery_date(self):
        recs = subrosa.load_records()
        before = self.report(recs, {"in-dpdpa"}, self.at(2026, 12, 13, 9))
        after = self.report(recs, {"in-dpdpa"}, self.at(2027, 6, 1, 9))
        self.assertFalse([r for r in before["rows"] if "due_utc" in r])
        self.assertEqual([r["hours"] for r in after["rows"] if "due_utc" in r], [72])

    def test_split_regime_points_to_its_variants(self):
        rows = self.report(subrosa.load_records(), {"ca"}, self.at(2026, 12, 13, 9))["rows"]
        split = next(r for r in rows if r["regime"] == "ca-ab-bc-pipa")
        self.assertEqual(split["per_variant"], ["ab", "bc"])

    def test_deny_stale_record_without_override(self):
        import contextlib
        import io
        argv = ["breach", "--discovered", "2026-12-13T09:00-05:00", "--markets", "jp", "--as-of", "2027-12-01"]
        with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(subrosa.main(argv), 3)
            self.assertEqual(subrosa.main(argv + ["--allow-stale"]), 0)

    def stage(self, value, stage="notification", audience="authority", after="trigger", **kw):
        return cell("A8", "stage", value, stage=stage, audience=audience, after=after, evidence="primary",
                    source=URL, checked=D(2026, 11, 1), **kw)

    def test_deny_stage_chain_that_does_not_reach_the_trigger(self):
        rec = self.synthetic(self.stage(360, after="individuals:notification"))
        self.assertTrue(any("does not lead back to the trigger" in e for e in errors(rec)))

    def test_deny_authority_clock_that_is_not_one_of_its_stages(self):
        rec = self.synthetic(self.stage(24, stage="early-warning"),
                             cell("A8", "authority_deadline_hours", 72, evidence="primary", source=URL,
                                  checked=D(2026, 11, 1)))
        self.assertTrue(any("is not one of this regime's authority stages" in e for e in errors(rec)))
        ok = self.synthetic(self.stage(24, stage="early-warning"), self.stage(72),
                            cell("A8", "authority_deadline_hours", 72, evidence="primary", source=URL,
                                 checked=D(2026, 11, 1)))
        self.assertEqual(errors(ok), [])

    def test_deny_unknown_stage_or_audience(self):
        rec = self.synthetic(self.stage(24, stage="sometime", audience="press"))
        msgs = " ".join(errors(rec))
        self.assertIn("stage 'sometime'", msgs)
        self.assertIn("audience 'press'", msgs)

    def test_chained_stage_counts_from_the_earlier_notice(self):
        # California: individuals within 30 days; the AG within 15 days of that notice -> day 45 at the latest.
        rows = self.report(subrosa.load_records(), {"us-ca"}, self.at(2026, 12, 13, 9))["rows"]
        ag = next(r for r in rows if r["regime"] == "us-breach/ca" and r["audience"] == "authority")
        self.assertTrue(ag["chained"])
        self.assertEqual(ag["due_local"][:10], "2027-01-27")

    def test_constructive_discovery_is_flagged_on_every_row(self):
        rows = self.report(subrosa.load_records(), {"us"}, self.at(2026, 12, 13, 9), data={"health"})["rows"]
        hipaa = [r for r in rows if r["regime"] == "us-hipaa" and "due_utc" in r]
        self.assertEqual({r["audience"] for r in hipaa}, {"authority", "individuals", "media", "controller"})
        self.assertTrue(all("BEFORE" in r["start_note"] for r in hipaa))

    def test_appi_preliminary_report_comes_first(self):
        rows = self.report(subrosa.load_records(), {"jp"}, self.at(2026, 12, 13, 9))["rows"]
        jp = [(r["stage"], r["hours"]) for r in rows if r["regime"] == "jp-appi" and "due_utc" in r]
        self.assertEqual(jp, [("preliminary", 72), ("notification", 720)])

    def test_deny_country_code_selecting_a_same_letter_state(self):
        recs = subrosa.load_records()
        ca, *_ = subrosa.resolve_markets(recs, {"ca"}, SCHEMA)
        self.assertFalse({"us-breach/ca"} & ca)
        india, *_ = subrosa.resolve_markets(recs, {"in"}, SCHEMA)
        self.assertFalse({"us-breach/in", "us-states/in"} & india)
        states, *_ = subrosa.resolve_markets(recs, {"us-ca", "us-in", "tx"}, SCHEMA)
        self.assertTrue({"us-breach/ca", "us-breach/in", "us-states/in", "us-breach/tx", "us-states/tx"} <= states)

    def test_deny_a_chained_deadline_later_than_the_local_calendar(self):
        # California's AG: 30 days, then 15 more. Checked on every start date in a year, so that each
        # daylight-saving change falls inside each of the two steps.
        recs = [r for r in subrosa.load_records() if r["id"] == "us-breach"]
        for day in range(365):
            start = self.at(2026, 6, 1, 9) + dt.timedelta(days=day)
            ag = next(r for r in self.report(recs, {"us-ca"}, start)["rows"]
                      if r["regime"] == "us-breach/ca" and r.get("chained"))
            due, calendar = dt.datetime.fromisoformat(ag["due_utc"]), (start + dt.timedelta(days=45))
            self.assertLessEqual(due, calendar.astimezone(dt.timezone.utc), start)
            if start.utcoffset() == calendar.utcoffset() and day < 90:  # no change of clocks on the way
                self.assertEqual(due, calendar.astimezone(dt.timezone.utc), start)

    def test_deny_an_offset_giving_a_later_date_than_the_zone(self):
        import zoneinfo
        for day in range(365):
            zoned = self.at(2026, 6, 1, 9) + dt.timedelta(days=day)
            best = subrosa.due_at(zoned, 1440)
            for tz in (dt.timezone(zoned.utcoffset()), dt.timezone.utc, zoneinfo.ZoneInfo("UTC"),
                       zoneinfo.ZoneInfo("Etc/GMT+5")):
                self.assertLessEqual(subrosa.due_at(zoned.astimezone(tz), 1440), best, (zoned, tz))

    def test_an_offset_says_why_its_dates_are_early(self):
        recs = subrosa.load_records()
        start = self.at(2026, 12, 13, 9)
        offset = self.report(recs, {"eu"}, start.astimezone(dt.timezone.utc))
        self.assertIn("--tz", subrosa.breach_text(offset).split("==")[0])
        self.assertIsNone(self.report(recs, {"eu"}, start)["zone_note"])

    def test_deny_unknown_overlay(self):
        recs = subrosa.load_records()
        for wrong in ("us-hippa", "eu-gdpr-uk"):  # a typo, and a record that is not an overlay
            with self.assertRaisesRegex(ValueError, f"unknown overlay.*{wrong}.*us-hipaa"):
                self.report(recs, {"us"}, self.at(2026, 12, 13, 9), overlays={wrong})

    def test_deny_unknown_overlay_in_the_floor_command(self):
        import contextlib
        import io
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(subrosa.main(["floor", "--overlays", "us-hippa"]), 2)
        self.assertIn("us-hippa", err.getvalue())

    def test_deny_overlays_left_out_in_silence(self):
        recs = subrosa.load_records()
        rep = self.report(recs, {"us", "eu"}, self.at(2026, 12, 13, 9))
        named = {o["id"] for o in rep["overlays_not_included"]}
        self.assertTrue({"us-hipaa", "us-glba", "eu-nis2", "eu-dora"} <= named)
        self.assertNotIn("uk-osa", named)
        top = subrosa.breach_text(rep).split("==")[0]
        self.assertIn("NOT INCLUDED", top)
        self.assertIn("us-hipaa (health)", top)
        rep = self.report(recs, {"us"}, self.at(2026, 12, 13, 9), data={"health"})
        named = {o["id"] for o in rep["overlays_not_included"]}
        self.assertIn("us-glba", named)
        self.assertNotIn("us-hipaa", named)

    def test_deny_a_conditional_clock_hiding_the_duty_below_its_threshold(self):
        rows = self.report(subrosa.load_records(), {"cn"}, self.at(2026, 12, 13, 9))["rows"]
        cn = {r["kind"]: r for r in rows if r["regime"] == "cn-pipl"}
        self.assertEqual(set(cn), {"conditional", "promptness"})
        self.assertIn("immediately", cn["promptness"]["text"])

    def test_deny_a_dated_row_with_no_word_on_what_starts_it(self):
        recs = subrosa.load_records()
        overlays = {r["id"] for r in recs if subrosa.is_sectoral(r)}
        rows = self.report(recs, subrosa.market_codes(recs, SCHEMA), self.at(2026, 12, 13, 9), overlays=overlays)["rows"]
        dated = [r for r in rows if "due_utc" in r]
        self.assertGreater(len(dated), 40)
        unknown = {(r["regime"], r["audience"]) for r in dated if not r["clock_start"]}
        self.assertEqual(unknown, {(rg, "authority") for rg in ("cn-pipl", "us-breach/al", "us-breach/ar", "us-breach/co")})
        for r in dated:
            if (r["regime"], r["audience"]) in unknown:
                self.assertIn("BEFORE", r["start_note"])

    def test_nis2_and_dora_show_every_report_they_require(self):
        rows = self.report(subrosa.load_records(), {"eu"}, self.at(2026, 12, 13, 9),
                           overlays={"eu-nis2", "eu-dora"})["rows"]
        shown = {rg: [r["stage"] for r in rows if r["regime"] == rg and "due_utc" in r] for rg in ("eu-nis2", "eu-dora")}
        self.assertEqual(shown, {"eu-nis2": ["early-warning", "notification", "final"],
                                 "eu-dora": ["notification", "intermediate", "final"]})

    def test_deny_an_exported_stage_without_its_name(self):
        doc = subrosa.export_doc(subrosa.load_records(), SCHEMA, TODAY)
        stages = [c for r in doc["records"] for c in r["cells"] if c["field"] == "stage"]
        self.assertGreater(len(stages), 30)
        for c in stages:
            self.assertTrue({"stage", "audience", "after"} <= set(c), c["regime"])
        self.assertEqual(doc["format_version"], "1.3")

    def test_deny_a_date_later_than_the_regulators_own_calendar(self):
        # The reader's clocks and the regulator's change on different dates, or only one changes.
        import zoneinfo
        recs = subrosa.load_records()
        cases = [("Asia/Tokyo", {"us"}, {"us-hipaa"}, "America/New_York", 60),
                 ("America/Phoenix", {"us"}, {"us-hipaa"}, "America/Los_Angeles", 60),
                 ("America/Toronto", {"eu"}, {"eu-gdpr-uk"}, "Europe/Brussels", 3)]
        for reader, markets, regimes, law, days in cases:
            for day in range(0, 365, 3 if days > 3 else 1):
                start = dt.datetime(2026, 6, 1, 9, tzinfo=zoneinfo.ZoneInfo(reader)) + dt.timedelta(days=day)
                rows = self.report(recs, markets, start, data={"health"})["rows"]
                row = next(r for r in rows if r["regime"] in regimes and r.get("audience") == "authority")
                there = start.astimezone(zoneinfo.ZoneInfo(law)) + dt.timedelta(days=days)
                self.assertLessEqual(dt.datetime.fromisoformat(row["due_utc"]), there.astimezone(dt.timezone.utc), (reader, start))

    def test_every_record_has_its_regulators_clocks(self):
        for rec in subrosa.load_records():
            self.assertIn(rec["id"].split("-")[0], subrosa.LAW_ZONES)
        self.assertEqual(len(subrosa.law_zones("xx-new")), len([z for v in subrosa.LAW_ZONES.values() for z in v]))

    def test_deadline_in_a_skipped_hour_takes_the_earlier_reading(self):
        # Toronto skips 02:00 to 03:00 on 2027-03-14.
        due = subrosa.due_at(self.at(2027, 3, 13, 2, 30), 24)
        self.assertEqual(due, dt.datetime(2027, 3, 14, 6, 30, tzinfo=dt.timezone.utc))

    def cli(self, *argv):
        import contextlib
        import io
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(out):
            code = subrosa.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_deny_a_time_that_never_happened(self):
        argv = ("breach", "--markets", "eu", "--allow-stale", "--tz", "America/Toronto", "--discovered")
        code, _, err = self.cli(*argv, "2027-03-14T02:30")
        self.assertEqual(code, 2)
        self.assertIn("did not happen", err)
        self.assertEqual(self.cli(*argv, "2027-03-14T03:30")[0], 0)

    def test_deny_an_empty_market_list(self):
        for cmd in (("breach", "--discovered", "2026-12-13T09:00-05:00"), ("scope",), ("conflicts",)):
            for empty in ("", ",", " "):
                if cmd == ("conflicts",) and not empty:
                    continue  # no --markets means every market there
                code, _, err = self.cli(*cmd, "--markets", empty)
                self.assertEqual((code, "no market" in err), (2, True), (cmd, empty))

    def test_deny_an_unknown_data_class_in_the_floor_command(self):
        code, _, err = self.cli("floor", "--data", "heath")
        self.assertEqual((code, "heath" in err), (2, True))

    def test_a_state_named_with_its_country_brings_its_own_overlays(self):
        recs = subrosa.load_records()
        for market in ("il", "us-il", "us-breach/il"):
            rep = self.report(recs, {market}, self.at(2026, 12, 13, 9))
            self.assertIn("us-il-bipa", {o["id"] for o in rep["overlays_not_included"]}, market)
        rep = self.report(recs, {"us-tx"}, self.at(2026, 12, 13, 9))
        self.assertNotIn("us-il-bipa", {o["id"] for o in rep["overlays_not_included"]})

    def test_china_dates_the_shorter_clocks_of_some_operators(self):
        rep = self.report(subrosa.load_records(), {"cn"}, self.at(2026, 12, 13, 9))
        dated = [(r["hours"], r["entity"], r["kind"]) for r in rep["rows"] if "due_utc" in r]
        self.assertEqual(dated, [(1, "critical-infrastructure-operator", "conditional"), (2, "state-organ", "conditional"),
                                 (4, None, "conditional")])
        text = subrosa.breach_text(rep)
        self.assertIn("only for: operators of critical information infrastructure", text)
        self.assertIn("within 30 days after handling ends", text)  # the cell's text is shown whole

    def test_deny_unknown_entity(self):
        rec = self.synthetic(self.stage(24, entity="somebody"))
        self.assertTrue(any("entity 'somebody'" in e for e in errors(rec)))

    def test_deny_unknown_audience_on_a_clock_start(self):
        rec = self.synthetic(cell("A8", "clock_start", "discovery", audience="press", evidence="primary", source=URL,
                                  checked=D(2026, 11, 1)))
        self.assertTrue(any("audience 'press'" in e for e in errors(rec)))

    def test_malaysia_warns_that_its_clock_runs_from_the_breach_itself(self):
        rows = self.report(subrosa.load_records(), {"my"}, self.at(2026, 12, 13, 9))["rows"]
        my = next(r for r in rows if "due_utc" in r)
        self.assertEqual(my["clock_start"], "occurrence")
        self.assertIn("BEFORE", my["start_note"])

    def test_state_regulator_clock_is_conditional_on_its_headcount(self):
        rows = self.report(subrosa.load_records(), {"tx"}, self.at(2026, 12, 13, 9))["rows"]
        ag = next(r for r in rows if r["regime"] == "us-breach/tx" and r["audience"] == "authority")
        self.assertEqual((ag["kind"], ag["hours"]), ("conditional", 720))
        self.assertIn("250", ag["only_if"])

    def test_deny_a_rule_already_in_force_at_the_regulator_left_out(self):
        # India's 72 hours starts on 2027-05-13. At this instant it is that day in Delhi and the day before in Toronto.
        import zoneinfo
        recs, start = subrosa.load_records(), self.at(2027, 5, 12, 20)
        for reader in ("America/Toronto", "Asia/Kolkata", "Pacific/Auckland"):
            rep = self.report(recs, {"in-dpdpa"}, start.astimezone(zoneinfo.ZoneInfo(reader)))
            self.assertEqual([(r["hours"], r["clock_start"]) for r in rep["rows"] if "due_utc" in r], [(72, "awareness")], reader)
        self.assertFalse([r for r in self.report(recs, {"in-dpdpa"}, self.at(2027, 5, 9, 20))["rows"] if "due_utc" in r])

    def test_deny_one_version_of_a_rule_that_changes_within_a_day(self):
        import zoneinfo
        day = D(2027, 3, 1)
        def versions(rid, zone, old, new, when=(2027, 2, 28, 23, 30)):
            rec = self.synthetic(self.clock("clock_model", "fixed-clock"), self.stage(old, until=day),
                                 self.stage(new, **{"from": day}), self.stage(480, stage="final"))
            rec["id"] = rid
            self.assertEqual(errors(rec), [])
            rep = self.report([rec], {rid}, dt.datetime(*when, tzinfo=zoneinfo.ZoneInfo(zone)))
            return rep, {(r["hours"], tuple(r["law_on"] or ())) for r in rep["rows"]}
        # A rule that loosens, and one that tightens; a time zone east of the reader's may already have the new one.
        for rid, zone, old, new in (("us-test", "America/Los_Angeles", 72, 120), ("eu-test", "Europe/Brussels", 72, 24),
                                    ("br-test", "America/Sao_Paulo", 72, 24)):
            rep, rows = versions(rid, zone, old, new)
            self.assertEqual({h for h, _ in rows}, {old, new, 480}, rid)
            self.assertEqual({h for h, on in rows if not on}, {480}, rid)
            self.assertEqual(rep["law_changes"], [rid])
            text = subrosa.breach_text(rep)
            self.assertIn("THE LAW CHANGES", text.split("==")[0])
            self.assertIn("only under the law of 2027-02-28", text)
        rep, rows = versions("us-test", "America/Los_Angeles", 72, 120, (2027, 2, 25, 12))
        self.assertEqual((rep["law_changes"], rows), ([], {(72, ()), (480, ())}))

    def test_a_variant_that_starts_within_a_day_shows_both_versions(self):
        rec = self.synthetic(self.clock("clock_model", "fixed-clock"), self.stage(72))
        rec["instrument"].append(dict(rec["instrument"][0], id="new", in_force=D(2027, 3, 1)))
        rec["variant"] = [{"id": "v1", "title": "V1", "instrument": "new"}]
        rep = self.report([rec], {"xx-test/v1"}, self.at(2027, 2, 28, 23))
        self.assertEqual({r["kind"] for r in rep["rows"]}, {"not-in-force", "fixed"})
        self.assertEqual(rep["law_changes"], ["xx-test/v1"])

    def test_deny_a_pending_clock_called_not_located(self):
        text = subrosa.breach_text(self.report(subrosa.load_records(), {"in-dpdpa"}, self.at(2026, 12, 13, 9)))
        self.assertNotIn("no A8 cell yet", text)
        self.assertIn("one is pending or proposed", text)
        self.assertIn("Not 'no duty'", text)

    def test_deny_a_rule_whose_words_are_left_out(self):
        # A duty can sit in the rule's text alone, so the text of every rule in force is printed.
        recs = subrosa.load_records()
        overlays = {r["id"] for r in recs if subrosa.is_sectoral(r)}
        start = self.at(2026, 12, 13, 9)
        regimes = {subrosa.regime_id(r, s) for r in recs if not subrosa.is_sectoral(r) for s in subrosa.scopes(r)}
        text = subrosa.breach_text(self.report(recs, regimes, start, overlays=overlays))
        checked = 0
        for rec in recs:
            for s in subrosa.scopes(rec):
                model = subrosa.view(rec, s, start.date()).get("A8.clock_model")
                if model:
                    checked += 1
                    self.assertIn(model["text"], text, subrosa.regime_id(rec, s))
        self.assertGreater(checked, 50)

    def test_deny_a_record_with_only_a_note_called_empty(self):
        rec = self.synthetic(cell("A8", "note", text="Serious incidents: within 15 days.", evidence="primary", source=URL,
                                  checked=D(2026, 11, 1)))
        text = subrosa.breach_text(self.report([rec], {"xx"}, self.at(2026, 12, 13, 9)))
        self.assertIn("within 15 days", text)

    def test_deadlines_for_people_and_controllers_are_dated(self):
        recs = subrosa.load_records()
        cases = [("my", (), "my-pdpa", "individuals", 72 + 168), ("kr", (), "kr-pipa", "individuals", 72),
                 ("br", (), "br-lgpd", "individuals", 72), ("us", {"us-hipaa"}, "us-hipaa", "controller", 1440)]
        start = self.at(2026, 12, 13, 9)
        for market, overlays, regime, audience, hours in cases:
            rows = self.report(recs, {market}, start, overlays=overlays)["rows"]
            row = next(r for r in rows if r["regime"] == regime and r.get("audience") == audience)
            self.assertEqual(dt.datetime.fromisoformat(row["due_utc"]) - start, dt.timedelta(hours=hours), regime)

    def clock(self, field, value, **kw):
        return cell("A8", field, value, evidence="primary", source=URL, checked=D(2026, 11, 1), text=str(value), **kw)

    def test_deny_a_clock_for_some_hiding_the_duty_of_everyone_else(self):
        some = self.stage(24, stage="early-warning", entity="state-organ")
        start = self.at(2026, 12, 13, 9)
        rec = self.synthetic(some, self.clock("clock_model", "promptness-standard"))
        self.assertEqual(errors(rec), [])
        self.assertEqual([r["kind"] for r in self.report([rec], {"xx"}, start)["rows"]], ["fixed", "promptness"])
        # Everyone owes 24 hours, but the only 24-hour stage is for some of them.
        rec = self.synthetic(some, self.stage(72), self.clock("authority_deadline_hours", 24))
        self.assertTrue(any("is not one of this regime's authority stages" in e for e in errors(rec)))
        rows = self.report([rec], {"xx"}, start)["rows"]
        self.assertIn((24, None), [(r["hours"], r["entity"]) for r in rows])
        # No word at all on everyone else.
        rec = self.synthetic(some, self.clock("clock_model", "fixed-clock"))
        self.assertTrue(any("everyone else" in e for e in errors(rec)))
        self.assertIn("promptness", [r["kind"] for r in self.report([rec], {"xx"}, start)["rows"]])

    def test_deny_two_versions_of_one_stage_at_once(self):
        kind = self.clock("threshold_kind", "scale")
        always, large = self.stage(24), self.stage(4, condition="scale")
        for order in ((always, large), (large, always)):
            self.assertTrue(any("same stage" in e for e in errors(self.synthetic(kind, *order))), order)
        self.assertEqual(errors(self.synthetic(kind, large)), [])

    def test_deny_a_stage_that_outlives_the_one_it_counts_from(self):
        rec = self.synthetic(self.stage(72, until=D(2027, 1, 1)), self.stage(672, stage="final", after="notification"))
        self.assertTrue(any("not in force on 2027-01-01" in e for e in errors(rec)))
        rec["cell"][1]["until"] = D(2027, 1, 1)
        self.assertEqual(errors(rec), [])

    def test_deny_a_stage_without_a_whole_number_of_hours(self):
        for bad in (None, "24", 1.5, -24, True):
            rec = self.synthetic(self.stage(bad), self.clock("authority_deadline_hours", 72))
            self.assertTrue(any("whole number of hours" in e for e in errors(rec)), bad)

    def test_deny_an_entity_on_anything_but_a_stage(self):
        rec = self.synthetic(self.clock("authority_deadline_hours", 72, entity="state-organ"))
        self.assertTrue(any("only a stage can name an entity" in e for e in errors(rec)))

    def test_exported_stage_names_the_organisation_it_binds(self):
        doc = subrosa.export_doc(subrosa.load_records(), SCHEMA, TODAY)
        named = {c["entity"] for r in doc["records"] for c in r["cells"] if "entity" in c}
        self.assertEqual(named, {"critical-infrastructure-operator", "state-organ"})

    def test_deny_a_regulators_zone_missing_from_the_table(self):
        # Every zone of each country, from the system's own list, changes its clocks as one of the listed zones does.
        import zoneinfo
        table = next(Path(d, "zone.tab") for d in zoneinfo.TZPATH if Path(d, "zone.tab").exists())
        zones = {}
        for line in table.read_text().splitlines():
            if line and not line.startswith("#"):
                country, _, name = line.split("\t")[:3]
                zones.setdefault({"GB": "uk", "BE": "eu"}.get(country, country.lower()), []).append(name)

        def changes(name):
            zone, start = zoneinfo.ZoneInfo(name), dt.datetime(2027, 1, 1, tzinfo=dt.timezone.utc)
            offset = lambda half: (start + dt.timedelta(minutes=30 * half)).astimezone(zone).utcoffset()
            days = [d for d in range(0, 366 * 48, 48) if offset(d) != offset(d + 48)]
            return {(h, offset(h + 1) - offset(h)) for d in days for h in range(d, d + 48) if offset(h) != offset(h + 1)}
        self.assertTrue(changes("America/Toronto"))
        for prefix, listed in subrosa.LAW_ZONES.items():
            known = [changes(z) for z in listed]
            self.assertTrue(zones[prefix], prefix)
            for name in zones[prefix]:
                if there := changes(name):  # no change of clocks: elapsed hours are the calendar
                    self.assertIn(there, known, name)

    def test_deny_a_traceback_for_a_date_past_the_calendar(self):
        code, _, err = self.cli("breach", "--markets", "eu", "--allow-stale", "--discovered", "9999-12-30T09:00Z")
        self.assertEqual((code, "error:" in err), (2, True))

    def test_deny_a_variant_replacing_everyones_duty_with_a_conditional_one(self):
        rec = self.synthetic(self.stage(72), self.clock("threshold_kind", "scale", scope="v1"),
                             self.stage(24, condition="scale", scope="v1"))
        rec["variant"] = [{"id": "v1", "title": "V1"}]
        self.assertTrue(any("replaces the report everyone owes" in e for e in errors(rec)))
        rec["cell"][2].pop("condition")
        self.assertEqual(errors(rec), [])

    def test_records_the_validator_must_accept(self):
        day, some = D(2027, 3, 1), self.stage(1, entity="state-organ")
        late = self.synthetic(some, self.clock("clock_model", "promptness-standard"))
        late["instrument"].append(dict(late["instrument"][0], id="new", in_force=day))
        late["variant"] = [{"id": "v1", "title": "V1", "instrument": "new"}]
        accepted = {
            "a clock that changes on a date": self.synthetic(
                self.stage(72, until=day), self.clock("authority_deadline_hours", 72, until=day),
                self.stage(24, **{"from": day}), self.clock("authority_deadline_hours", 24, **{"from": day})),
            "a variant not yet in force": late,
            "no clock for everyone else": self.synthetic(some, self.clock("clock_model", "none")),
            "a deadline for everyone else": self.synthetic(some, self.stage(72, stage="final"),
                                                           self.clock("authority_deadline_hours", 72)),
            "a conditional report for everyone else": self.synthetic(
                some, self.clock("threshold_kind", "scale"), self.stage(72, condition="scale")),
        }
        for name, rec in accepted.items():
            self.assertEqual(errors(rec), [], name)
        accepted["a clock that changes on a date"]["cell"][3]["value"] = 48  # the control: only the later version is wrong
        self.assertTrue(any("48 is not one of" in e for e in errors(accepted["a clock that changes on a date"])))

    def test_a_chained_report_does_not_stand_in_for_the_deadline(self):
        rec = self.synthetic(self.stage(24, stage="early-warning"), self.stage(72, after="early-warning"),
                             self.clock("authority_deadline_hours", 72))
        rows = self.report([rec], {"xx"}, self.at(2026, 12, 13, 9))["rows"]
        self.assertEqual(sorted((r["hours"], r["chained"]) for r in rows), [(24, False), (72, False), (72, True)])

    def test_text_says_why_a_deadline_is_in_doubt_and_what_it_counts_from(self):
        text = subrosa.breach_text(self.report(subrosa.load_records(), {"my"}, self.at(2026, 12, 13, 9)))
        self.assertIn("the para 6.2 examples run it from awareness", text)
        self.assertIn("168 h after the notification to the authority, at the latest", text)
        self.assertNotIn("authority:notification", text)


AUDIT_HARNESS = r'''
import json, os, sys
seen = []
QUIET_OS = {"os.listdir", "os.scandir", "os.walk", "os.fwalk"}
WATCHED = ("socket.", "subprocess.", "sqlite3.", "urllib.", "http.", "ftplib.", "smtplib.", "imaplib.", "poplib.",
           "nntplib.", "telnetlib.", "shutil.", "tempfile.", "pty.", "webbrowser.", "ctypes.", "syslog.", "os.")
UNSEEN = {"ctypes", "_ctypes", "_posixsubprocess", "_dbm", "_gdbm", "readline"}  # these can act without an event of their own
WRITES = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
def hook(event, args):
    if event == "open":
        if args[2] & WRITES:
            seen.append("write")
    elif event == "import" and args[0] in UNSEEN:
        seen.append("import " + args[0])
    elif event.startswith(WATCHED) and event not in QUIET_OS:
        seen.append(event)
sys.addaudithook(hook)
what = json.loads(sys.argv[1])
code = 0
if isinstance(what, str):
    exec(what)
else:
    sys.path.insert(0, sys.argv[2])
    import subrosa
    code = subrosa.main(what)
sys.stdout.flush()
print(json.dumps({"code": code, "seen": seen}), file=sys.stderr)
'''


class Leverage(unittest.TestCase):
    """ADR-0011: `subrosa.py leverage`. The records' words for the person asking; no date, no personal data."""

    def report(self, markets, rights=(), data=(), recs=None, today=TODAY):
        return subrosa.leverage_report(recs or subrosa.load_records(), SCHEMA, today, set(markets), set(data), set(rights))

    def row(self, regime, **kw):
        rep = self.report({regime}, **kw)
        return next(r for r in rep["regimes"] if r["regime"] == regime)

    def cli(self, *argv, as_of="2026-12-24"):
        import contextlib
        import io
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(out):
            code = subrosa.main(["--as-of", as_of, "leverage", *argv])
        return code, out.getvalue(), err.getvalue()

    def letter(self, markets, rights, *extra):
        code, out, err = self.cli("--markets", markets, "--rights", rights, "--letter", *extra)
        self.assertEqual(code, 0, err)
        above, _, letter = out.partition(subrosa.LETTER_CUT)
        self.assertTrue(letter)
        return above, letter

    def every_regime(self):
        recs = subrosa.load_records()
        return {subrosa.regime_id(r, s) for r in recs if not subrosa.is_sectoral(r) for s in subrosa.scopes(r)}

    def test_deny_a_date_or_a_day_count_as_data(self):
        rep = self.report(self.every_regime(), data=set(SCHEMA["trigger_data"]))
        rows = [r for r in rep["regimes"] if r["response"]]
        self.assertGreater(len(rows), 15)
        for r in rows:
            self.assertFalse({"value", "days", "due", "due_utc"} & set(r["response"]), r["regime"])
            self.assertTrue(r["response"]["text"], r["regime"])

        def numbers(v):
            if isinstance(v, dict):
                v = list(v.values())
            if isinstance(v, list):
                return [n for x in v for n in numbers(x)]
            return [v] if isinstance(v, (int, float)) and not isinstance(v, bool) else []
        self.assertEqual(numbers({"a": [True, "30", {"b": 90}]}), [90])
        self.assertTrue([a for a in rep["changes_ahead"] if a["field"] == "A6.response_days"])
        self.assertEqual(numbers(subrosa._plain(rep)), [])

    def test_australia_shows_who_the_period_binds(self):
        r = self.row("au-apps")["response"]
        self.assertIn("an organisation must respond within a reasonable period", r["text"])
        self.assertTrue(r["flagged"])
        out = self.cli("--markets", "au")[1]
        self.assertIn(f"[VERIFY - {r['doubt']}]", out)

    def test_deny_silence_where_the_law_sets_no_period(self):
        self.assertIn("without delay", self.row("jp-appi")["response"]["text"])
        self.assertIn("without delay", self.cli("--markets", "jp")[1])

    def test_uk_complaints_go_to_the_successor(self):
        self.assertTrue(self.row("eu-gdpr-uk/uk", today=D(2026, 12, 24))["complain"]["value"].startswith("Information Commission "))

    def test_uk_note_with_the_complaint_step_is_printed(self):
        self.assertIn("acknowledge them within 30 days", self.cli("--markets", "uk")[1])

    def test_deny_inherited_cell_shown_as_the_variants_own(self):
        co, ia = self.row("us-states/co"), self.row("us-states/ia")
        self.assertEqual((co["rights"]["inherited_from"], ia["rights"]["inherited_from"]), ("us-states", None))
        out = self.cli("--markets", "us-co")[1].partition("== us-states/co")[2]
        self.assertIn("not for us-states/co", out)
        self.assertIn("[primary, for us-states]", out)
        self.assertNotIn("[primary]", out)

    def test_rights_not_yet_in_force_are_only_changes_ahead(self):
        rep = self.report({"in"}, today=D(2026, 12, 24))
        self.assertEqual((rep["regimes"][0]["kind"], rep["regimes"][0]["rights"]), ("not-yet", None))
        out = self.cli("--markets", "in")[1]
        self.assertNotIn("not located", out)
        self.assertIn("Data Protection Board of India", out)
        self.assertIn(("A6.rights", "pending"), {(a["field"], a["state"]) for a in rep["changes_ahead"]})
        self.assertIn("No right is in force on 2026-12-24", out)
        self.assertNotIn("Time to answer", out)
        self.assertIn("CHECK in-dpdpa: left out; its rights are not in force", self.letter("in,jp", "access")[0])
        self.assertIsNotNone(self.report({"in"}, today=D(2027, 6, 1))["regimes"][0]["rights"])

    def test_deny_a_bill_making_an_unread_record_say_no_right_is_in_force(self):
        recs = [r for r in subrosa.load_records() if r["id"] == "ca-pipeda-law25"]
        kind = lambda: self.row("ca-pipeda-law25", recs=recs, today=D(2026, 12, 24))["kind"]
        self.assertEqual(kind(), "rights")
        insts = {i["id"]: i for i in recs[0]["instrument"]}
        recs[0]["cell"] = [c for c in recs[0]["cell"] if c["axis"] != "A6"
                           or subrosa.cell_state(c, insts, D(2026, 12, 24)) == "proposed"]
        self.assertIn("rights", {c["field"] for c in recs[0]["cell"] if c["axis"] == "A6"})
        self.assertEqual(kind(), "not-recorded")

    def test_deny_enacted_law_called_not_law(self):
        out = self.cli("--markets", "in")[1]
        self.assertIn("(pending; from 2027-05-13)", out.partition("Changes ahead (not in force yet)")[2])
        self.assertNotIn("not law yet", out)

    def test_a_law_not_in_force_gives_no_rights(self):
        r = self.row("us-states/ok", today=D(2026, 12, 24))
        self.assertEqual((r["kind"], r["rights"], r["complain"]), ("not-in-force", None, None))
        self.assertIn("- Not in force on 2026-12-24 (from 2028-01-01)", self.cli("--markets", "us-vt")[1])

    def test_deny_a_right_dropped_without_a_word(self):
        self.assertEqual(self.row("au-apps", rights={"access", "erasure"})["not_recorded"], ["erasure"])
        self.assertIn("Not recorded here: erasure", self.cli("--markets", "au", "--rights", "access,erasure")[1])
        above, letter = self.letter("au", "access,erasure")
        self.assertIn("erasure", above)
        self.assertNotIn("delete", letter.lower())

    def test_deny_no_record_read_as_no_rights(self):
        out = self.cli("--markets", "us-ny")[1]
        self.assertIn("us-breach/ny", out)
        self.assertIn("not located, not 'no rights'", out)

    def test_split_regime_points_to_its_variants(self):
        r = self.row("ca-ab-bc-pipa")
        self.assertEqual((r["per_variant"], r["law"]), (["ab", "bc"], "Canada - Alberta PIPA + British Columbia PIPA"))

    def test_sector_laws_are_named_until_selected(self):
        self.assertEqual([o["id"] for o in self.report({"on"})["overlays_not_included"]], ["ca-on-phipa"])
        self.assertIn("NOT INCLUDED: ca-on-phipa (health)", self.cli("--markets", "on")[1])
        rep = self.report({"on"}, data={"health"})
        self.assertIn("ca-on-phipa", {r["regime"] for r in rep["regimes"]})
        self.assertEqual(rep["overlays_not_included"], [])

    def test_california_reaches_the_ccpa_in_every_command(self):
        picked = lambda m: subrosa.resolve_markets(subrosa.load_records(), {m}, SCHEMA)[0]
        self.assertEqual(picked("us-ca"), {"us-breach/ca", "us-ca-ccpa"})
        self.assertEqual(picked("ca-ab"), {"ca-ab-bc-pipa/ab"})

    def test_letter_names_laws_authorities_and_both_confirmations(self):
        above, letter = self.letter("eu,uk", "access,erasure")
        self.assertIn("Not legal advice", above)
        self.assertIn("Information Commission", letter)
        self.assertNotIn("ICO", letter)
        self.assertIn("(Arts. 15-18, 20-22)", letter)
        self.assertIn("the day you received this request", letter)
        self.assertIn("the date by which you will answer", letter)
        self.assertIn("[your name]", letter)
        self.assertNotIn("$", letter)
        self.assertNotRegex(letter.partition("I may take it to:")[0], r"\b20\d\d-\d\d-\d\d\b")

    def test_copy_comes_before_deletion(self):
        order = "Please send me the copy first"
        for both in ("access,erasure", "erasure,portability"):
            letter = self.letter("eu", both)[1]
            self.assertIn(order, letter)
            self.assertLess(letter.lower().index("copy"), letter.lower().index("delete"))
        self.assertNotIn(order, self.letter("eu", "erasure")[1])

    def test_deny_a_letter_citing_another_laws_articles(self):
        above, letter = self.letter("us-co", "access")
        self.assertIn("Colorado", letter)
        self.assertNotIn("Va. Code", letter)
        self.assertIn("us-states/co", above)

    def test_deny_a_variants_letter_naming_the_base_law(self):
        for market, law in (("us-ia", "Iowa Consumer Data Protection Act (Iowa Code"),
                            ("us-ut", "Utah Consumer Privacy Act (Utah Code"), ("qc", "Quebec Law 25")):
            letter = self.letter(market, "access")[1]
            self.assertIn(law, letter)
            self.assertNotIn("Virginia", letter)
            self.assertNotIn("overlay", letter)

    def test_deny_a_change_to_the_base_law_shown_as_the_variants(self):
        ahead = {(a["regime"], a["field"]): a["inherited_from"] for a in self.report({"qc", "ca"})["changes_ahead"]}
        self.assertEqual(ahead["ca-pipeda-law25/qc", "A1.authority"], "ca-pipeda-law25")
        self.assertIsNone(ahead["ca-pipeda-law25", "A1.authority"])
        out = self.cli("--markets", "qc")[1].partition("Changes ahead")[2]
        lines = out.strip().splitlines()[1:]
        self.assertEqual(len(lines), sum(rg == "ca-pipeda-law25/qc" for rg, _ in ahead))
        for line in lines:
            self.assertIn("[read for ca-pipeda-law25: check whether it changes ca-pipeda-law25/qc]", line)

    def test_letter_for_a_whole_country_flags_the_law_of_one_place(self):
        above = self.letter("us", "access")[0]
        self.assertRegex(above, r"CHECK us-states: if you live in one of these places.*us-co")
        self.assertIn("CHECK us-ca-ccpa: this is the law of one place (us-ca)", above)
        self.assertRegex(self.letter("ca", "access")[0], r"CHECK ca-pipeda-law25: if you live in one of these places.*ca-qc")
        for narrow in ("us-ca", "us-va", "us-co", "jp"):
            above = self.letter(narrow, "access")[0]
            self.assertNotIn("one of these places", above, narrow)
            self.assertNotIn("the law of one place", above, narrow)

    def test_every_regime_prints_in_every_form(self):
        recs, tpl = subrosa.load_records(), subrosa.load_letter()
        regimes, views, letters, refused = self.every_regime(), 0, 0, 0
        for rg in sorted(regimes):
            for data in (set(), set(SCHEMA["trigger_data"])):
                rep = self.report({rg}, data=data, recs=recs, today=D(2026, 12, 24))
                for r in rep["regimes"]:
                    self.assertEqual(r["law"].count("("), r["law"].count(")"), r["regime"])
                    self.assertNotIn(";", r["law"], r["regime"])
                for text in (subrosa.leverage_text(rep), subrosa.leverage_text(rep, True), json.dumps(subrosa._plain(rep))):
                    views += 1
                    self.assertIn(rg, text)
                for right in SCHEMA["fields"]["A6.rights"]["values"]:
                    try:
                        letter = subrosa.letter_view({**rep, "asked": [right]}, tpl)["letter"]
                    except ValueError:
                        refused += 1
                        continue
                    letters += 1
                    for blank in ("$laws", "$asks", "$authorities", "None"):
                        self.assertNotIn(blank, letter, rg)
                    if rg.startswith("us-states/"):
                        self.assertNotIn("Virginia", letter, rg)
        self.assertEqual(views, len(regimes) * 6)
        self.assertEqual(letters + refused, len(regimes) * 2 * len(SCHEMA["fields"]["A6.rights"]["values"]))
        self.assertGreater(letters, 500)

    def test_virginia_reaches_the_law_recorded_as_the_model(self):
        for market in ("va", "us-va"):
            self.assertIn("Va. Code", self.letter(market, "access")[1])
        self.assertEqual(self.report({"us-va"})["overlays_fired"], [])

    def test_letter_flags_a_regulator_that_is_doubted_or_inherited(self):
        self.assertIn("CHECK us-states/co: where to complain was read for us-states", self.letter("us-co", "access")[0])
        self.assertIn("CHECK br-lgpd: where to complain is marked VERIFY", self.letter("br", "access")[0])
        self.assertNotIn("where to complain", self.letter("jp", "access")[0])

    def test_sector_law_says_it_may_displace_the_general_one(self):
        self.assertIn("instead of the general law", self.cli("--markets", "on", "--data", "health")[1])

    def test_automated_decision_request_fits_a_law_that_gives_an_opt_out(self):
        self.assertIn("opt out", self.letter("us-co", "adm")[1])

    def test_letter_has_words_for_every_right(self):
        asks = subrosa.load_letter()["ask"]
        self.assertEqual(set(asks), set(SCHEMA["fields"]["A6.rights"]["values"]))

    def test_letter_leaves_out_a_law_with_no_recorded_rights_and_says_so(self):
        above, letter = self.letter("us-ca", "access", "--data", "health")
        self.assertIn("CHECK us-hipaa: left out", above)
        self.assertNotIn("Health", letter)

    def test_deny_a_letter_without_rights_or_without_a_law(self):
        code, out, err = self.cli("--markets", "eu", "--letter")
        self.assertEqual((code, out, "--rights" in err), (2, "", True))
        code, out, err = self.cli("--markets", "au", "--rights", "erasure", "--letter")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("erasure", err)

    def test_deny_an_unknown_right_or_an_empty_market(self):
        code, _, err = self.cli("--markets", "eu", "--rights", "forgetting")
        self.assertEqual((code, "forgetting" in err), (2, True))
        self.assertEqual(self.cli("--markets", "")[0], 2)

    def test_deny_stale_record_without_override(self):
        argv = ("--markets", "jp")
        code, out, err = self.cli(*argv, as_of="2027-12-01")
        self.assertEqual((code, out, "jp-appi" in err), (3, "", True))
        code, out, _ = self.cli(*argv, "--allow-stale", as_of="2027-12-01")
        self.assertEqual(code, 0)
        self.assertIn("STALE", out.partition("== jp-appi")[2])
        self.assertIn("STALE", self.letter("jp", "access", "--allow-stale", "--as-of", "2027-12-01")[0])

    def test_json_carries_flags_and_the_letter(self):
        rep = json.loads(self.cli("--markets", "sg", "--rights", "access", "--letter", "--json")[1])
        self.assertTrue(rep["regimes"][0]["rights"]["flagged"])
        self.assertIn("[your name]", rep["letter"])

    def test_deny_a_flag_for_personal_data(self):
        import argparse
        from unittest import mock
        with mock.patch.object(argparse.ArgumentParser, "parse_args", autospec=True, side_effect=InterruptedError) as parse, \
                self.assertRaises(InterruptedError):
            subrosa.main([])
        top = parse.call_args.args[0]
        sub = next(a for a in top._actions if isinstance(a, argparse._SubParsersAction))
        takes = lambda p: {tuple(a.option_strings) or a.dest for a in p._actions}
        self.assertEqual(takes(top), {("-h", "--help"), ("--as-of",), ("--json",), "cmd"})
        self.assertEqual(takes(sub.choices["leverage"]), {
            ("-h", "--help"), ("--as-of",), ("--json",), ("--markets",), ("--rights",), ("--data",), ("--letter",),
            ("--md",), ("--allow-stale",)})
        self.assertIn("id", takes(sub.choices["new"]))

    def audited(self, what):
        import subprocess
        p = subprocess.run([sys.executable, "-B", "-c", AUDIT_HARNESS, json.dumps(what),
                            str(Path(subrosa.__file__).parent)], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        return json.loads(p.stderr.splitlines()[-1])

    def test_deny_network_files_and_processes(self):
        letter = ["--rights", "access,erasure", "--letter"]
        forms = ([], ["--md"], ["--json"], ["--md", "--json"], letter, [*letter, "--json"])
        for as_of, extra, code in [("2026-12-24", f, 0) for f in forms] + [("2027-12-01", [*f, "--allow-stale"], 0) for f in forms] \
                + [("2027-12-01", [], 3), ("2026-12-24", ["--letter"], 2)]:
            got = self.audited(["--as-of", as_of, "leverage", "--markets", "eu,uk,us,ca", "--data", "health", *extra])
            self.assertEqual(got, {"code": code, "seen": []}, (as_of, extra))

    def test_the_audit_hook_sees_each_kind_of_event(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            t = repr(str(Path(d) / "f"))
            kinds = {
                "write": f"open({t}, 'w').close()",
                "write ": f"os.close(os.open({t}, os.O_WRONLY | os.O_CREAT))",
                "os.remove": f"open({t}, 'w').close(); os.remove({t})",
                "os.mkdir": f"os.mkdir({t} + 'd')",
                "socket.connect": "import socket\ns = socket.socket()\ns.settimeout(1)\ns.connect_ex(('127.0.0.1', 9))",
                "socket.getaddrinfo": "import socket\nsocket.getaddrinfo('localhost', 80)",
                "subprocess.Popen": "import subprocess\nsubprocess.run(['true'])",
                "os.system": "os.system('true')",
                "import _ctypes": "import ctypes",
                "import _posixsubprocess": "import _posixsubprocess",
                "import readline": "import readline",
                "import _dbm": "try:\n    import _dbm\nexcept ImportError:\n    pass",
                "import _gdbm": "try:\n    import _gdbm\nexcept ImportError:\n    pass",
                "syslog.syslog": "import syslog\nsyslog.setlogmask(0)\nsyslog.syslog(syslog.LOG_DEBUG, 'x')",
                "sqlite3.connect": f"import sqlite3\nsqlite3.connect({t} + '.db').close()",
            }
            for kind, code in kinds.items():
                self.assertIn(kind.strip(), self.audited(code)["seen"], kind)
        self.assertEqual(self.audited(f"open({str(subrosa.SCHEMA_PATH)!r}).close()")["seen"], [])

    def test_deny_a_note_that_contradicts_its_own_record(self):
        import re
        claim = re.compile(r"clocks?:? \*not located\*", re.I)
        self.assertRegex("Response clock: *not located*.", claim)
        for rec in subrosa.load_records():
            answered = any(c["axis"] == "A6" and c["field"] == "response_days" and ("value" in c or c.get("absent"))
                           for c in rec["cell"])
            for c in rec["cell"]:
                if answered and c["axis"] == "A6" and c["field"] == subrosa.NOTE:
                    self.assertNotRegex(c.get("text", ""), claim, rec["id"])


if __name__ == "__main__":
    unittest.main()
