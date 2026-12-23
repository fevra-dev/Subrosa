"""ADR-0000 index check (tools/validate.py, check 6)."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import validate  # noqa: E402

GOOD_INDEX = """# ADR-0000 — Instructions for Agents

## Index

### Written (a file in this directory)
- 0001 — Zero-Trust Dependencies
- 0004 — Structured-Cell Taxonomy

### Reserved (held by a written ADR)
- 0003 — System-scoped primitives

### Planned (a rule adopted here, not yet written up as its own ADR)
- 0005 — Fail closed
- 0017 — Secret handling & zeroization

Next free number: 0018
"""


def make(index: str, files: dict[str, str]) -> Path:
    d = Path(tempfile.mkdtemp())
    (d / "0000-adr-instructions-for-agents.md").write_text(index)
    for name, title in files.items():
        (d / name).write_text(f"# ADR-{name[:4]} — {title}\n\nbody\n")
    return d


GOOD_FILES = {
    "0001-zero-trust-dependencies.md": "Zero-Trust Dependencies",
    "0004-structured-cell-taxonomy.md": "Structured-Cell Taxonomy",
}


class AdrIndex(unittest.TestCase):
    def test_matching_index_passes(self):
        self.assertEqual(validate.adr_index_errors(make(GOOD_INDEX, GOOD_FILES)), [])

    def test_deny_planned_number_that_has_a_file(self):
        # The 2026-12-13 collision: 0004 planned as secret handling, while
        # adr/0004-structured-cell-taxonomy.md exists.
        index = GOOD_INDEX.replace("- 0004 — Structured-Cell Taxonomy\n", "").replace(
            "- 0017 — Secret handling", "- 0004 — Secret handling")
        errs = validate.adr_index_errors(make(index, GOOD_FILES))
        self.assertTrue(any("0004-structured-cell-taxonomy.md is not under 'Written'" in e
                            and "planned" in e for e in errs), errs)

    def test_deny_number_listed_twice(self):
        index = GOOD_INDEX.replace("- 0017 — Secret", "- 0004 — Secret")
        errs = validate.adr_index_errors(make(index, GOOD_FILES))
        self.assertTrue(any("0004 is listed twice" in e for e in errs), errs)

    def test_deny_unlisted_new_adr(self):
        files = dict(GOOD_FILES, **{"0018-new-thing.md": "New thing"})
        errs = validate.adr_index_errors(make(GOOD_INDEX, files))
        self.assertTrue(any("0018-new-thing.md is not under 'Written'" in e for e in errs), errs)

    def test_deny_title_drift(self):
        files = dict(GOOD_FILES, **{"0004-structured-cell-taxonomy.md": "Something else"})
        errs = validate.adr_index_errors(make(GOOD_INDEX, files))
        self.assertTrue(any("index title for 0004" in e for e in errs), errs)

    def test_deny_written_entry_without_file(self):
        files = {"0001-zero-trust-dependencies.md": "Zero-Trust Dependencies"}
        errs = validate.adr_index_errors(make(GOOD_INDEX, files))
        self.assertTrue(any("lists 0004 as written but there is no" in e for e in errs), errs)

    def test_deny_stale_next_free(self):
        index = GOOD_INDEX.replace("Next free number: 0018", "Next free number: 0017")
        errs = validate.adr_index_errors(make(index, GOOD_FILES))
        self.assertTrue(any("next free number 0017 is already taken" in e for e in errs), errs)

    def test_repo_index_is_consistent(self):
        self.assertEqual(validate.adr_index_errors(validate.ROOT / "adr"), [])


if __name__ == "__main__":
    unittest.main()
