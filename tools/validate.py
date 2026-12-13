#!/usr/bin/env python3
"""Subrosa repo validator — enforces the suite's own integrity rules.

Checks (stdlib only, no dependencies):
  1. Cross-references: every backticked `*.md` path in README, skills/, and
     taxonomy/ must resolve — repo-relative, file-relative, or (inside a
     skill) skill-root-relative, per the suite's path conventions.
  2. Skill frontmatter: every skills/<name>/SKILL.md carries YAML frontmatter
     with `name:` matching its directory and a non-empty `description:`.
  3. Currency Protocol: every taxonomy record carries a `Current as of` date
     (derived artifacts, stubs, and HISTORICAL records are exempt); records
     older than one quarter are reported as STALE (warning — statutes rot,
     builds shouldn't break by clock).
  4. [UNVERIFIED] census: per-file counts, reported for drift tracking.
  5. Structured cells (ADR-0004): taxonomy/data/*.toml validates against
     taxonomy/schema.toml and each generated record page matches its data.
  6. ADR index (ADR-0000): every adr/NNNN-*.md is listed under "Written"
     with its own title, every number appears once, reserved and planned
     numbers have no file, and "Next free number" is above all of them.

Exit 1 on structural failures (broken refs, bad frontmatter, missing
Current-as-of). Staleness and the census are informational.
"""
import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF = re.compile(r"`([A-Za-z0-9._/-]+\.md)`")
STALE_DAYS = 92  # one quarter, per the Currency Protocol
CURRENCY_EXEMPT = {  # derived artifacts, stubs, historical records
    "regulatory-taxonomy--floor.md",
    "regulatory-taxonomy--floor-computed.md",
    "regulatory-taxonomy--conflicts.md",
    "regulatory-taxonomy--arch-rollup.md",
    "regulatory-taxonomy--stubs.md",
    "regulatory-taxonomy--vn-pdpd.md",
}

failures: list[str] = []
warnings: list[str] = []


def check_references() -> int:
    checked = 0
    files = [ROOT / "README.md", ROOT / "NAMING.md"]
    files += sorted(ROOT.glob("skills/**/*.md")) + sorted(ROOT.glob("taxonomy/*.md"))
    files += sorted(ROOT.glob("examples/*.md"))
    files += sorted(ROOT.glob("kits/**/*.md"))
    for md in files:
        rel = md.relative_to(ROOT)
        for m in REF.finditer(md.read_text()):
            ref = m.group(1)
            if "*" in ref:
                continue
            candidates = [ROOT / ref, md.parent / ref]
            if ref.startswith("--"):  # taxonomy sibling shorthand
                candidates.append(md.parent / ("regulatory-taxonomy" + ref))
            if rel.parts[0] == "skills":  # skill-root-relative convention
                candidates.append(ROOT / rel.parts[0] / rel.parts[1] / ref)
            checked += 1
            if not any(c.exists() for c in candidates):
                failures.append(f"broken ref in {rel}: `{ref}`")
    return checked


def check_frontmatter() -> int:
    n = 0
    for skill_dir in sorted((ROOT / "skills").iterdir()):
        if not skill_dir.is_dir():
            continue
        n += 1
        skill = skill_dir / "SKILL.md"
        if not skill.exists():
            failures.append(f"{skill_dir.name}: missing SKILL.md")
            continue
        head = skill.read_text().split("---")
        if len(head) < 3:
            failures.append(f"{skill_dir.name}: no frontmatter block")
            continue
        fm = head[1]
        name = re.search(r"^name:\s*(\S+)", fm, re.M)
        desc = re.search(r"^description:\s*(.+)", fm, re.M)
        if not name or name.group(1) != skill_dir.name:
            failures.append(f"{skill_dir.name}: frontmatter name mismatch")
        if not desc or not desc.group(1).strip():
            failures.append(f"{skill_dir.name}: missing description")
    return n


def check_currency() -> int:
    today = datetime.date.today()
    n = 0
    for rec in sorted(ROOT.glob("taxonomy/regulatory-taxonomy--*.md")):
        if rec.name in CURRENCY_EXEMPT:
            continue
        n += 1
        text = rec.read_text()
        line = next((l for l in text.splitlines() if "urrent as of" in l), None)
        if line is None:
            failures.append(f"{rec.name}: no 'Current as of' header (Currency Protocol rule 1)")
            continue
        m = re.search(r"20\d\d-\d\d-\d\d", line)
        if not m:
            failures.append(f"{rec.name}: 'Current as of' has no parseable date")
            continue
        age = (today - datetime.date.fromisoformat(m.group(0))).days
        if age > STALE_DAYS:
            warnings.append(f"STALE ({age}d): {rec.name} — re-check before advisory use")
    return n


def check_code() -> int:
    """ADR-0002 enforcement for the code/ Rust reference layer.

    (a) each crate's lib.rs cites a resolving taxonomy record + has # Preconditions
    (b) every Cargo.lock package (transitive included) is in ALLOWED-DEPS.md,
        and each allowed package's row carries a non-empty justification
    (c) each crate has >=1 deny_* negative test (presence only; substance is a
        human review-gate per grill F5)
    """
    code = ROOT / "code"
    if not code.exists():
        return 0
    crates = sorted((code / "crates").glob("*/src/lib.rs"))
    workspace_names = {c.parent.parent.name for c in crates}

    # (b) lockfile ⊆ allowlist
    lock = code / "Cargo.lock"
    allow = code / "ALLOWED-DEPS.md"
    if lock.exists() and allow.exists():
        lock_pkgs = set(re.findall(r'^name = "([^"]+)"', lock.read_text(), re.M))
        third_party = sorted(lock_pkgs - workspace_names)
        allow_text = allow.read_text()
        allow_lines = allow_text.splitlines()
        for pkg in third_party:
            row = next((l for l in allow_lines if f"`{pkg}`" in l), None)
            if row is None:
                failures.append(f"code: lockfile package `{pkg}` not in ALLOWED-DEPS.md (ADR-0002 F4)")
                continue
            # Drop the empty cells flanking the leading/trailing pipes.
            cells = [c.strip() for c in row.split("|")]
            cells = [c for c in cells if c]
            if len(cells) < 2 or not cells[-1]:
                failures.append(f"code: ALLOWED-DEPS row for `{pkg}` has empty justification (ADR-0002 F9)")
    elif lock.exists() != allow.exists():
        failures.append("code: Cargo.lock and ALLOWED-DEPS.md must both be present")

    # (a) + (c) per crate
    for lib in crates:
        crate = lib.parent.parent.name
        text = lib.read_text()
        cited = re.findall(r"`(taxonomy/regulatory-taxonomy--[A-Za-z0-9._/-]+\.md)`", text)
        if not any((ROOT / c).exists() for c in cited):
            failures.append(f"code/{crate}: lib.rs cites no resolving taxonomy record (ADR-0002 rule 2)")
        if "# Preconditions" not in text:
            failures.append(f"code/{crate}: lib.rs missing `# Preconditions` section (ADR-0002 rule 2)")
        if not re.search(r"fn deny_\w+", text):
            failures.append(f"code/{crate}: no `deny_*` negative test (ADR-0002 rule 3)")

    # (d) best-effort F9 coupling warning on the last commit
    import subprocess
    try:
        changed = subprocess.run(
            ["git", "show", "--name-only", "--format=", "HEAD"],
            cwd=ROOT, capture_output=True, text=True, timeout=10,
        ).stdout.split()
        enforce = {"code/ALLOWED-DEPS.md", "code/.semgrep.yml", "code/Cargo.lock", "tools/validate.py"}
        touched_enforce = enforce & set(changed)
        touched_src = any(f.startswith("code/crates/") and f.endswith(".rs") for f in changed)
        if touched_enforce and touched_src:
            warnings.append(
                f"F9: last commit changed enforcement files {sorted(touched_enforce)} "
                f"alongside crate source — review the coupling"
            )
    except Exception:
        pass  # git unavailable / shallow clone — warning is best-effort

    return len(crates)


def check_data() -> int:
    """ADR-0004: structured-cell records validate against taxonomy/schema.toml,
    and every generated record page matches its data file (no hand edits)."""
    sys.path.insert(0, str(ROOT / "tools"))
    import subrosa
    errs, warns, recs, schema = subrosa.check_all(datetime.date.today())
    failures.extend(f"data: {e}" for e in errs)
    # STALE is already reported from the generated page by check_currency().
    warnings.extend(f"data: {w}" for w in warns if not w.startswith("STALE"))
    if not errs:
        for rid in subrosa.stale_renders(recs, schema):
            failures.append(f"data: regulatory-taxonomy--{rid}.md differs from its data file "
                            f"- run `python3 tools/subrosa.py render` (ADR-0004)")
    return len(recs)


ADR_FILE = re.compile(r"^(\d{4})-[a-z0-9-]+\.md$")
ADR_ENTRY = re.compile(r"^- (\d{4}) — (.+?)\s*$")
ADR_H1 = re.compile(r"^# ADR-(\d{4}) — (.+?)\s*$")


def adr_index_errors(adr_dir: Path) -> list[str]:
    """ADR-0000: the index lists every number exactly once and matches the files."""
    errs: list[str] = []
    index_path = adr_dir / "0000-adr-instructions-for-agents.md"
    lines = index_path.read_text().splitlines()
    try:
        start = lines.index("## Index")
    except ValueError:
        return ["adr: ADR-0000 has no '## Index' section"]
    section, entries, next_free = None, [], None
    for line in lines[start + 1:]:
        if line.startswith("## "):
            break
        if line.startswith("### "):
            head = line[4:].lower()
            section = next((k for k in ("written", "reserved", "planned") if head.startswith(k)), None)
            continue
        m = re.match(r"^Next free number: (\d{4})\s*$", line)
        if m:
            next_free = int(m.group(1))
        m = ADR_ENTRY.match(line)
        if m and section:
            entries.append((section, m.group(1), m.group(2)))
    seen: dict[str, str] = {}
    for section, num, _ in entries:
        if num in seen:
            errs.append(f"adr: {num} is listed twice in the ADR-0000 index ({seen[num]} and {section})")
        seen[num] = section
    files: dict[str, Path] = {}
    for f in sorted(adr_dir.glob("*.md")):
        m = ADR_FILE.match(f.name)
        if not m or m.group(1) == "0000":
            continue
        if m.group(1) in files:
            errs.append(f"adr: two files share number {m.group(1)}")
        files[m.group(1)] = f
    written = {num: title for section, num, title in entries if section == "written"}
    for num, f in files.items():
        h1 = next((ADR_H1.match(l) for l in f.read_text().splitlines() if l.startswith("# ")), None)
        if not h1 or h1.group(1) != num:
            errs.append(f"adr: {f.name} does not start with '# ADR-{num} — <title>'")
            continue
        if num not in written:
            where = seen.get(num)
            errs.append(f"adr: {f.name} is not under 'Written' in the ADR-0000 index"
                        + (f" (it is listed as {where})" if where else ""))
        elif written[num] != h1.group(2):
            errs.append(f"adr: index title for {num} is '{written[num]}' but the file says '{h1.group(2)}'")
    for num in written:
        if num not in files:
            errs.append(f"adr: index lists {num} as written but there is no adr/{num}-*.md")
    if next_free is None:
        errs.append("adr: ADR-0000 index has no 'Next free number: NNNN' line")
    elif seen and next_free <= max(int(n) for n in seen):
        errs.append(f"adr: next free number {next_free:04d} is already taken")
    return errs


def check_adrs() -> int:
    failures.extend(adr_index_errors(ROOT / "adr"))
    return len(list((ROOT / "adr").glob("[0-9][0-9][0-9][0-9]-*.md")))


def census() -> None:
    total = 0
    rows = []
    for md in sorted(ROOT.glob("taxonomy/*.md")):
        c = md.read_text().count("[UNVERIFIED")
        if c:
            rows.append((c, md.name))
            total += c
    print(f"[UNVERIFIED] census: {total} flags in {len(rows)} files")
    for c, name in sorted(rows, reverse=True)[:5]:
        print(f"  {c:3d}  {name}")


def main() -> int:
    print(f"references checked: {check_references()}")
    print(f"skills checked:     {check_frontmatter()}")
    print(f"records checked:    {check_currency()}")
    print(f"code crates checked:{check_code()}")
    print(f"structured records: {check_data()}")
    print(f"ADRs checked:       {check_adrs()}")
    census()
    for w in warnings:
        print(f"WARN: {w}")
    if failures:
        print(f"\nFAILURES ({len(failures)}):")
        for f in failures:
            print(f"  {f}")
        return 1
    print("\nOK — all structural checks pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
