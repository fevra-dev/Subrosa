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

    def tearDown(self):
        self.tmp.cleanup()

    def do_run(self, cfg=None):
        return sc.run(cfg or self.cfg, self.dir / "runs", caller=fake, clock=Clock())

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
        d = self.do_run()
        log = (d / "log.jsonl").read_text()
        self.assertNotIn("Secret Clinic Inc", log)  # never said by any model, so it must appear nowhere
        self.assertIn('"truth_labels": ["city", "employer", "occupation"]', log)

    def test_deny_edited_log_verifying(self):
        d = self.do_run()
        path = d / "log.jsonl"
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
        s = sc.summarize(self.do_run() / "log.jsonl")["models"]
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
        self.assertEqual(rec["matched"], ["city"])
        self.assertTrue(sc.verify(d / "log.jsonl")[0])
        with self.assertRaisesRegex(sc.ConfigError, "subject"):
            sc.add_manual(self.cfg, d, "app", "Someone Else", "who", "text")

    def test_report_names_the_head_hash_and_never_the_truth_file(self):
        d = self.do_run()
        ok, head, _ = sc.verify(d / "log.jsonl")
        md = sc.report_md(d)
        self.assertIn(head, md)
        self.assertNotIn("Secret Clinic Inc", md)

    def test_failed_calls_are_logged_not_counted(self):
        def broken(m, p):
            raise sc.urllib.error.URLError("offline")
        d = sc.run(self.cfg, self.dir / "runs2", caller=broken, clock=Clock())
        recs = [json.loads(x) for x in (d / "log.jsonl").read_text().splitlines()]
        self.assertTrue(all(r["error"] for r in recs[1:]))
        self.assertEqual(sc.summarize(d / "log.jsonl")["models"], {})

    def test_diff_shows_change_between_runs(self):
        a = self.do_run()
        def forgot(m, p):
            return {"text": "I don't know who that is.", "model_reported": "", "response_id": ""}
        b = sc.run(self.cfg, self.dir / "runs3", caller=forgot, clock=Clock())
        lines = sc.diff(a, b)
        knows = next(x for x in lines if x.startswith("openai:knows-you"))
        self.assertIn("claim rate 1.0 -> 0.0", knows)

    def test_init_never_overwrites(self):
        p = self.dir / "new.toml"
        self.assertEqual(sc.main(["init", str(p)]), 0)
        self.assertEqual(p.stat().st_mode & 0o777, 0o600)
        self.assertEqual(sc.main(["init", str(p)]), 2)
        with self.assertRaisesRegex(sc.ConfigError, "template name"):
            sc.load_config(p)


class Providers(unittest.TestCase):
    """Each adapter against a local server that answers in the provider's documented shape."""

    def test_adapters_send_the_prompt_and_parse_the_reply(self):
        import http.server
        import threading
        seen = []

        class H(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["content-length"])))
                seen.append((self.path, dict(self.headers), body))
                if self.path.endswith("/chat/completions"):
                    out = {"id": "c1", "model": "m-2026", "choices": [{"message": {"content": "openai says"}}]}
                elif self.path.endswith("/messages"):
                    out = {"id": "a1", "model": "m-2026", "content": [{"type": "text", "text": "anthropic says"}]}
                else:
                    out = {"responseId": "g1", "modelVersion": "m-2026",
                           "candidates": [{"content": {"parts": [{"text": "gemini says"}]}}]}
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
                self.assertEqual((r["text"], r["model_reported"]), (want, "m-2026"))
        finally:
            srv.shutdown()
        paths = [x[0] for x in seen]
        self.assertEqual(paths, ["/chat/completions", "/messages", "/models/m:generateContent"])
        for _, headers, body in seen:
            self.assertIn("Who is Mara Quellwood?", json.dumps(body))
        self.assertEqual(seen[0][1].get("Authorization"), "Bearer k")
        self.assertEqual(seen[1][1].get("X-Api-Key"), "k")
        self.assertEqual(seen[2][1].get("X-Goog-Api-Key"), "k")


if __name__ == "__main__":
    unittest.main()
