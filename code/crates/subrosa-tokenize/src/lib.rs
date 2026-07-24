//! # subrosa-tokenize — per-context HMAC tokenization with domain separation
//!
//! **Unaudited reference implementation** for teaching and engagement
//! scaffolding (ADR-0002). Not published to crates.io. Production use requires
//! an audit.
//!
//! Serves **P5 (identifier minimality)** and **A10** pre-export pseudonymization
//! (`taxonomy/regulatory-taxonomy--ca-pipeda-law25.md` A10;
//! `taxonomy/regulatory-taxonomy--ca-ab-bc-pipa.md` A10). A stable identifier
//! (email, health number) is replaced by `HMAC-SHA256(key, domain ‖ value)`.
//! Because the key is secret, tokens are pseudonymous, not merely hashed; and
//! because each [`Domain`] mixes a distinct label into the MAC, the *same* input
//! yields *unlinkable* tokens across contexts (analytics vs. billing), so a
//! breach of one context's token store does not join to another's.
//!
//! The key is a [`TokenKey`] — a typed secret (grill finding F1): no `Debug`,
//! `Display`, or `Clone`, bytes reachable only via [`TokenKey::expose`], zeroized
//! on drop. Bare key bytes never appear as a public-API type.
//!
//! # Preconditions
//!
//! - The `key` is the whole security boundary: anyone holding it can recompute
//!   every token. Store it in a KMS/HSM, not beside the token table.
//! - Tokens over a *small* input domain are dictionary-attackable by a
//!   key-holder; this is pseudonymization (reversible by the key-holder), not
//!   anonymization. For enumerable values use `subrosa-commit` (hiding) instead.
//! - Domain separation only unlinks contexts that use *different* [`Domain`]
//!   labels; reusing one label across contexts re-links them.
//!
//! ```
//! use subrosa_tokenize::{TokenKey, Domain, Tokenizer};
//! let key = TokenKey::from_bytes([7u8; 32]);
//! let analytics = Tokenizer::new(&key, Domain::new("analytics"));
//! let billing = Tokenizer::new(&key, Domain::new("billing"));
//! let a = analytics.token(b"user@example.test");
//! let b = billing.token(b"user@example.test");
//! assert_ne!(a, b); // same input, different context → unlinkable
//! assert_eq!(a, analytics.token(b"user@example.test")); // deterministic in-context
//! ```

#![forbid(unsafe_code)]

use hmac::{Hmac, Mac};
use sha2::Sha256;
use zeroize::{Zeroize, ZeroizeOnDrop};

type HmacSha256 = Hmac<Sha256>;

/// A 32-byte tokenization key held as a typed secret: no `Debug`/`Display`/
/// `Clone`, zeroized on drop, bytes reachable only through [`TokenKey::expose`].
#[derive(Zeroize, ZeroizeOnDrop)]
pub struct TokenKey([u8; 32]);

impl TokenKey {
    /// Wrap 32 bytes of key material.
    pub fn from_bytes(bytes: [u8; 32]) -> Self {
        Self(bytes)
    }

    /// Borrow the raw key bytes. Kept deliberately narrow — do not log, format,
    /// or persist the result (see the crate `.semgrep.yml`).
    pub fn expose(&self) -> &[u8; 32] {
        &self.0
    }
}

/// A context label mixed into every MAC so tokens are unlinkable across domains.
#[derive(Clone)]
pub struct Domain(&'static str);

impl Domain {
    /// Construct a domain from a static context label (e.g. `"analytics"`).
    pub const fn new(label: &'static str) -> Self {
        Self(label)
    }
}

/// A token: 32 raw bytes of HMAC output. `Eq` uses constant-time comparison.
#[derive(Clone, Copy)]
pub struct Token([u8; 32]);

impl Token {
    /// Lowercase-hex rendering, for use as a storage key.
    pub fn to_hex(self) -> String {
        self.0.iter().map(|b| format!("{b:02x}")).collect()
    }

    /// The raw token bytes.
    pub fn as_bytes(&self) -> &[u8; 32] {
        &self.0
    }
}

impl PartialEq for Token {
    fn eq(&self, other: &Self) -> bool {
        use subtle::ConstantTimeEq;
        self.0.ct_eq(&other.0).into()
    }
}
impl Eq for Token {}

impl core::fmt::Debug for Token {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        // Show the hex (tokens are non-secret outputs) but never the key.
        write!(f, "Token({})", self.to_hex())
    }
}

/// Binds a key and a [`Domain`]; produces deterministic tokens for that context.
pub struct Tokenizer<'k> {
    key: &'k TokenKey,
    domain: Domain,
}

impl<'k> Tokenizer<'k> {
    /// Create a tokenizer for `domain` under `key`.
    pub fn new(key: &'k TokenKey, domain: Domain) -> Self {
        Self { key, domain }
    }

    /// Compute the token for `value` in this context:
    /// `HMAC-SHA256(key, len(domain) ‖ domain ‖ value)`. The length prefix
    /// makes the domain/value split unambiguous, so `("ab","c")` and `("a","bc")`
    /// cannot collide.
    pub fn token(&self, value: &[u8]) -> Token {
        let mut mac = HmacSha256::new_from_slice(self.key.expose())
            .expect("HMAC accepts any key length");
        let label = self.domain.0.as_bytes();
        mac.update(&(label.len() as u64).to_le_bytes());
        mac.update(label);
        mac.update(value);
        let out = mac.finalize().into_bytes();
        let mut t = [0u8; 32];
        t.copy_from_slice(&out);
        Token(t)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn key() -> TokenKey {
        TokenKey::from_bytes([42u8; 32])
    }

    #[test]
    fn deterministic_within_context() {
        let k = key();
        let t = Tokenizer::new(&k, Domain::new("analytics"));
        assert_eq!(t.token(b"alice"), t.token(b"alice"));
    }

    #[test]
    fn length_prefix_prevents_split_collision() {
        let k = key();
        let t = Tokenizer::new(&k, Domain::new("ab"));
        let u = Tokenizer::new(&k, Domain::new("a"));
        // domain "ab" + value "c"  vs  domain "a" + value "bc"
        assert_ne!(t.token(b"c"), u.token(b"bc"));
    }

    // --- negative test: the property the primitive must DENY ---

    #[test]
    fn deny_cross_context_linkage() {
        // The same identifier under two domains must NOT produce equal tokens,
        // or a breach of one context's store would join to the other's.
        let k = key();
        let analytics = Tokenizer::new(&k, Domain::new("analytics"));
        let billing = Tokenizer::new(&k, Domain::new("billing"));
        let id = b"user@example.test";
        assert_ne!(
            analytics.token(id),
            billing.token(id),
            "domain separation failed: tokens are cross-context linkable"
        );
    }
}
