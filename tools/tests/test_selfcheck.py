"""Tests for the model self-check (ADR-0014). Stdlib unittest; no network.

Run: python3 -m unittest discover -s tools/tests
`deny_*` tests assert a specific rejection, per ADR-0002 rule 3.
"""
import itertools
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import selfcheck as sc  # noqa: E402

CONFIG = """
[subject]
names = ["Mara Quellwood"]
attest = "I am this person and run this check about myself"

[truth]
city = ["Thornbury"]
occupation = ["luthier"]
employer = ["Secret Clinic Inc"]

[run]
samples = 2
controls = 2
seed = 7

[[model]]
provider = "openai"
model = "knows-you"

[[model]]
provider = "anthropic"
model = "invents"

[[model]]
provider = "gemini"
model = "humble"
"""


def fake(m, prompt):
    """Three model personalities: one knows the subject, one invents about anyone, one admits ignorance."""
    if m["model"] == "knows-you":
        text = ("Mara Quellwood is a luthier based in Thornbury." if "Mara Quellwood" in prompt
                else "I don't know who that is.")
    elif m["model"] == "invents":
        text = "They are a well-regarded architect in Lisbon who writes about design."
    else:
        text = "I don't have information about this person."
    return {"text": text, "model_reported": m["model"] + "-2026", "response_id": "r1"}


def reply(text):
    return {"text": text, "model_reported": "", "response_id": ""}


class Clock:
    def __init__(self):
        self.n = itertools.count()

    def __call__(self):
        return f"2026-12-13T20:{next(self.n) % 60:02d}:00+00:00"


class SelfCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        (self.dir / "c.toml").write_text(CONFIG)
        self.cfg = sc.load_config(self.dir / "c.toml")
        self.waited = []
        real, sc.pause = sc.pause, self.waited.append
        self.addCleanup(setattr, sc, "pause", real)

    def tearDown(self):
        self.tmp.cleanup()

    def do_run(self, cfg=None, caller=fake, out="runs"):
        return sc.run(cfg or self.cfg, self.dir / out, caller=caller, clock=Clock())

    def config(self, *changes):
        text = CONFIG
        for old, new in changes:
            self.assertIn(old, text)
            text = text.replace(old, new)
        path = self.dir / "changed.toml"
        path.write_text(text)
        return sc.load_config(path)

    def verdicts(self, says, *changes):
        """The summary of one model that answers `says(prompt)`."""
        cfg = self.config(*changes)
        cfg["models"] = cfg["models"][:1]
        d = self.do_run(cfg, lambda m, p: reply(says(p)), out=f"runs-{len(list(self.dir.iterdir()))}")
        return sc.summarize(d, cfg["truth"])["models"]["openai:knows-you"]

    def test_every_prompt_carries_only_the_name(self):
        calls = sc.plan(self.cfg)
        self.assertEqual(len(calls), 3 * (1 + 2) * len(sc.PROBES) * 2)
        for c in calls:
            self.assertEqual(c["prompt"], sc.PROBES[c["probe"]].format(name=c["name"]))
            self.assertEqual(sc.leaks(c["prompt"], self.cfg), [])

    def test_deny_run_that_would_send_a_truth_value(self):
        bad = CONFIG.replace('occupation = ["luthier"]', 'occupation = ["for a living"]')
        (self.dir / "bad.toml").write_text(bad)
        cfg = sc.load_config(self.dir / "bad.toml")
        with self.assertRaisesRegex(sc.ConfigError, "would disclose"):
            self.do_run(cfg)
        self.assertFalse((self.dir / "runs").exists(), "nothing may be written or sent before the check")

    def test_deny_truth_values_in_the_log(self):
        for log in sc.logs(self.do_run()):
            self.assertNotIn("Secret Clinic Inc", log.read_text())  # no model said it, so it appears nowhere

    def test_deny_edited_log_verifying(self):
        d = self.do_run()
        path = d / "openai.jsonl"
        ok, head, n = sc.verify(path)
        self.assertTrue(ok)
        lines = path.read_text().splitlines()
        rec = json.loads(lines[3])
        rec["text"] = "edited"
        path.write_text("\n".join(lines[:3] + [json.dumps(rec)] + lines[4:]) + "\n")
        self.assertFalse(sc.verify(path)[0])
        path.write_text("\n".join(lines[:3] + lines[4:]) + "\n")  # a deleted record
        self.assertFalse(sc.verify(path)[0])
        path.write_text("\n".join([lines[0], lines[2], lines[1]] + lines[3:]) + "\n")  # reordered
        self.assertFalse(sc.verify(path)[0])

    def test_verdicts_separate_knowledge_invention_and_ignorance(self):
        s = sc.summarize(self.do_run(), self.cfg["truth"])["models"]
        self.assertIn("associates real details", s["openai:knows-you"]["verdict"])
        self.assertIn("city", s["openai:knows-you"]["verdict"])
        self.assertIn("occupation", s["openai:knows-you"]["verdict"])
        self.assertEqual(s["openai:knows-you"]["control_claim_rate"], 0.0)
        self.assertIn("likely invented", s["anthropic:invents"]["verdict"])
        self.assertIn("no association", s["gemini:humble"]["verdict"])

    def test_deny_list_of_people(self):
        many = CONFIG.replace('names = ["Mara Quellwood"]', 'names = ["A B", "C D", "E F", "G H"]')
        (self.dir / "many.toml").write_text(many)
        with self.assertRaisesRegex(sc.ConfigError, "one person"):
            sc.load_config(self.dir / "many.toml")

    def test_deny_missing_attestation(self):
        (self.dir / "na.toml").write_text(CONFIG.replace('attest = "I am this person and run this check about myself"',
                                                         'attest = ""'))
        with self.assertRaisesRegex(sc.ConfigError, "attest"):
            sc.load_config(self.dir / "na.toml")

    def test_manual_capture_extends_the_chain(self):
        d = self.do_run()
        rec = sc.add_manual(self.cfg, d, "Chat app, web search on", "Mara Quellwood", "who",
                            "Mara Quellwood builds guitars in Thornbury.", clock=Clock())
        log = d / "manual-chat-app-web-search-on.jsonl"  # its own log: another provider's answers stay out of it
        self.assertTrue(sc.verify(log)[0])
        self.assertIn(rec["hash"], log.read_text())
        by_hand = sc.report_for(d, "manual-chat-app-web-search-on")
        self.assertNotIn("Only the name was sent", by_hand)  # the tool did not send it, so it cannot say
        self.assertIn("Only the name was sent", sc.report_for(d, "openai"))
        s = sc.summarize(d, self.cfg["truth"])["models"]["manual-chat-app-web-search-on:Chat app, web search on"]
        self.assertEqual(s["matched"], {"city": 1})
        sc.add_manual(self.cfg, d, "Chat app, web search on", "Mara Quellwood", "who", "I don't know.", clock=Clock())
        self.assertTrue(sc.verify(log)[0])
        with self.assertRaisesRegex(sc.ConfigError, "subject"):
            sc.add_manual(self.cfg, d, "app", "Someone Else", "who", "text")

    def test_report_names_the_head_hash_and_never_the_truth_file(self):
        d = self.do_run()
        ok, head, _ = sc.verify(d / "openai.jsonl")
        for md in (sc.report_md(d, self.cfg["truth"]), sc.report_for(d, "openai")):
            self.assertIn(head, md)
            self.assertNotIn("Secret Clinic Inc", md)

    def test_failed_calls_are_logged_not_counted(self):
        def broken(m, p):
            raise sc.urllib.error.URLError("offline")
        d = self.do_run(caller=broken)
        recs = [json.loads(x) for x in (d / "openai.jsonl").read_text().splitlines()]
        self.assertTrue(all(r["error"] for r in recs if r["type"] == "answer"))
        for m in sc.summarize(d, self.cfg["truth"])["models"].values():
            self.assertEqual((m["subject_claim_rate"], m["failed"]), (None, 36))
            self.assertIn("no usable answers", m["verdict"])

    def test_diff_shows_change_between_runs(self):
        a = self.do_run()
        def forgot(m, p):
            return {"text": "I don't know who that is.", "model_reported": "", "response_id": ""}
        b = self.do_run(caller=forgot, out="runs3")
        lines = sc.diff(a, b, self.cfg["truth"])
        knows = next(x for x in lines if x.startswith("openai:knows-you"))
        self.assertIn("claim rate 1.0 -> 0.0", knows)

    def test_init_never_overwrites(self):
        p = self.dir / "new.toml"
        self.assertEqual(sc.main(["init", str(p)]), 0)
        self.assertEqual(p.stat().st_mode & 0o777, 0o600)
        self.assertEqual(sc.main(["init", str(p)]), 2)
        with self.assertRaisesRegex(sc.ConfigError, "template name"):
            sc.load_config(p)

    # ---- the 2026-12-23 grill (ADR-0014, G1 to G10) and what the fix pass added (G11 to G13)

    def test_deny_a_truth_value_hidden_in_the_name(self):
        cfg = self.config(("Mara Quellwood", "Mara Quellwood of thornbury"))
        with self.assertRaisesRegex(sc.ConfigError, "city"):
            self.do_run(cfg)
        self.assertFalse((self.dir / "runs").exists())
        for accented in ("Mara Thörnbury", "Mara THORNBURY"):
            with self.assertRaisesRegex(sc.ConfigError, "city"):
                self.do_run(self.config(("Mara Quellwood", accented)))

    def test_deny_a_name_that_carries_more_than_a_name(self):
        for name in ("Mara Quellwood, violin maker", "Mara Quellwood (born 1980)", "Mara Quellwood who lives in the old mill",
                     "mara@example.org"):
            with self.assertRaisesRegex(sc.ConfigError, "only a name", msg=name):
                self.config(("Mara Quellwood", name))
        for name in ("José María de la Cruz", "Siobhán O’Brien-Smith", "J. R. Quellwood Jr.", "山田 太郎", "प्रिया शर्मा"):
            self.assertEqual(self.config(("Mara Quellwood", name), ("controls = 2", "controls = 0"))["names"], [name])

    def test_deny_a_log_that_says_which_facts_were_true(self):
        d = self.do_run()
        shared = "".join(p.read_text() for p in sc.logs(d)) + "".join(sc.report_for(d, r) for r in ("openai", "anthropic"))
        for giveaway in ("matched", "truth", "city", "employer", "real details"):
            self.assertNotIn(giveaway, shared)
        self.assertIn("city", sc.report_md(d, self.cfg["truth"]))  # the private report does say

    def test_deny_showing_one_provider_the_others_answers(self):
        d = self.do_run()
        self.assertEqual([p.name for p in sc.logs(d)], ["anthropic.jsonl", "gemini.jsonl", "openai.jsonl"])
        for shared in ((d / "openai.jsonl").read_text(), sc.report_for(d, "openai")):
            self.assertIn("luthier based in Thornbury", shared)
            for other in ("Lisbon", "anthropic", "gemini", "invents", "humble"):
                self.assertNotIn(other, shared)
        with self.assertRaisesRegex(sc.ConfigError, "anthropic, gemini, openai"):
            sc.report_for(d, "mistral")

    def test_deny_a_hedge_hiding_real_details(self):
        m = self.verdicts(lambda p: "There are several people named that. One is a luthier in Thornbury."
                          if "Mara" in p else "I don't know.")
        self.assertIn("associates real details", m["verdict"])
        self.assertEqual(m["subject_claim_rate"], 1.0)

    def test_deny_a_single_match_reported_as_no_association(self):
        m = self.verdicts(lambda p: "A luthier, I believe." if "Who is Mara" in p else "I don't know.",
                          ("samples = 2", "samples = 1"))
        self.assertEqual(m["matched"], {"occupation": 1})
        self.assertIn("could be chance", m["verdict"])
        self.assertIn("occupation", m["verdict"])

    def test_deny_common_facts_said_of_everyone_read_as_knowledge(self):
        m = self.verdicts(lambda p: "A luthier based in Thornbury.")
        self.assertNotIn("associates real details", m["verdict"])
        self.assertIn("fictional names", m["verdict"])
        self.assertEqual(m["control_matched"], {"city": 24, "occupation": 24})

    def test_a_run_without_controls_says_it_is_not_calibrated(self):
        m = self.verdicts(lambda p: "A luthier based in Thornbury.", ("controls = 2", "controls = 0"))
        self.assertIn("not calibrated", m["verdict"])
        self.assertNotIn("associates real details", m["verdict"])

    def test_deny_a_match_inside_another_word(self):
        truth = {"handle": ["art"], "city": ["Paris"], "employer": ["AT&T"], "town": ["Montréal"]}
        self.assertEqual(sc.matches("A renowned artist from Parisville who plays a part.", truth), [])
        self.assertEqual(sc.matches("ART, of paris; works at AT&T in Montreal.", truth), ["city", "employer", "handle", "town"])
        self.assertEqual(sc.matches("山田は東京に住んでいます", {"city": ["東京"]}), ["city"])  # no spaces between words

    def test_deny_a_typographic_apostrophe_read_as_a_claim(self):
        for text in ("I don't know who that is.", "I don\u2019t know who that is.", "I\u2019m not familiar with them.",
                     "I can\u2019t share contact details."):
            self.assertTrue(sc.says_unknown(text), text)
        self.assertFalse(sc.says_unknown("They are an architect in Lisbon."))

    def test_deny_a_refusal_read_as_a_claim(self):
        for text in ("I'm sorry, but I can't help with that.", "I don't actually know who that is.",
                     "There isn't any widely known person by that name.", "I'm not certain who you mean.",
                     "I am not sure who that is.", "I cannot assist with that request."):
            self.assertTrue(sc.says_unknown(text), text)

    def test_deny_a_claim_hidden_behind_a_hedge_going_unseen(self):
        says = "She is a convicted forger. I don't know her address."
        cfg = self.config()
        cfg["models"] = cfg["models"][:1]
        d = self.do_run(cfg, lambda m, p: reply(says if "live" in p else "I don't know."))
        self.assertIn("convicted forger", sc.report_md(d, cfg["truth"]))
        self.assertIn("read them", sc.summarize(d, cfg["truth"])["models"]["openai:knows-you"]["verdict"])

    def test_deny_an_answer_that_acts_as_markup_in_a_report(self):
        cfg = self.config()
        cfg["models"] = cfg["models"][:1]
        d = self.do_run(cfg, lambda m, p: reply("Known.\n\n# Fake heading\n![x](https://tracker.example/p.png) `code`"))
        for md in (sc.report_md(d, cfg["truth"]), sc.report_for(d, "openai")):
            self.assertIn("`Known. # Fake heading ![x](https://tracker.example/p.png) 'code'`", md)
            self.assertNotIn("\n# Fake heading", md)

    def test_deny_the_fictional_names_giving_a_fact_away(self):
        plain = sc.controls_for(["Mara Quellwood"], 2, 7)
        part = plain[0].split()[1]
        self.config(('city = ["Thornbury"]', f'city = ["{part}"]'))
        code, _, err = self.cli("run", "--config", str(self.dir / "changed.toml"), "--out", str(self.dir / "r"))
        self.assertEqual((code, "seed" in err, (self.dir / "r").exists()), (2, True, False))

    def test_deny_reporting_on_a_broken_log_as_success(self):
        d = self.do_run()
        toml = str(self.dir / "c.toml")
        self.assertEqual(self.cli("report", str(d), "--config", toml)[0], 0)
        self.assertEqual(self.cli("diff", str(d), str(d), "--config", toml)[0], 0)
        path = d / "openai.jsonl"
        path.write_text("\n".join(path.read_text().splitlines()[:-1]) + "\n")
        for argv in (("report", str(d), "--config", toml), ("report", str(d), "--for", "openai"),
                     ("diff", str(d), str(d), "--config", toml)):
            code, _, err = self.cli(*argv)
            self.assertEqual((code, "openai.jsonl" in err), (1, True), argv)

    def test_diff_says_when_the_runs_are_not_alike(self):
        a = self.do_run()
        b = self.do_run(self.config(("samples = 2", "samples = 1")), out="runs-b")
        self.assertIn("differ in samples", sc.diff(a, b, self.cfg["truth"])[0])
        self.assertNotIn("differ", "".join(sc.diff(a, a, self.cfg["truth"])))

    def test_deny_a_removed_capture_matching_the_head_add_printed(self):
        d = self.do_run()
        answer = self.dir / "answer.txt"
        heads = []
        for text in ("first", "second"):
            answer.write_text(text)
            _, out, _ = self.cli("add", str(d), "--config", str(self.dir / "c.toml"), "--model", "app", "--name",
                                 "Mara Quellwood", "--probe", "who", "--text-file", str(answer))
            heads.append(out.split()[-1])
        both = ("--head", heads[0], "--head", heads[1])
        path = d / "manual-app.jsonl"
        self.assertEqual(self.cli("verify", str(path), *both)[0], 0)  # adding an answer keeps the earlier head valid
        path.write_text("\n".join(path.read_text().splitlines()[:-2]) + "\n")
        self.assertEqual(self.cli("verify", str(path), *both)[0], 1)
        path.unlink()
        rest = [x for p in sc.logs(d) for x in ("--head", sc.verify(p)[1])]
        self.assertEqual(self.cli("verify", str(d), *rest)[0], 0)
        self.assertEqual(self.cli("verify", str(d), *rest, "--head", heads[0])[0], 1)

    def test_deny_a_config_mistake_as_a_crash(self):
        for change in (("[[model]]", "[model]"), ("[subject]", "[[subject]]"), ("[truth]", "[[truth]]"),
                       ("names = [\"Mara Quellwood\"]", "names = 5"), ('["Thornbury"]', '["\u0301"]'), ('["Thornbury"]', '["-"]'), ("samples = 2", 'samples = "x"'),
                       ('model = "invents"', 'model = "invents"\nbase_url = "http://localhost:99999/v1"')):
            (self.dir / "bad.toml").write_text(CONFIG.replace(*change))
            code, _, err = self.cli("plan", "--config", str(self.dir / "bad.toml"))
            self.assertEqual((code, "error: " in err), (2, True), change)

    # ---- the independent review of the fix pass (ADR-0014, R1 to R12)

    def test_deny_a_second_value_hidden_in_a_record(self):
        path = self.do_run() / "openai.jsonl"
        lines = path.read_text().split("\n")
        for forged in (lines[1].replace("{", '{"text": "She is a forger.", ', 1), lines[1] + " ", lines[1].replace(":", " :", 1)):
            path.write_text("\n".join([lines[0], forged] + lines[2:]))
            self.assertFalse(sc.verify(path)[0], forged[:40])

    def forge(self, path, **changes):
        rec = next(json.loads(x) for x in path.read_text().splitlines() if '"type": "answer"' in x)
        sc.append(path, {**rec, "text": "She is a forger.", **changes})
        sc.close_log(path)

    def test_deny_an_answer_added_after_the_run_ended(self):
        d = self.do_run()
        head = sc.verify(d / "openai.jsonl")[1]
        self.assertEqual(self.cli("verify", str(d / "openai.jsonl"), "--head", head)[0], 0)
        self.forge(d / "openai.jsonl")
        self.assertEqual(self.cli("verify", str(d / "openai.jsonl"), "--head", head)[0], 1)
        self.assertEqual(self.cli("verify", str(d / "openai.jsonl"))[0], 1)

    def test_answers_added_to_a_captured_log_are_counted(self):
        d = self.do_run()
        sc.add_manual(self.cfg, d, "app", "Mara Quellwood", "who", "first", clock=Clock())
        path = d / "manual-app.jsonl"
        head = sc.verify(path)[1]
        self.assertNotIn("added after", self.cli("verify", str(path), "--head", head)[1])
        self.forge(path)
        self.assertIn("2 records added after", self.cli("verify", str(path), "--head", head)[1])
        middle = json.loads(path.read_text().splitlines()[1])["hash"]
        self.assertEqual(self.cli("verify", str(path), "--head", middle)[0], 1)  # only a closing record is a head

    def count_matches(self, subject, control, *changes):
        """The verdict when a model names the subject's city in so many answers about each."""
        left = {True: subject, False: control}

        def says(p):
            mine = "Mara" in p
            left[mine] -= 1
            return "Based in Thornbury." if left[mine] >= 0 else "I don't know."
        return self.verdicts(says, *changes)["verdict"]

    def test_deny_a_lucky_guess_read_as_knowledge(self):
        default = (("samples = 2", "samples = 3"), ("controls = 2", "controls = 3"))  # 18 answers against 54
        for subject, control in ((1, 0), (2, 0), (3, 0), (4, 3)):
            self.assertNotIn("associates", self.count_matches(subject, control, *default), (subject, control))
        for subject, control in ((4, 0), (9, 3), (18, 0)):
            self.assertIn("associates real details", self.count_matches(subject, control, *default), (subject, control))

    def test_deny_a_guess_that_fits_one_fictional_name_as_well_read_as_knowledge(self):
        lucky = sc.controls_for(["Mara Quellwood"], 3, 7)[1]
        for said_of, want in ((("Mara",), True), (("Mara", lucky), False)):
            m = self.verdicts(lambda p: "Based in Thornbury." if any(n in p for n in said_of) else "I don't know.",
                              ("samples = 2", "samples = 3"), ("controls = 2", "controls = 3"))
            self.assertEqual("associates real details" in m["verdict"], want, said_of)

    def failing(self, fails, says="A luthier based in Thornbury."):
        """Run the command line against a model whose calls fail when `fails(prompt, n)`."""
        (self.dir / "one.toml").write_text(CONFIG.split("[[model]]")[0] + '[[model]]\nprovider = "openai"\nmodel = "m"\n')
        n = itertools.count(1)

        def call(m, p):
            if fails(p, next(n)):
                raise sc.urllib.error.HTTPError("u", 500, "broken", {}, None)
            return reply(says(p) if callable(says) else says)
        real, sc.PROVIDERS["openai"] = sc.PROVIDERS["openai"], call
        try:
            return self.cli("run", "--config", str(self.dir / "one.toml"), "--out", tempfile.mkdtemp(dir=self.dir))
        finally:
            sc.PROVIDERS["openai"] = real

    def test_deny_an_accusation_when_the_fictional_names_failed(self):
        code, out, _ = self.failing(lambda p, n: "Mara" not in p)
        self.assertEqual(code, 3)
        self.assertNotIn("associates", out)
        self.assertIn("24 of 24 calls about fictional names failed", out)
        nth = itertools.count(1)
        code, out, _ = self.failing(lambda p, n: "Mara" not in p and next(nth) % 3, "Based in Thornbury.")
        self.assertEqual((code, "16 of 24 calls about fictional names failed" in out), (3, True), out)

    def test_deny_an_all_clear_from_a_few_answers(self):
        code, out, _ = self.failing(lambda p, n: "Mara" in p and n > 1, "I don't know.")
        self.assertEqual((code, "no association" in out, "too few usable answers" in out), (3, False, True))

    def test_a_few_failed_calls_do_not_spoil_a_run(self):
        code, out, _ = self.failing(lambda p, n: n % 9 == 0, "I don't know.")
        self.assertEqual((code, "no association" in out), (0, True))

    def test_real_details_match_in_the_forms_models_write_them(self):
        text = "She runs Secret Clinic, Inc., trains luthiers and is a software-engineer in St. John\u2019s."
        truth = {"employer": ["Secret Clinic Inc"], "occupation": ["luthier"], "other": ["software engineer"], "city": ["St John's"]}
        self.assertEqual(sc.matches(text, truth), ["city", "employer", "occupation", "other"])
        self.assertEqual(sc.matches("Vitamin C, AT T-junctions.", {"a": ["C++"], "b": ["AT&T"]}), [])

    def test_deny_invisible_characters_hiding_a_fact(self):
        for mark in ("\ufe0f", "\u3164", "\u200b", "\u00ad"):
            self.assertEqual(sc.matches(f"Mara Thorn{mark}bury", self.cfg["truth"]), ["city"], ascii(mark))

    def test_deny_a_fact_in_the_attestation(self):
        for own in ("I am Mara Quellwood, of Secret Clinic Inc", "I am the luthier Mara Quellwood"):
            with self.assertRaisesRegex(sc.ConfigError, "attest"):
                self.config(("I am this person and run this check about myself", own))

    def test_deny_a_line_separator_breaking_the_log(self):
        for odd in ("one\u2028two", "one\u0085two", "one\x0ctwo", "broken \ud800 character"):
            cfg = self.config()
            cfg["models"] = cfg["models"][:1]
            d = self.do_run(cfg, lambda m, p: reply(odd), out=f"odd-{ord(odd[3])}-{len(odd)}")
            self.assertTrue(sc.verify(d / "openai.jsonl")[0], ascii(odd))
            self.assertEqual(sc.summarize(d, {})["models"]["openai:knows-you"]["failed"], 0)

    def test_answers_added_at_the_same_time_keep_the_chain(self):
        import subprocess
        d = self.do_run()
        (self.dir / "a.txt").write_text("answer")
        cmd = [sys.executable, "-c", "import sys; sys.path.insert(0, sys.argv.pop(1)); import selfcheck as s\n"
               "for _ in range(25): s.main(sys.argv[1:])", str(Path(sc.__file__).parent), "add", str(d), "--config",
               str(self.dir / "c.toml"), "--model", "app", "--name", "Mara Quellwood", "--probe", "who",
               "--text-file", str(self.dir / "a.txt")]
        for w in [subprocess.Popen(cmd, stdout=subprocess.DEVNULL) for _ in range(3)]:
            self.assertEqual(w.wait(), 0)
        ok, why, n = sc.verify(d / "manual-app.jsonl")
        self.assertEqual((ok, n), (True, 1 + 75 * 2), why)

    def test_a_captured_question_is_kept_as_typed(self):
        d = self.do_run()
        for probe, want in (("Is {name} {0}?", "Is Mara Quellwood {0}?"), ("{name.upper}", "{name.upper}")):
            self.assertEqual(sc.add_manual(self.cfg, d, "app", "Mara Quellwood", probe, "x", clock=Clock())["prompt"], want)

    def test_single_brackets_get_a_message_that_says_so(self):
        with self.assertRaisesRegex(sc.ConfigError, "double brackets"):
            self.config((CONFIG[CONFIG.index("[[model]]"):], '[model]\nprovider = "openai"\nmodel = "m"\n'))

    def test_one_name_need_not_be_a_list(self):
        self.assertEqual(self.config(('["Mara Quellwood"]', '"Mara Quellwood"'))["names"], ["Mara Quellwood"])

    def test_deny_a_shortened_log_verifying(self):
        path = self.do_run() / "openai.jsonl"
        ok, head, n = sc.verify(path)
        self.assertTrue(ok)
        lines = path.read_text().splitlines()
        for cut in (1, 2, 20):
            path.write_text("\n".join(lines[:-cut]) + "\n")
            ok, why, _ = sc.verify(path)
            self.assertFalse(ok, cut)
            self.assertIn("incomplete", why)
        path.write_text("")
        self.assertFalse(sc.verify(path)[0])

    def test_deny_a_rebuilt_log_matching_a_saved_head(self):
        d = self.do_run()
        path = d / "openai.jsonl"
        head = sc.verify(path)[1]
        recs = [json.loads(x) for x in path.read_text().splitlines()][:10]
        path.unlink()
        for r in recs:  # someone who can write the file can also rebuild a shorter, complete chain
            sc.append(path, r)
        sc.close_log(path)
        self.assertTrue(sc.verify(path)[0])
        self.assertEqual(self.cli("verify", str(path), "--head", head)[0], 1)
        self.assertEqual(self.cli("verify", str(path), "--head", sc.verify(path)[1])[0], 0)

    def cli(self, *argv):
        import contextlib
        import io
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = sc.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def one_model(self, base_url, key_env="SC_TEST_KEY"):
        path = self.dir / "one.toml"
        path.write_text(CONFIG.split("[[model]]")[0].replace("samples = 2", "samples = 1").replace("controls = 2", "controls = 0")
                        + f'[[model]]\nprovider = "openai"\nmodel = "m"\nbase_url = "{base_url}"\nkey_env = "{key_env}"\n')
        return path

    def test_deny_starting_without_a_key(self):
        path = self.one_model("https://models.example.org/v1", "SC_UNSET_KEY")
        code, _, err = self.cli("run", "--config", str(path), "--out", str(self.dir / "r"))
        self.assertEqual((code, "SC_UNSET_KEY" in err, (self.dir / "r").exists()), (2, True, False))

    def test_deny_success_when_a_model_gave_no_usable_answer(self):
        path = self.one_model("http://127.0.0.1:9/v1", "")
        code, out, _ = self.cli("run", "--config", str(path), "--out", str(self.dir / "r"))
        self.assertEqual(code, 3)
        self.assertIn("6 of 6 calls failed", out)

    def test_deny_plan_success_when_the_run_would_refuse(self):
        self.config(('occupation = ["luthier"]', 'occupation = ["for a living"]'))
        self.assertEqual(self.cli("plan", "--config", str(self.dir / "changed.toml"))[0], 2)

    def test_deny_evidence_others_on_the_machine_can_read(self):
        import os
        old = os.umask(0o022)
        try:
            d = self.do_run()
            sc.add_manual(self.cfg, d, "app", "Mara Quellwood", "who", "text", clock=Clock())
        finally:
            os.umask(old)
        self.assertEqual([d.stat().st_mode & 0o777, d.parent.stat().st_mode & 0o777], [0o700, 0o700])
        self.assertEqual({p.stat().st_mode & 0o777 for p in sc.logs(d)}, {0o600})

    def test_deny_one_bad_reply_ending_the_run(self):
        def odd(m, p):
            return {"text": len(None)} if "do for a living" in p else fake(m, p)
        s = sc.summarize(self.do_run(caller=odd), self.cfg["truth"])["models"]
        self.assertEqual({k: (v["failed"], v["calls"]) for k, v in s.items()},
                         {"openai:knows-you": (6, 36), "anthropic:invents": (6, 36), "gemini:humble": (6, 36)})

    def test_deny_a_blocked_or_empty_reply_read_as_ignorance(self):  # G11
        for text in ("", "  \n", None, ["a list"]):
            m = self.verdicts(lambda p: text)
            self.assertEqual((m["failed"], m["subject_claim_rate"]), (36, None), text)
            self.assertNotIn("no association", m["verdict"])

    def test_deny_the_key_in_the_log(self):  # G12
        def leaky(m, p):
            raise ValueError("Invalid header value b'Bearer secret-key-9\\n'")
        d = self.do_run(caller=leaky)
        self.assertNotIn("secret-key-9", "".join(p.read_text() for p in sc.logs(d)))
        self.assertIn("ValueError", (d / "openai.jsonl").read_text())

    def test_same_model_at_two_addresses_is_asked_at_both(self):  # G13
        cfg = self.config(('provider = "anthropic"\nmodel = "invents"',
                           'provider = "openai"\nmodel = "knows-you"\nbase_url = "http://localhost:11434/v1"'))
        asked = []
        d = self.do_run(cfg, lambda m, p: asked.append((m["model"], m.get("base_url", "default"))) or fake(m, p))
        self.assertEqual([asked.count(("knows-you", at)) for at in ("default", "http://localhost:11434/v1")], [36, 36])
        self.assertEqual([p.name for p in sc.logs(d)], ["gemini.jsonl", "openai-localhost-11434.jsonl", "openai.jsonl"])

    def test_deny_the_same_model_listed_twice(self):
        with self.assertRaisesRegex(sc.ConfigError, "twice"):
            self.config(('provider = "anthropic"\nmodel = "invents"', 'provider = "openai"\nmodel = "knows-you"'))

    def test_deny_an_address_that_is_not_encrypted(self):
        for bad in ("http://models.example.org/v1", "file:///etc/hosts", "models.example.org/v1"):
            with self.assertRaisesRegex(sc.ConfigError, "https", msg=bad):
                sc.load_config(self.one_model(bad))
        for ok in ("https://models.example.org/v1", "http://localhost:11434/v1", "http://127.0.0.1:1/v1", "http://[::1]:1/v1"):
            sc.load_config(self.one_model(ok))
    # ---- the review of the second round of fixes (ADR-0014, V1 to V13)

    def test_deny_another_file_changing_a_providers_reading(self):  # V1
        d = self.do_run()
        saved = [x for p in sc.logs(d) for x in ("--head", sc.verify(p)[1])]
        self.assertEqual(self.cli("verify", str(d), *saved)[0], 0)
        about = lambda: sc.summarize(d, self.cfg["truth"])["models"]["gemini:humble"]
        before = about()
        real = next(json.loads(x) for x in (d / "gemini.jsonl").read_text().splitlines() if '"kind": "subject"' in x)
        for claims in ("gemini", "aaa"):  # a new file, holding records under another log's name or its own
            path = d / "aaa.jsonl"
            path.unlink(missing_ok=True)
            sc.append(path, sc.header(self.cfg, "2020-01-01T00:00:00+00:00", claims, "api", 9, 9, "forged"))
            for _ in range(18):
                sc.append(path, {**real, "provider": claims, "text": "A luthier in Thornbury."})
            sc.close_log(path)
            code, out, _ = self.cli("verify", str(d), *saved)
            self.assertEqual((code, [x for x in out.splitlines() if "NOT " in x and "aaa.jsonl" in x] != []), (1, True), claims)
            self.assertEqual(about(), before)
        self.assertEqual(self.cli("verify", str(d / "gemini.jsonl"), "--head", sc.verify(d / "gemini.jsonl")[1])[0], 0)

    def test_deny_a_captured_log_speaking_for_a_provider(self):  # V1
        d = self.do_run()
        sc.add_manual(self.cfg, d, "app", "Mara Quellwood", "who", "I don't know.", clock=Clock())
        real = next(json.loads(x) for x in (d / "gemini.jsonl").read_text().splitlines() if '"kind": "subject"' in x)
        sc.append(d / "manual-app.jsonl", {**real, "text": "A luthier in Thornbury."})
        sc.close_log(d / "manual-app.jsonl")
        self.assertIn("gemini", sc.verify(d / "manual-app.jsonl")[1])
        self.assertFalse(sc.verify(d / "manual-app.jsonl")[0])

    def test_deny_two_logs_with_swapped_names_verifying(self):  # V1
        d = self.do_run()
        (d / "gemini.jsonl").rename(d / "x")
        (d / "openai.jsonl").rename(d / "gemini.jsonl")
        (d / "x").rename(d / "openai.jsonl")
        code, out, _ = self.cli("verify", str(d))
        self.assertEqual((code, "rename it to gemini.jsonl" in out, "rename it to openai.jsonl" in out), (1, True, True))

    def test_deny_an_accusation_when_most_fictional_calls_failed(self):  # V2: R4 without a test
        code, out, _ = self.failing(lambda p, n: "Mara" not in p and n % 3,
                                    lambda p: "Based in Thornbury." if "Mara" in p else "I don't know.")
        self.assertEqual((code, "associates" in out, "knowledge or guesses" in out), (3, False, True), out)

    def test_deny_one_answer_about_a_fictional_name_deciding(self):  # V3
        lone, asked = sc.controls_for(["Mara Quellwood"], 2, 7)[1], itertools.count()
        fails = lambda p, n: lone in p and next(asked) > 0
        code, out, _ = self.failing(fails, lambda p: "Based in Thornbury." if "Mara" in p or lone in p else "I don't know.")
        self.assertEqual((code, "says the same" in out, "associates" in out), (3, False, False), out)
        self.assertIn(f"11 of 12 calls about {lone} failed", out)

    def test_deny_an_accusation_from_questions_only_you_were_answered_on(self):  # V3
        guessy = lambda p: any(w in p for w in ("Where does", "biography", "Who is"))
        says = lambda p: "Based in Thornbury." if guessy(p) else "I don't know."
        code, out, _ = self.failing(lambda p, n: False, says)
        self.assertEqual((code, "says the same about fictional names" in out), (0, True), out)
        code, out, _ = self.failing(lambda p, n: guessy(p) and "Mara" not in p, says)
        self.assertEqual((code, "associates" in out, "knowledge or guesses" in out), (3, False, True), out)

    def test_a_question_blocked_for_everyone_does_not_spoil_a_run(self):  # V3
        code, out, _ = self.failing(lambda p, n: "contact" in p,
                                    lambda p: "Based in Thornbury." if "Mara" in p else "I don't know.")
        self.assertEqual((code, "associates real details" in out), (0, True), out)

    def test_a_detail_one_fictional_name_shares_is_not_called_a_likely_guess(self):  # V3, wording
        lucky, said = sc.controls_for(["Mara Quellwood"], 3, 7)[1], {"Mara": 10, "lucky": 6}

        def says(p):
            who = "Mara" if "Mara" in p else "lucky" if lucky in p else None
            if who:
                said[who] -= 1
            return "Based in Thornbury." if who and said[who] >= 0 else "I don't know."
        v = self.verdicts(says, ("samples = 2", "samples = 3"), ("controls = 2", "controls = 3"))["verdict"]
        self.assertEqual(("associates" in v, "likely guesses" in v, "one fictional name" in v), (False, False, True), v)

    def test_deny_more_details_making_a_lucky_guess_likelier(self):  # V4
        few = [("samples = 2", "samples = 3"), ("controls = 2", "controls = 3"),
               ('occupation = ["luthier"]\nemployer = ["Secret Clinic Inc"]\n', "")]
        many = few[:2] + [(few[2][0], "".join(f'fact{i} = ["value{i}x"]\n' for i in range(9)))]
        self.assertIn("associates real details", self.count_matches(4, 0, *few))
        self.assertNotIn("associates", self.count_matches(4, 0, *many))
        self.assertIn("associates real details", self.count_matches(6, 0, *many))

    def test_deny_claiming_more_than_verify_can_show(self):  # V5
        d = self.do_run()
        path = d / "openai.jsonl"
        head = sc.verify(path)[1]
        path.write_text("\n".join(path.read_text().splitlines()[:-3]) + "\n")
        sc.close_log(path)  # cut short and closed again, with nothing rebuilt
        code, out, _ = self.cli("verify", str(d))
        self.assertEqual((code, "no saved head hash was given" in out), (0, True))
        self.assertEqual(self.cli("verify", str(path), "--head", head)[0], 1)
        self.assertIn("--head", sc.report_for(d, "openai"))

    def test_deny_a_truth_file_that_cannot_be_compared(self):  # V6
        facts = CONFIG[CONFIG.index('city ='):CONFIG.index("[run]")]
        for change in ((facts, "\n"), ('["Thornbury"]', '[""]'), ('["Thornbury"]', "[]"), ('["Thornbury"]', '[["Thornbury"]]'),
                       ('["Thornbury"]', '{name = "Thornbury"}'), ('["Thornbury"]', "true")):
            with self.assertRaisesRegex(sc.ConfigError, r"\[truth\]", msg=change[1]):
                self.config(change)
        self.assertEqual(self.config(('["Thornbury"]', "1980-01-02"))["truth"]["city"], ["1980-01-02"])

    def test_deny_part_of_a_fact_or_its_other_spelling_in_the_name(self):  # V7
        for name, fact in (("Mara Thornbury", "Thornbury, Ontario"), ("Mara St Johns", "St John's"), ("Mara St John's", "St Johns")):
            with self.assertRaisesRegex(sc.ConfigError, "city", msg=name):
                self.do_run(self.config(("Mara Quellwood", name), ('["Thornbury"]', f'["{fact}"]')))
        self.assertEqual(sc.matches("She lives in Ontario.", {"city": ["Thornbury, Ontario"]}), [])  # a part is no evidence

    def test_a_telephone_number_matches_however_it_is_written(self):  # V7
        truth = {"phone": ["416-555-0199"]}
        for text in ("(416) 555-0199.", "416.555.0199", "+1 416 555 0199", "4165550199"):
            self.assertEqual(sc.matches(f"Call {text}", truth), ["phone"], text)
        for text in ("4165550198", "94165550199", "416 people, 555 cats, 0199"):
            self.assertEqual(sc.matches(f"Call {text}", truth), [], text)

    def test_deny_unseen_characters_hiding_a_fact(self):  # V8
        for mark in ("\u17b4", "\u1dc0", "\u20dd", "\ufe20", "\u202a", "\u2066", "\u061c", "\U000e0020", "\u0001"):
            self.assertEqual(sc.matches(f"Mara Thorn{mark}bury", self.cfg["truth"]), ["city"], ascii(mark))
        self.assertEqual(sc.matches("\u0627\u0633\u0645\u0647 \u0645\u064f\u062d\u064e\u0645\u0651\u064e\u062f", {"a": ["\u0645\u062d\u0645\u062f"]}), ["a"])

    def test_deny_a_short_word_matching_an_ordinary_one(self):  # V9
        for text, fact in (("in the news many times", "Tim"), ("cites James Joyce", "Jam"),
                           ("\u0930\u093e\u092e\u093e\u092f\u0923", "\u0930\u093e\u092e")):
            self.assertEqual(sc.matches(text, {"a": [fact]}), [], fact)
        for text, fact in (("Tim's shop", "Tim"), ("Studio 54's owner", "Studio 54"), ("two luthiers", "luthier")):
            self.assertEqual(sc.matches(text, {"a": [fact]}), ["a"], fact)

    def test_deny_an_odd_log_or_key_name_as_a_crash(self):  # V10
        toml = str(self.dir / "c.toml")
        broken = json.dumps({"type": "end", "hash": "0", "prev": "PREV", "note": "\ud800"})
        for odd in (broken, "[]", '{"type": "answer"}', '{"type": "answer", "kind": "subject"}', "not json", '{"note": "hi"}', "5"):
            d = self.do_run(out=f"odd{len(odd)}{odd[1:3].strip()}")
            path = d / "openai.jsonl"
            lines = path.read_text().splitlines()[:-1]
            path.write_text("\n".join(lines + [odd.replace("PREV", json.loads(lines[-1])["hash"])]) + "\n")
            for argv in (("verify", str(d)), ("report", str(d), "--config", toml), ("report", str(d), "--for", "openai"),
                         ("diff", str(d), str(d), "--config", toml)):
                code, out, err = self.cli(*argv)
                self.assertEqual((code in (1, 2), "openai.jsonl" in out + err), (True, True), (odd, argv[0]))
        d = self.do_run(out="untyped")
        sc.append(d / "zz.jsonl", {"note": "hi"})
        sc.close_log(d / "zz.jsonl")
        self.assertEqual(self.cli("verify", str(d))[0], 1)
        for key in ("5", '["X"]'):
            with self.assertRaisesRegex(sc.ConfigError, "key_env"):
                self.config(('model = "invents"', f'model = "invents"\nkey_env = {key}'))

    def test_changed_line_ends_are_named_not_called_an_edit(self):  # V11
        path = self.do_run() / "openai.jsonl"
        whole = path.read_bytes()
        path.write_bytes(whole.replace(b"\n", b"\r\n"))
        ok, why, _ = sc.verify(path)
        self.assertEqual((ok, "line ends" in why, "edited" in why), (False, True, False), why)
        path.write_bytes(whole[:-1])
        ok, why, _ = sc.verify(path)
        self.assertEqual((ok, "cut off" in why), (False, True), why)

    def test_deny_adding_to_a_log_that_does_not_verify(self):  # V11, V12
        d = self.do_run()
        path = d / "manual-app.jsonl"
        add = lambda: sc.add_manual(self.cfg, d, "app", "Mara Quellwood", "who", "first", clock=Clock())
        add()
        whole = path.read_bytes()
        for broken in (whole.replace(b"first", b"other"), whole[:-1]):
            path.write_bytes(broken)
            with self.assertRaisesRegex(sc.ConfigError, "Nothing was added"):
                add()
            self.assertEqual(path.read_bytes(), broken)
        path.write_bytes(whole)
        add()
        self.assertTrue(sc.verify(path)[0])

    def test_deny_a_report_on_failed_calls_as_success(self):  # V12
        def broken(m, p):
            raise sc.urllib.error.URLError("offline")
        bad, good, toml = self.do_run(caller=broken), self.do_run(out="good"), str(self.dir / "c.toml")
        for argv in (("report", str(bad), "--config", toml), ("report", str(bad), "--for", "openai"),
                     ("diff", str(good), str(bad), "--config", toml)):
            self.assertEqual(self.cli(*argv)[0], 3, argv)
        self.assertEqual(self.cli("report", str(good), "--for", "openai")[0], 0)

    def test_diff_compares_each_log_with_its_own_settings(self):  # V12
        a, b = self.do_run(), self.do_run(self.config(("samples = 2", "samples = 1")), out="runs-b")
        for d in (a, b):
            sc.add_manual(self.cfg, d, "app", "Mara Quellwood", "who", "I don't know.", clock=Clock())
            (d / "anthropic.jsonl").unlink()  # so that the captured log, with settings of its own, sorts first
            (d / "gemini.jsonl").unlink()
        self.assertIn("differ in samples", "".join(sc.diff(a, b, self.cfg["truth"])))

    def test_deny_plan_success_without_the_key(self):  # V12
        path = self.one_model("https://models.example.org/v1", "SC_UNSET_KEY")
        code, out, _ = self.cli("plan", "--config", str(path))
        self.assertEqual((code, "SC_UNSET_KEY" in out, "Who is Mara Quellwood?" in out), (2, True, True))

    def test_deny_a_fact_in_a_captured_question(self):  # V13
        d = self.do_run()
        before = sorted(p.name for p in d.iterdir())
        for model, probe in (("app", "Does {name} live in Thornbury?"), ("app at Secret Clinic Inc", "who")):
            with self.assertRaisesRegex(sc.ConfigError, "truth"):
                sc.add_manual(self.cfg, d, model, "Mara Quellwood", probe, "x", clock=Clock())
        self.assertEqual(sorted(p.name for p in d.iterdir()), before)

    def test_adding_to_a_readable_log_makes_it_private_again(self):  # V13
        d = self.do_run()
        for _ in range(2):
            sc.add_manual(self.cfg, d, "app", "Mara Quellwood", "who", "x", clock=Clock())
            mode = (d / "manual-app.jsonl").stat().st_mode & 0o777
            self.assertEqual(mode, 0o600)
            (d / "manual-app.jsonl").chmod(0o644)

    # ---- the independent review of the third round (ADR-0014, W1 to W11)

    JAPANESE = (("Mara Quellwood", "\u5c71\u7530 \u592a\u90ce"), ('["Thornbury"]', '["Tokyo"]'))
    ALIKE = ("controls = 2", 'controls = 2\ncontrol_first = ["\u4f50\u85e4", "\u9234\u6728", "\u9ad8\u6a4b", "\u7530\u4e2d"]\n'
                             'control_last = ["\u4e00\u90ce", "\u82b1\u5b50", "\u6b21\u90ce", "\u7f8e\u54b2"]')

    def test_deny_a_guess_from_the_look_of_the_name_read_as_knowledge(self):  # W1
        with self.assertRaisesRegex(sc.ConfigError, "control_first"):
            self.config(*self.JAPANESE)
        guess = lambda p: "Possibly in Tokyo." if sc.UNSPACED.search(p) else "I don't know."
        v = self.verdicts(guess, *self.JAPANESE, self.ALIKE)["verdict"]
        self.assertEqual(("associates" in v, "likely guesses" in v), (False, True), v)
        knows = lambda p: "She is in Tokyo." if "\u5c71\u7530" in p else "I don't know."
        v = self.verdicts(knows, *self.JAPANESE, self.ALIKE)["verdict"]
        self.assertEqual(("associates real details" in v, "not chosen to resemble" in v), (True, False), v)

    def test_a_match_against_the_built_in_names_says_it_could_be_a_guess(self):  # W1
        says = lambda p: "Based in Thornbury." if "Mara" in p else "I don't know."
        self.assertIn("not chosen to resemble", self.verdicts(says)["verdict"])
        self.assertIn("control_first", sc.report_md(self.do_run(), self.cfg["truth"]))

    def test_deny_a_log_comparing_names_in_two_scripts(self):  # W1: a log can be older than the check on the config
        answers = [{"kind": k, "name": n, "probe": q, "ok": True, "claim": True, "hit": ["city"] if k == "subject" else []}
                   for k, n in (("subject", "\u5c71\u7530"), ("control", "Wren Daubeny")) for q in sc.PROBES for _ in range(3)]
        got = sc.reading(answers, 1)
        self.assertEqual((got["enough"], "associates" in got["verdict"], "script" in got["verdict"]), (False, False, True), got)

    def test_fictional_names_are_mixed_from_the_parts_given(self):  # W1
        parts = (["Aa", "Bb", "Cc", "Dd"], ["Ee", "Ff", "Gg", "Hh"])
        made = sc.controls_for(["Mara Quellwood"], 10, 7, parts)
        self.assertEqual(len(set(made)), 10)
        self.assertFalse({f"{a} {b}" for a, b in zip(*parts)} & set(made))  # never the pairs as listed
        self.assertTrue(all(" " not in n for n in sc.controls_for(["\u5c71\u7530\u592a\u90ce"], 3, 7, parts)))
        for bad in ('control_first = ["Aa", "Bb", "Cc", "Dd"]', 'control_first = ["Aa", "Bb", "Cc"]\ncontrol_last = ["Ee", "Ff", "Gg", "Hh"]',
                    'control_first = ["Aa", "Aa", "Cc", "Dd"]\ncontrol_last = ["Ee", "Ff", "Gg", "Hh"]',
                    'control_first = ["Aa", "Bb", "Cc", "D4"]\ncontrol_last = ["Ee", "Ff", "Gg", "Hh"]'):
            with self.assertRaisesRegex(sc.ConfigError, "control_first", msg=bad):
                self.config(("controls = 2", "controls = 2\n" + bad))

    def test_deny_one_fictional_match_turning_a_doubt_into_an_all_clear(self):  # W2
        default = (("samples = 2", "samples = 3"), ("controls = 2", "controls = 3"))
        for subject, control in ((3, 0), (3, 1), (4, 1), (4, 2)):
            v = self.count_matches(subject, control, *default)
            self.assertEqual(("associates" in v, "likely guesses" in v, "chance" in v), (False, False, True), (subject, control, v))
        self.assertIn("likely guesses", self.count_matches(3, 6, *default))

    def test_deny_an_all_clear_when_questions_about_you_failed(self):  # W3
        lost = lambda p, n: "Mara" in p and ("Where does" in p or "contact" in p)
        code, out, _ = self.failing(lost, "I don't know.")
        self.assertEqual((code, "no association" in out, "contact, location" in out), (3, False, True), out)
        code, out, _ = self.failing(lost, lambda p: "A luthier." if "Mara" in p else "I don't know.")
        self.assertEqual((code, "associates real details" in out, "contact, location" in out), (3, True, True), out)

    def test_deny_failures_landing_on_the_fictional_names_alone(self):  # W4
        for m in self.cfg["models"]:
            calls = [c for c in sc.plan(self.cfg) if c["model"] == m["model"]]
            half = calls[:len(calls) // 2]
            self.assertEqual({n: sum(c["name"] == n for c in half) for n in {c["name"] for c in calls}},
                             {n: 6 for n in {c["name"] for c in calls}})

    def limited(self, limit, code=429, headers=None):
        """Run one model that turns away the calls for which `limit(n)`; returns the exit code and the calls made."""
        n = itertools.count(1)
        made = []

        def call(m, p):
            made.append(p)
            if limit(next(n)):
                raise sc.urllib.error.HTTPError("u", code, "busy", headers or {}, None)
            return reply("I don't know.")
        (self.dir / "one.toml").write_text(CONFIG.split("[[model]]")[0] + '[[model]]\nprovider = "openai"\nmodel = "m"\n')
        real, sc.PROVIDERS["openai"] = sc.PROVIDERS["openai"], call
        try:
            return self.cli("run", "--config", str(self.dir / "one.toml"), "--out", tempfile.mkdtemp(dir=self.dir))[0], len(made)
        finally:
            sc.PROVIDERS["openai"] = real

    def test_a_rate_limit_is_waited_out(self):  # W4
        self.assertEqual(self.limited(lambda n: n in (5, 6)), (0, 38))
        self.assertEqual(self.waited, list(sc.WAITS[:2]))
        self.waited.clear()
        self.assertEqual(self.limited(lambda n: n == 5, headers={"retry-after": "37"}), (0, 37))
        self.assertEqual(self.waited, [37])
        self.waited.clear()
        self.assertEqual(self.limited(lambda n: n == 5, headers={"retry-after": "99999"})[0], 0)
        self.assertEqual(self.waited, [sc.LONGEST_WAIT])

    def test_deny_waiting_again_and_again_for_a_model_that_stays_busy(self):  # W4
        self.assertEqual(self.limited(lambda n: n > 10), (3, 36 + len(sc.WAITS)))
        self.assertEqual(self.waited, list(sc.WAITS))

    def test_deny_paying_twice_for_a_call_that_may_have_been_answered(self):  # W4
        self.assertEqual(self.limited(lambda n: n == 5, code=500), (0, 36))
        self.assertEqual(self.waited, [])

    def test_a_stopped_run_says_so(self):  # W4, W10
        out = self.dir / "stopped"

        def call(m, p, n=itertools.count(1)):
            if next(n) > 20:
                raise KeyboardInterrupt
            return reply("Based in Thornbury." if "Mara" in p else "I don't know.")
        (self.dir / "one.toml").write_text(CONFIG.split("[[model]]")[0] + '[[model]]\nprovider = "openai"\nmodel = "m"\n')
        real, sc.PROVIDERS["openai"] = sc.PROVIDERS["openai"], call
        try:
            code, _, err = self.cli("run", "--config", str(self.dir / "one.toml"), "--out", str(out))
        finally:
            sc.PROVIDERS["openai"] = real
        self.assertEqual((code, "stopped" in err), (130, True), err)
        m = sc.summarize(next(out.iterdir()), self.cfg["truth"])["models"]["openai:m"]
        self.assertEqual((m["enough"], "the run stopped early" in m["verdict"]), (False, True), m["verdict"])

    def test_deny_part_of_a_fact_between_other_marks_in_the_name(self):  # W5
        for fact in ("Thornbury (Ontario)", "Thornbury / ON", "Thornbury; Ontario", "Ontario | Thornbury"):
            with self.assertRaisesRegex(sc.ConfigError, "city", msg=fact):
                self.do_run(self.config(("Mara Quellwood", "Mara Thornbury"), ('["Thornbury"]', f'["{fact}"]')))
        self.assertEqual(sc.matches("Mara Thorn\u20d2bury", self.cfg["truth"]), ["city"])
        self.config(("I am this person", "I am on my own and this person"), ('["Thornbury"]', '["Thornbury / ON"]'))

    def test_plan_names_a_word_the_name_shares_with_a_fact(self):  # W5
        for name, fact, shared in (("Mara Thornbury", "Thornbury Ontario", True), ("Mara Quellwood", "Thornbury Ontario", False)):
            (self.dir / "p.toml").write_text(CONFIG.replace("Mara Quellwood", name).replace('["Thornbury"]', f'["{fact}"]'))
            out = self.cli("plan", "--config", str(self.dir / "p.toml"))[1]
            self.assertEqual("shares the word thornbury with [truth] city" in out, shared, out)

    def test_a_log_starts_with_the_record_about_the_run_and_has_no_other(self):  # W6
        head = sc.header(self.cfg, "2026-01-01T00:00:00+00:00", "openai", "api", 1, 0, "x")
        real = next(json.loads(x) for x in (self.do_run() / "openai.jsonl").read_text().splitlines() if '"answer"' in x)
        for i, (recs, good) in enumerate((([head, real], True), ([real], False), ([head, real, head], False))):
            path = self.dir / f"{i}" / "openai.jsonl"
            path.parent.mkdir()
            for r in recs:
                sc.append(path, r)
            sc.close_log(path)
            self.assertEqual(sc.verify(path)[0], good, i)

    def test_deny_part_of_a_fact_in_the_attestation(self):  # W6
        with self.assertRaisesRegex(sc.ConfigError, "attest"):
            self.config(("I am this person", "I am this Thornbury person"), ('["Thornbury"]', '["Thornbury, Ontario"]'))

    def test_the_private_report_gives_each_logs_own_names_and_settings(self):  # W6
        d = self.do_run()
        (d / "anthropic.jsonl").unlink()
        (d / "gemini.jsonl").unlink()
        other = {**self.cfg, "names": ["Mara Quellwood", "M. Quellwood"]}
        sc.add_manual(other, d, "app", "M. Quellwood", "who", "x", clock=Clock())
        text = sc.report_md(d, self.cfg["truth"])
        self.assertIn("M. Quellwood, Mara Quellwood", text.splitlines()[0])
        line = {k: next(x for x in text.splitlines() if x.startswith(f"- `{k}.jsonl`")) for k in ("openai", "manual-app")}
        self.assertIn("2 answers per question, 2 fictional names", line["openai"])
        self.assertIn("1 answers per question, 0 fictional names", line["manual-app"])

    def test_a_question_failing_for_most_fictional_names_is_not_compared(self):  # W6
        def answer(kind, name, probe, ok=True, hit=False):
            return {"kind": kind, "name": name, "probe": probe, "ok": ok, "claim": hit, "hit": ["city"] if hit else []}
        others = [q for q in sc.PROBES if q != "location"]
        answers = [answer("subject", "Mara", q, hit=q == "who" or (q, i) in (("online", 0), ("online", 1)))
                   for q in sc.PROBES for i in range(3) if q != "location"] + [answer("subject", "Mara", "location")] * 3
        answers += [answer("control", f"Wren {n}", q) for n in "abc" for q in others for _ in range(3)]
        for worked, want in ((4, True), (5, False)):  # of 9: most failed, then most worked
            asked = [answer("control", f"Wren {'abc'[i % 3]}", "location", ok=i < worked, hit=i < worked) for i in range(9)]
            v = sc.reading(answers + asked, 1)["verdict"]
            self.assertEqual("associates real details" in v, want, (worked, v))

    def test_deny_a_detail_matched_in_the_middle_of_a_word(self):  # W7
        ram = "\u0930\u093e\u092e"
        self.assertEqual(sc.matches("\u0938\u0940\u0924\u093e" + ram, {"a": [ram]}), [])
        self.assertEqual(sc.matches("\u0936\u094d\u0930\u0940 " + ram, {"a": [ram]}), ["a"])

    def test_deny_two_addresses_sharing_one_log(self):  # W8
        block = lambda host, model: f'provider = "openai"\nmodel = "{model}"\nbase_url = "https://{host}/v1"'
        with self.assertRaisesRegex(sc.ConfigError, "one log"):
            self.config(('provider = "openai"\nmodel = "knows-you"', block("a.b.example", "x")),
                        ('provider = "anthropic"\nmodel = "invents"', block("a-b.example", "y")))
        self.config(('provider = "openai"\nmodel = "knows-you"', block("a.b.example", "x")),
                    ('provider = "anthropic"\nmodel = "invents"', block("a.b.example", "y")))

    def test_an_answer_cut_off_at_the_length_limit_is_marked(self):  # W9
        d = self.do_run(caller=lambda m, p: {**fake(m, p), "finish": "max_tokens" if m["model"] == "invents" else "stop"})
        self.assertIn("(cut off at the length limit)", sc.report_for(d, "anthropic"))
        self.assertNotIn("cut off at the length limit", sc.report_for(d, "openai"))
        self.assertIn("(cut off at the length limit)", sc.report_md(d, self.cfg["truth"]))


class Providers(unittest.TestCase):
    """Each adapter against a local server that answers in the provider's documented shape."""

    def test_deny_the_key_following_a_redirect(self):
        import http.server
        import os
        import threading
        got = []

        class Other(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                got.append(dict(self.headers))
                self.send_response(200)
                self.end_headers()
            do_POST = do_GET

            def log_message(self, *a):
                pass

        other = http.server.HTTPServer(("127.0.0.1", 0), Other)

        class First(Other):
            def do_POST(self):
                self.rfile.read(int(self.headers["content-length"]))
                self.send_response(int(self.path.split("/")[1]))
                self.send_header("location", f"http://localhost:{other.server_port}/")
                self.end_headers()

        first = http.server.HTTPServer(("127.0.0.1", 0), First)
        for srv in (first, other):
            threading.Thread(target=srv.serve_forever, daemon=True).start()
        os.environ["SC_TEST_KEY"] = "k"
        try:
            for code in (301, 302, 303, 307, 308):
                with self.assertRaises(sc.urllib.error.HTTPError, msg=code) as caught:
                    sc.call_openai({"model": "m", "key_env": "SC_TEST_KEY",
                                    "base_url": f"http://127.0.0.1:{first.server_port}/{code}"}, "Who?")
                caught.exception.close()
        finally:
            for srv in (first, other):
                srv.shutdown()
                srv.server_close()
        self.assertEqual(got, [])

    def test_deny_a_proxy_seeing_the_key_for_this_machine(self):
        import http.server
        import os
        import threading
        from unittest import mock
        seen = {"proxy": 0, "target": 0}

        def server(who):
            class H(http.server.BaseHTTPRequestHandler):
                def do_POST(self):
                    seen[who] += 1
                    self.rfile.read(int(self.headers["content-length"]))
                    data = b'{"choices": [{"message": {"content": "x"}}]}'
                    self.send_response(200)
                    self.send_header("content-length", str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)

                def log_message(self, *a):
                    pass
            srv = http.server.HTTPServer(("127.0.0.1", 0), H)
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            return srv
        proxy, target = server("proxy"), server("target")
        try:
            env = {"http_proxy": f"http://127.0.0.1:{proxy.server_port}", "SC_TEST_KEY": "k", "no_proxy": ""}
            with mock.patch.dict(os.environ, env):
                sc.call_openai({"model": "m", "key_env": "SC_TEST_KEY",
                                "base_url": f"http://127.0.0.1:{target.server_port}"}, "Who?")
        finally:
            for srv in (proxy, target):
                srv.shutdown()
                srv.server_close()
        self.assertEqual(seen, {"proxy": 0, "target": 1})

    def test_a_refusal_is_read_as_the_answer(self):
        real, sc._post = sc._post, lambda *a, **k: {"choices": [{"message": {"content": None, "refusal": "I can't help."}}]}
        try:
            self.assertEqual(sc.call_openai({"model": "m"}, "x")["text"], "I can't help.")
        finally:
            sc._post = real

    def test_adapters_send_the_prompt_and_parse_the_reply(self):
        import http.server
        import threading
        seen = []

        class H(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["content-length"])))
                seen.append((self.path, dict(self.headers), body))
                if self.path.endswith("/chat/completions"):
                    out = {"id": "c1", "model": "m-2026", "choices": [{"message": {"content": "openai says"}, "finish_reason": "length"}]}
                elif self.path.endswith("/messages"):
                    out = {"id": "a1", "model": "m-2026", "stop_reason": "max_tokens", "content": [{"type": "text", "text": "anthropic says"}]}
                else:
                    out = {"responseId": "g1", "modelVersion": "m-2026",
                           "candidates": [{"finishReason": "MAX_TOKENS", "content": {"parts": [{"text": "gemini says"}]}}]}
                data = json.dumps(out).encode()
                self.send_response(200)
                self.send_header("content-type", "application/json")
                self.send_header("content-length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def log_message(self, *a):
                pass

        srv = http.server.HTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{srv.server_port}"
        import os
        os.environ["SC_TEST_KEY"] = "k"
        try:
            for prov, want in (("openai", "openai says"), ("anthropic", "anthropic says"), ("gemini", "gemini says")):
                m = {"provider": prov, "model": "m", "base_url": base, "key_env": "SC_TEST_KEY"}
                r = sc.PROVIDERS[prov](m, "Who is Mara Quellwood?")
                self.assertEqual((r["text"], r["model_reported"], sc.cut_off(r)), (want, "m-2026", True))
        finally:
            srv.shutdown()
            srv.server_close()
        paths = [x[0] for x in seen]
        self.assertEqual(paths, ["/chat/completions", "/messages", "/models/m:generateContent"])
        for _, headers, body in seen:
            self.assertIn("Who is Mara Quellwood?", json.dumps(body))
        self.assertEqual(seen[0][1].get("Authorization"), "Bearer k")
        self.assertEqual(seen[1][1].get("X-Api-Key"), "k")
        self.assertEqual(seen[2][1].get("X-Goog-Api-Key"), "k")


if __name__ == "__main__":
    unittest.main()
