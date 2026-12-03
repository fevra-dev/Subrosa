//! # subrosa-crypto-erase — key-destruction-is-erasure (in-process)
//!
//! **Unaudited reference implementation** for teaching and engagement
//! scaffolding (ADR-0002). Not published to crates.io. Production use requires
//! an audit.
//!
//! Serves the **A7 / erasure** duties (`taxonomy/regulatory-taxonomy--eu-gdpr-uk.md`
//! Art. 17; `taxonomy/regulatory-taxonomy--ca-pipeda-law25.md` Cl. 4.5.3;
//! `taxonomy/regulatory-taxonomy--ca-ab-bc-pipa.md` s. 35(2) "render
//! non-identifying"). A record is stored only as XChaCha20-Poly1305 ciphertext
//! under a per-record [`DataKey`]. Destroying the key makes the ciphertext
//! permanently undecryptable — crypto-erasure without touching the ciphertext at
//! rest.
//!
//! The key is a typed secret (grill finding F1): no `Debug`/`Display`/`Clone`,
//! zeroized on drop. [`Vault::erase`] **consumes** the vault, so decrypting after
//! erasure is a *compile-time* error, not a runtime check that can be forgotten.
//! Nonces are generated internally per encryption, so nonce-reuse misuse is
//! unrepresentable.
//!
//! # Preconditions
//!
//! This crate erases the key *in this process's memory*. It **cannot** discharge
//! Art. 17 by itself (grill finding F2). The surrounding system must guarantee:
//! - the [`DataKey`] never reached swap, a core dump, or a VM/hypervisor snapshot
//!   while live (a snapshot taken before erasure holds both key and ciphertext);
//! - the *plaintext* was not copied elsewhere before/after encryption and is
//!   itself zeroized by the caller;
//! - no key escrow / backup retained a copy.
//!
//! Absent those, the ciphertext is recoverable and the erasure claim is false.
//!
//! ```
//! use subrosa_crypto_erase::Vault;
//! let vault = Vault::generate().unwrap();
//! let ct = vault.encrypt(b"patient record").unwrap();
//! assert_eq!(vault.decrypt(&ct).unwrap(), b"patient record");
//! vault.erase(); // consumes the vault; the key is zeroized and gone
//! // vault.decrypt(&ct);  // <-- would not compile: vault was moved
//! ```

#![forbid(unsafe_code)]

use chacha20poly1305::aead::{Aead, KeyInit};
use chacha20poly1305::{XChaCha20Poly1305, XNonce};
use zeroize::{Zeroize, ZeroizeOnDrop};

const KEY_LEN: usize = 32;
const NONCE_LEN: usize = 24; // XChaCha20-Poly1305 extended nonce

/// A per-record 256-bit data key held as a typed secret: no `Debug`/`Display`/
/// `Clone`, zeroized on drop, bytes reachable only via [`DataKey::expose`].
#[derive(Zeroize, ZeroizeOnDrop)]
pub struct DataKey([u8; KEY_LEN]);

impl DataKey {
    /// Take 32 bytes of key material out of the caller's buffer (e.g. a key
    /// unwrapped from a KMS), **wiping the buffer** before returning. There is
    /// deliberately no by-value constructor: `[u8; 32]` is `Copy`, so passing it
    /// by value would leave an un-zeroized duplicate in the caller's frame
    /// (ADR-0002 rule 5) - and a surviving copy of the key defeats erasure.
    pub fn take_from(bytes: &mut [u8; KEY_LEN]) -> Self {
        let key = Self(*bytes);
        bytes.zeroize();
        key
    }

    /// Generate a fresh key from the OS RNG, written directly into the typed
    /// secret so no intermediate stack copy exists.
    fn generate() -> Result<Self, EraseError> {
        let mut key = Self([0u8; KEY_LEN]);
        getrandom::getrandom(&mut key.0).map_err(|_| EraseError::RngUnavailable)?;
        Ok(key)
    }

    /// Borrow the raw key bytes. Do not log, format, or persist the result
    /// (see the crate `.semgrep.yml`).
    pub fn expose(&self) -> &[u8; KEY_LEN] {
        &self.0
    }
}

/// A ciphertext record: the extended nonce followed by the AEAD ciphertext+tag.
/// Non-secret; safe to persist. Undecryptable once its [`DataKey`] is destroyed.
#[derive(Clone)]
pub struct Ciphertext {
    nonce: [u8; NONCE_LEN],
    ct: Vec<u8>,
}

impl Ciphertext {
    /// Serialize as `nonce ‖ ct` for storage.
    pub fn to_bytes(&self) -> Vec<u8> {
        let mut out = Vec::with_capacity(NONCE_LEN + self.ct.len());
        out.extend_from_slice(&self.nonce);
        out.extend_from_slice(&self.ct);
        out
    }
}

/// Errors from the erase workflow.
#[derive(Debug, PartialEq, Eq)]
pub enum EraseError {
    /// OS RNG was unavailable when generating a key or nonce.
    RngUnavailable,
    /// AEAD decryption failed: wrong/destroyed key, or tampered ciphertext.
    Undecryptable,
}

impl core::fmt::Display for EraseError {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        match self {
            EraseError::RngUnavailable => write!(f, "OS RNG unavailable"),
            EraseError::Undecryptable => write!(f, "ciphertext undecryptable (key destroyed or tampered)"),
        }
    }
}
impl std::error::Error for EraseError {}

/// Holds a [`DataKey`] and encrypts/decrypts records under it.
pub struct Vault {
    key: DataKey,
}

impl Vault {
    /// Create a vault with a fresh random key from the OS RNG.
    pub fn generate() -> Result<Self, EraseError> {
        Ok(Self { key: DataKey::generate()? })
    }

    /// Create a vault from an existing key (e.g. one unwrapped from a KMS).
    pub fn with_key(key: DataKey) -> Self {
        Self { key }
    }

    /// Encrypt `plaintext` with a fresh internally-generated nonce.
    pub fn encrypt(&self, plaintext: &[u8]) -> Result<Ciphertext, EraseError> {
        let cipher = XChaCha20Poly1305::new(self.key.expose().into());
        let mut nonce = [0u8; NONCE_LEN];
        getrandom::getrandom(&mut nonce).map_err(|_| EraseError::RngUnavailable)?;
        let ct = cipher
            .encrypt(XNonce::from_slice(&nonce), plaintext)
            .map_err(|_| EraseError::Undecryptable)?;
        Ok(Ciphertext { nonce, ct })
    }

    /// Decrypt a [`Ciphertext`] produced by this vault's key.
    pub fn decrypt(&self, c: &Ciphertext) -> Result<Vec<u8>, EraseError> {
        let cipher = XChaCha20Poly1305::new(self.key.expose().into());
        cipher
            .decrypt(XNonce::from_slice(&c.nonce), c.ct.as_ref())
            .map_err(|_| EraseError::Undecryptable)
    }

    /// Destroy the key: consumes the vault so no further decryption is possible.
    /// The [`DataKey`]'s `ZeroizeOnDrop` wipes the bytes as `self` is dropped.
    pub fn erase(self) {
        // Move-and-drop; the ZeroizeOnDrop impl does the wiping.
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn roundtrip() {
        let v = Vault::generate().unwrap();
        let ct = v.encrypt(b"hello").unwrap();
        assert_eq!(v.decrypt(&ct).unwrap(), b"hello");
    }

    #[test]
    fn nonces_differ_so_equal_plaintexts_differ() {
        let v = Vault::generate().unwrap();
        let a = v.encrypt(b"same").unwrap();
        let b = v.encrypt(b"same").unwrap();
        assert_ne!(a.to_bytes(), b.to_bytes());
    }

    // --- negative test: the property the primitive must DENY ---

    #[test]
    fn deny_recovery_after_key_destroyed() {
        // Encrypt under one key, then model key destruction: the ciphertext must
        // be undecryptable under any other key. If a "destroyed" key's data were
        // still recoverable, crypto-erasure would be a lie.
        let original = Vault::generate().unwrap();
        let ct = original.encrypt(b"patient record").unwrap();
        original.erase(); // key gone

        // Anyone without the exact destroyed key (here: a fresh one) fails.
        let replacement = Vault::generate().unwrap();
        assert_eq!(replacement.decrypt(&ct), Err(EraseError::Undecryptable));
    }

    #[test]
    fn deny_key_copy_left_in_caller_buffer() {
        // A key copy that outlives the vault makes "erased" ciphertext
        // recoverable. take_from must wipe the buffer the key came from.
        let mut raw = [0x5Au8; KEY_LEN];
        let vault = Vault::with_key(DataKey::take_from(&mut raw));
        assert_eq!(raw, [0u8; KEY_LEN], "source buffer still holds key material");
        let ct = vault.encrypt(b"record").unwrap();
        vault.erase();
        // The wiped buffer no longer opens the ciphertext.
        let stale = Vault::with_key(DataKey::take_from(&mut raw));
        assert_eq!(stale.decrypt(&ct), Err(EraseError::Undecryptable));
    }

    #[test]
    fn deny_tampered_ciphertext() {
        let v = Vault::generate().unwrap();
        let mut ct = v.encrypt(b"authentic").unwrap();
        let last = ct.ct.len() - 1;
        ct.ct[last] ^= 0x01; // flip a tag bit
        assert_eq!(v.decrypt(&ct), Err(EraseError::Undecryptable));
    }
}
