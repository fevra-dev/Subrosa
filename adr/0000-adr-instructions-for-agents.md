# ADR-0000 — Instructions for Agents

**Status:** Accepted · **Date:** 2026-06-06

This directory holds Architectural Decision Records (ADRs): immutable, numbered decisions that constrain how this codebase is built. Treat ADRs as hard rules, not suggestions.

## Rules for any coding agent in this repo
1. **Read `/adr` before writing or modifying code.** Load every `NNNN-*.md`. These decisions override defaults and convenience.
2. **A new architectural decision = a new ADR.** For any structural/security/dependency decision not covered by an existing ADR, draft `NNNN-<slug>.md` from `TEMPLATE.md`, get sign-off, then implement.
3. **Every enforceable ADR ships an enforcement rule.** If a constraint is statically checkable, author the Semgrep/CodeQL rule (via `semgrep-rule-creator`) or lint rule so CI fails on violation.
4. **ADRs are append-only.** Never edit an Accepted ADR's decision. To change course, write a new ADR and set `Supersedes:`/`Superseded-by:`.
5. **Adversarial review before lock-in.** Run an adversarial threat-model review (the `grill-with-threat-model` skill, once installed) on any security-relevant ADR before Status → Accepted.

## Lifecycle
Proposed → (adversarial threat-model review) → Accepted → (optionally) Superseded.

## Index

Every number appears once, in one of three lists. `tools/validate.py` checks that this index matches the files in this directory (ADR-0000 rule 3), so a new ADR fails CI until it is listed here.

### Written (a file in this directory)
- 0001 — Zero-Trust Dependencies
- 0002 — Reference-Implementation Code Layer for privacy-architecture
- 0004 — Structured-Cell Taxonomy (records as data, state as derivation)
- 0011 — The Leverage View (one dataset, two readers)
- 0012 — The Breach Clock
- 0013 — subrosa-enf: the mains-hum trace
- 0014 — Model self-check: what AI models say about you, as evidence
- 0018 — subrosa-enf: random phase, to hide hum without finding it

### Reserved (held by a written ADR)
- 0003 — System-scoped primitives: lockbox, retain, auditlog (reserved by ADR-0002)

### Planned (a rule adopted here, not yet written up as its own ADR)
- 0005 — Fail closed on security decisions
- 0006 — Sanitize untrusted bytes before any sink
- 0007 — Review repo-shipped agent config & hooks before opening a session (CVE-2025-59536 class)
- 0008 — Harness components are build-to-delete (reviewed on model upgrade)
- 0009 — Fan out for discovery, single-thread for logic-critical work
- 0010 — Self-built tools are dogfooded end-to-end before "done"
- 0015 — No auto-loading of untrusted MCP / agent configs (CVE-2026-40933 class)
- 0016 — Review MCP tool descriptions for hidden instructions (Ruflo #1375 pattern)
- 0017 — Secret handling & zeroization (for the code layer, ADR-0002 Decision 5 already makes secrets a typed capability)

Next free number: 0019

### Renumbering note (2026-12-13)
The original index listed 0002, 0003 and 0004 as planned topics. Those numbers then went elsewhere: 0002 and 0004 to the ADRs written under them, and 0003 to the primitives ADR-0002 deferred. The written ADRs kept their numbers, because they are Accepted and widely cited. The three unwritten topics moved to the next free numbers instead: MCP auto-loading 0002 → 0015, MCP tool descriptions 0003 → 0016, and secret handling 0004 → 0017. No rule changed. Nothing cited those topics by their old numbers.
