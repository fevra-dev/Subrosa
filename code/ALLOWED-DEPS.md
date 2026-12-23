# ALLOWED-DEPS — Subrosa code layer (ADR-0001, ADR-0002)

Every package in `code/Cargo.lock` — **direct and transitive** — must appear
here with a non-empty justification, or `tools/validate.py` fails (grill finding
F4: a direct-dep allowlist is cosmetic; the real surface is the lockfile).

Versions are exact-pinned in the crate `Cargo.toml`s; the transitive closure is
resolved by `cargo` and reproduced from `Cargo.lock`. Re-run
`cargo tree`/regenerate the lock and reconcile this table on any dependency
change. This file is an **enforcement file** (CODEOWNERS; F9): a change here in
the same commit as crate source is flagged by the validator.

Last reconciled against `Cargo.lock`: **2026-07-24**.

## Direct dependencies (declared in a crate's `[dependencies]`)

| Package | Version | Used by | Justification |
|---|---|---|---|
| `hmac` | 0.12.1 | tokenize | RustCrypto HMAC; the tokenization MAC. No hand-rolled MAC (ADR-0001 prefers audited crypto over in-house). |
| `sha2` | 0.10.9 | tokenize, commit | RustCrypto SHA-256; MAC hash and commitment digest. Ubiquitous, audited lineage. |
| `chacha20poly1305` | 0.10.1 | crypto-erase | RustCrypto AEAD (XChaCha20-Poly1305); the envelope cipher. Rolling an AEAD is exactly the mistake ADR-0001 forbids. |
| `subtle` | 2.6.1 | tokenize, commit | Constant-time equality for token/commitment comparison — avoids a timing side channel a naive `==` would introduce. |
| `zeroize` | 1.8.2 | all secret-bearing | Zeroize-on-drop for typed secrets (grill F1). The `derive`/`zeroize_derive` feature provides the derive macro. |
| `getrandom` | 0.2.16 | commit, crypto-erase, enf | OS CSPRNG for blindings and nonces, and for the noise `enf` puts where hum was (predictable noise could be subtracted again). Thin, widely deployed; avoids a userspace RNG. |

## Transitive dependencies (pulled by the above; reviewed, not directly used)

| Package | Version | Pulled by | Justification |
|---|---|---|---|
| `aead` | 0.5.2 | chacha20poly1305 | RustCrypto AEAD trait definitions. |
| `chacha20` | 0.9.1 | chacha20poly1305 | ChaCha20 stream cipher core. |
| `poly1305` | 0.8.0 | chacha20poly1305 | Poly1305 universal hash (the MAC half of the AEAD). |
| `cipher` | 0.4.4 | chacha20poly1305, chacha20 | RustCrypto block/stream cipher traits. |
| `universal-hash` | 0.5.1 | poly1305 | Universal-hash trait for Poly1305. |
| `inout` | 0.1.4 | cipher | In/out buffer abstraction for cipher cores. |
| `opaque-debug` | 0.3.1 | chacha20, poly1305 | Redacting `Debug` for cipher internals — aligned with the no-secret-logging posture. |
| `digest` | 0.10.7 | sha2, hmac | RustCrypto digest traits. |
| `block-buffer` | 0.10.4 | digest | Block buffering for hash cores. |
| `crypto-common` | 0.1.7 | digest, cipher, aead | Shared RustCrypto trait crate. |
| `generic-array` | 0.14.7 | many RustCrypto | Const-generic array plumbing used across RustCrypto. |
| `typenum` | 1.20.1 | generic-array | Type-level integers for `generic-array`. |
| `cpufeatures` | 0.2.17 | sha2 | Runtime CPU-feature detection for SHA hardware acceleration. |
| `cfg-if` | 1.0.4 | getrandom, cpufeatures | `cfg` ergonomics macro; no logic. |
| `rand_core` | 0.6.4 | chacha20poly1305 | RNG trait definitions (AEAD nonce generation traits). |
| `libc` | 0.2.189 | getrandom | Platform syscall bindings for the OS RNG on unix. |
| `wasi` | 0.11.1+wasi-snapshot-preview1 | getrandom | WASI RNG bindings (inert on native builds). |
| `subtle` | (see direct) | — | Also transitively used; listed above. |
| `zeroize_derive` | 1.5.0 | zeroize (derive feature) | Proc-macro for `#[derive(Zeroize, ZeroizeOnDrop)]`. |
| `proc-macro2` | 1.0.106 | zeroize_derive | Proc-macro token plumbing. |
| `quote` | 1.0.45 | zeroize_derive | Proc-macro code generation. |
| `syn` | 2.0.117 | zeroize_derive | Proc-macro Rust parser. |
| `unicode-ident` | 1.0.24 | syn | Unicode identifier tables for the parser. |
| `version_check` | 0.9.5 | generic-array | Build-time rustc version detection. |

**Supply-chain posture:** the entire non-macro closure is the RustCrypto
organization plus `libc`/`wasi`/`cfg-if` — a small, heavily-audited, widely-
deployed set. The macro tail (`syn`/`quote`/`proc-macro2`/`unicode-ident`) is
build-time only, pulled solely by `zeroize`'s derive. No networking, async
runtime, serialization, or FFI-to-C-library dependency is present or permitted
in v1.
