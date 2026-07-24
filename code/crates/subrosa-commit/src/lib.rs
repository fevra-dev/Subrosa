//! # subrosa-commit — hiding commitments over enumerable domains
//!
//! **Unaudited reference implementation** for teaching and engagement
//! scaffolding (ADR-0002). Not published to crates.io. Production use requires
//! an audit.
//!
//! Serves the **A8 breach-trigger-surface** posture: hold a *commitment* to a
//! value now and reveal (open) it only when required
//! (`taxonomy/regulatory-taxonomy--ca-pipeda-law25.md` A8;
//! `taxonomy/regulatory-taxonomy--ca-on-phipa.md` breach duties). A commitment
//! is `SHA-256(domain ‖ blinding ‖ value)` where `blinding` is a fresh 32-byte
//! high-entropy secret carried **only in the [`Opening`]** and never stored
//! beside the commitment.
//!
//! This construction is deliberately **not** a salted hash with the salt stored
//! alongside (grill finding F8): over an enumerable domain — `hiv_status ∈
//! {pos,neg}`, a birth year, an eligibility bool — that is a lookup table a
//! breach reverses instantly. Hiding requires a *secret* blinding factor, so a
//! stolen commitment store reveals nothing without the openings.
//! [`commit`] refuses a blinding shorter than [`MIN_BLINDING_LEN`].
//!
//! # Preconditions
//!
//! - The [`Opening`] (blinding + value) is the secret. Store openings apart from
//!   commitments, under access control; a store holding both is back to a hash.
//! - Binding is only as strong as SHA-256's collision resistance; do not use for
//!   adversary-chosen-value scenarios needing algebraic binding (use Pedersen).
//! - This hides a *single* value. Committing correlated values under a shared
//!   or predictable blinding reintroduces linkage.
//!
//! ```
//! use subrosa_commit::{commit, Commitment};
//! let (c, opening) = commit(b"hiv_status", b"neg").unwrap();
//! // The store holds only `c`; the opening is kept secret elsewhere.
//! assert!(c.verify(b"hiv_status", &opening));
//! // Wrong value with the real opening's blinding must not verify.
//! assert!(!c.verify(b"hiv_status", &opening.with_value(b"pos")));
//! ```

#![forbid(unsafe_code)]

use sha2::{Digest, Sha256};
use zeroize::{Zeroize, ZeroizeOnDrop};

/// Minimum accepted blinding length in bytes. Below this a commitment is not
/// hiding against a brute-force key-holder.
pub const MIN_BLINDING_LEN: usize = 32;

/// Error returned by [`commit_with`] when the supplied blinding is too short.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct WeakBlinding {
    /// Supplied length.
    pub got: usize,
    /// Minimum required ([`MIN_BLINDING_LEN`]).
    pub min: usize,
}

impl core::fmt::Display for WeakBlinding {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        write!(f, "blinding of {} bytes is below the minimum {}", self.got, self.min)
    }
}
impl std::error::Error for WeakBlinding {}

/// Error returned when the OS RNG fails to produce a blinding.
#[derive(Debug)]
pub struct RngUnavailable;
impl core::fmt::Display for RngUnavailable {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        write!(f, "OS RNG unavailable; cannot generate blinding")
    }
}
impl std::error::Error for RngUnavailable {}

/// The secret opening for a commitment: the blinding plus the committed value.
/// Zeroized on drop; no `Debug`/`Display` so it cannot be logged (finding F1).
#[derive(Zeroize, ZeroizeOnDrop)]
pub struct Opening {
    blinding: Vec<u8>,
    value: Vec<u8>,
}

impl Opening {
    /// A copy of this opening with a different committed value but the *same*
    /// blinding — for tests that check binding.
    pub fn with_value(&self, value: &[u8]) -> Opening {
        Opening { blinding: self.blinding.clone(), value: value.to_vec() }
    }
}

/// A public commitment: 32 bytes of SHA-256 output. Safe to store and share;
/// reveals nothing about the value without the [`Opening`].
#[derive(Clone, Copy)]
pub struct Commitment([u8; 32]);

impl Commitment {
    /// Lowercase-hex rendering for storage.
    pub fn to_hex(self) -> String {
        self.0.iter().map(|b| format!("{b:02x}")).collect()
    }

    /// Check that `opening` opens this commitment under `domain`, in constant
    /// time. Returns `false` on any mismatch of domain, blinding, or value.
    pub fn verify(&self, domain: &[u8], opening: &Opening) -> bool {
        use subtle::ConstantTimeEq;
        let recomputed = digest(domain, &opening.blinding, &opening.value);
        recomputed.ct_eq(&self.0).into()
    }
}

impl core::fmt::Debug for Commitment {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        write!(f, "Commitment({})", self.to_hex())
    }
}

fn digest(domain: &[u8], blinding: &[u8], value: &[u8]) -> [u8; 32] {
    // Length-prefix every field so the concatenation is unambiguous.
    let mut h = Sha256::new();
    for part in [domain, blinding, value] {
        h.update((part.len() as u64).to_le_bytes());
        h.update(part);
    }
    h.finalize().into()
}

/// Commit to `value` under `domain` with a freshly generated 32-byte blinding
/// from the OS RNG. Returns the public [`Commitment`] and the secret [`Opening`].
pub fn commit(domain: &[u8], value: &[u8]) -> Result<(Commitment, Opening), RngUnavailable> {
    let mut blinding = vec![0u8; MIN_BLINDING_LEN];
    getrandom::getrandom(&mut blinding).map_err(|_| RngUnavailable)?;
    // Fresh blinding is exactly MIN length, so commit_with cannot reject it.
    Ok(commit_with(domain, value, blinding).expect("fresh blinding meets minimum"))
}

/// Commit using a caller-supplied blinding. Rejects any blinding shorter than
/// [`MIN_BLINDING_LEN`] (finding F8 — a short/low-entropy blinding is not
/// hiding). Intended for test vectors and deterministic reconstruction, not for
/// production use with a predictable blinding.
pub fn commit_with(
    domain: &[u8],
    value: &[u8],
    blinding: Vec<u8>,
) -> Result<(Commitment, Opening), WeakBlinding> {
    if blinding.len() < MIN_BLINDING_LEN {
        return Err(WeakBlinding { got: blinding.len(), min: MIN_BLINDING_LEN });
    }
    let c = Commitment(digest(domain, &blinding, value));
    Ok((c, Opening { blinding, value: value.to_vec() }))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn commit_then_open_verifies() {
        let (c, opening) = commit(b"eligibility", b"true").unwrap();
        assert!(c.verify(b"eligibility", &opening));
    }

    #[test]
    fn wrong_domain_does_not_verify() {
        let (c, opening) = commit(b"domainA", b"x").unwrap();
        assert!(!c.verify(b"domainB", &opening));
    }

    #[test]
    fn binding_wrong_value_same_blinding_fails() {
        let (c, opening) = commit(b"status", b"neg").unwrap();
        assert!(!c.verify(b"status", &opening.with_value(b"pos")));
    }

    #[test]
    fn fresh_blindings_differ_so_equal_values_are_unlinkable() {
        // Two commitments to the SAME value must differ (hiding across records).
        let (c1, _) = commit(b"status", b"pos").unwrap();
        let (c2, _) = commit(b"status", b"pos").unwrap();
        assert_ne!(c1.to_hex(), c2.to_hex());
    }

    // --- negative test: the property the primitive must DENY ---

    #[test]
    fn deny_short_blinding() {
        // A commitment over an enumerable domain with a short/stored salt is a
        // lookup table (grill F8). Construction with a sub-minimum blinding must
        // be refused so that reversible construction cannot be built.
        // Note: we pattern-match rather than assert_eq! because `Opening` has no
        // `Debug`/`PartialEq` by design (F1) — a secret cannot be formatted.
        let short = vec![0u8; MIN_BLINDING_LEN - 1];
        match commit_with(b"hiv_status", b"pos", short) {
            Err(WeakBlinding { got, min }) => {
                assert_eq!(got, MIN_BLINDING_LEN - 1);
                assert_eq!(min, MIN_BLINDING_LEN);
            }
            Ok(_) => panic!("short blinding must be rejected"),
        }
        // Exactly the minimum is accepted.
        assert!(commit_with(b"hiv_status", b"pos", vec![0u8; MIN_BLINDING_LEN]).is_ok());
    }
}
