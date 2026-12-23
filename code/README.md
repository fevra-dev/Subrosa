# Subrosa code layer — reference primitives

> **Unaudited reference implementations for teaching and engagement scaffolding.**
> Not published to crates.io. Production use requires an audit. See
> [`adr/0002`](../adr/0002-reference-implementation-code-layer.md).

The prose layer (taxonomy + dissolution map) says *which* obligations dissolve
architecturally. This layer is the smallest honest demonstration that they do —
Rust crates, each one primitive, each tied to the taxonomy cell it serves, each
with a negative test for the property it must **deny**.

## The one rule that shapes everything

**A library is not a system, and does not flip a taxonomy tag.** Each crate
*provides a primitive a compliant system must correctly wrap*; the `ARCH-*`
claim is discharged by the deployed system, never by the crate. Every crate's
docs carry a `# Preconditions` section naming what the surrounding system must
guarantee. This reframe came out of the ADR-0002 threat-model grill — three
originally-planned crates (`lockbox`, `retain`, `auditlog`) were **deferred**
precisely because they are *system* properties (mediated read path, atomic
store scheduling, out-of-band anchoring) a pure library cannot hold. Shipping
them as libraries would manufacture the false assurance this suite exists to
condemn.

## v1 crates

| Crate | Serves | Denies (negative test) |
|---|---|---|
| `subrosa-tokenize` | P5 / A10 pre-export pseudonymization | cross-context token linkage |
| `subrosa-crypto-erase` | A7 / erasure (GDPR 17, PIPEDA 4.5.3, AB s. 35(2)) | recovery after key destruction |
| `subrosa-commit` | A8 breach-trigger-surface | reversible construction over enumerable domains (short blinding) |
| `subrosa-aggregate` | P4 / P7 statistical release | sub-k cell in output (floor enforced in constructor) |
| `subrosa-enf` | A3 / P1 incidental collection: the mains-hum trace in audio (ADR-0013) | a recoverable grid-frequency trace after scrubbing |

> **Do not rely on `scrub` to protect a source yet.** It removes the hum from an ordinary listen or a simple check, but with loud hum someone who looks inside the filtered band can still recover part of the trace, and the tool does not detect that (ADR-0013, finding G9). It is unaudited and tested mainly on synthetic audio.

## Declared links to the taxonomy

Each crate's `Cargo.toml` carries `[package.metadata.subrosa]`: the axis and principle it `serves`, the `claim`, what the `system_must` still guarantee, the property it `denies`, and the conflict-register entries it bears on. `tools/subrosa.py check` fails if a crate declares nothing, omits `system_must`, or disagrees with `taxonomy/conflicts.toml`. The declarations surface in `scope`, in the export, and on the computed floor page. They do not flip a taxonomy tag.

## Verify

```
cargo test --workspace          # positive + negative tests
cargo clippy --workspace -- -D warnings
semgrep --config .semgrep.yml crates/   # secret-hygiene (F1 defense-in-depth)
python3 ../tools/validate.py    # citations resolve, lockfile ⊆ ALLOWED-DEPS, deny_* present
```

Dependencies (direct **and** transitive) are enumerated with justification in
[`ALLOWED-DEPS.md`](ALLOWED-DEPS.md); the validator fails on any lockfile
package missing there.
