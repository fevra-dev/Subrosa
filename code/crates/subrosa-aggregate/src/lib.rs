//! # subrosa-aggregate — k-threshold suppression for statistical release
//!
//! **Unaudited reference implementation** for teaching and engagement
//! scaffolding (ADR-0002). Not published to crates.io. Production use requires
//! an audit.
//!
//! Serves **P4/P7** and the A6/A12 minimization posture: releasing only
//! aggregates whose cells each cover at least `k` individuals, so no row
//! re-identifies a person. Relevant taxonomy records:
//! `taxonomy/regulatory-taxonomy--ca-pipeda-law25.md` (A7 anonymized/aggregate
//! holdings) and `taxonomy/regulatory-taxonomy--eu-gdpr-uk.md` (recital-26
//! anonymous data leaves scope).
//!
//! The k-floor is enforced in the constructor: a [`KThreshold`] below the floor
//! **fails to build** (grill finding F5 — the guarantee is structural, not a
//! test run after the fact).
//!
//! # Preconditions
//!
//! A pure library cannot guarantee anonymity of a *release*, only of the cells
//! it is shown. The wrapping system must ensure:
//! - the aggregation covers the whole population, not a filtered subset an
//!   attacker chose (a k-anonymous cell over a pre-narrowed cohort is not
//!   k-anonymous over the real population);
//! - no *linkage* across multiple released aggregations reconstructs a cell
//!   below k (differencing attacks — this crate suppresses one release, not a
//!   sequence of them);
//! - suppressed cells are not leaked through totals or complementary tables.
//!
//! ```
//! use subrosa_aggregate::{KThreshold, suppress};
//! let k = KThreshold::new(5).unwrap();               // floor is 2; 5 is fine
//! let cells = [("ON", 40), ("QC", 3), ("BC", 12)];
//! let released = suppress(k, cells.iter().copied());
//! assert_eq!(released, vec![("ON", 40), ("BC", 12)]); // QC (3 < 5) suppressed
//! ```

#![forbid(unsafe_code)]

/// The smallest k the library will accept. A threshold of 0 or 1 provides no
/// anonymity at all, so it is rejected at construction.
pub const K_FLOOR: u32 = 2;

/// A validated k-anonymity threshold. Construct with [`KThreshold::new`], which
/// enforces [`K_FLOOR`]; there is no other way to obtain one.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct KThreshold(u32);

/// Error returned when a [`KThreshold`] is requested below [`K_FLOOR`].
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct BelowFloor {
    /// The rejected value.
    pub requested: u32,
    /// The minimum the library accepts.
    pub floor: u32,
}

impl core::fmt::Display for BelowFloor {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        write!(
            f,
            "k={} is below the k-anonymity floor of {}",
            self.requested, self.floor
        )
    }
}

impl std::error::Error for BelowFloor {}

impl KThreshold {
    /// Build a threshold, enforcing [`K_FLOOR`]. Returns [`BelowFloor`] for any
    /// `k < K_FLOOR` — a toy threshold cannot be constructed.
    pub fn new(k: u32) -> Result<Self, BelowFloor> {
        if k < K_FLOOR {
            Err(BelowFloor { requested: k, floor: K_FLOOR })
        } else {
            Ok(Self(k))
        }
    }

    /// The validated threshold value.
    pub fn get(self) -> u32 {
        self.0
    }
}

/// Return only the cells whose count is at least `k`. Cells below the threshold
/// are dropped (small-cell suppression). Order is preserved.
pub fn suppress<L, C>(k: KThreshold, cells: C) -> Vec<(L, u32)>
where
    C: IntoIterator<Item = (L, u32)>,
{
    cells.into_iter().filter(|&(_, n)| n >= k.0).collect()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn suppresses_small_cells_keeps_large() {
        let k = KThreshold::new(5).unwrap();
        let out = suppress(k, [("a", 5), ("b", 4), ("c", 100)]);
        assert_eq!(out, vec![("a", 5), ("c", 100)]);
    }

    #[test]
    fn boundary_is_inclusive_at_k() {
        let k = KThreshold::new(3).unwrap();
        let out = suppress(k, [("exactly_k", 3), ("below", 2)]);
        assert_eq!(out, vec![("exactly_k", 3)]);
    }

    // --- negative test: the property the primitive must DENY ---

    #[test]
    fn deny_threshold_below_floor() {
        // A k of 0 or 1 provides no anonymity; construction must fail so a
        // sub-k release can never be requested (grill F5: structural, not
        // asserted after use).
        assert_eq!(KThreshold::new(1), Err(BelowFloor { requested: 1, floor: 2 }));
        assert_eq!(KThreshold::new(0), Err(BelowFloor { requested: 0, floor: 2 }));
        assert!(KThreshold::new(2).is_ok());
    }

    #[test]
    fn deny_sub_k_cell_in_output() {
        // No cell below k may ever appear in the released set.
        let k = KThreshold::new(10).unwrap();
        let out = suppress(k, [("x", 9), ("y", 10), ("z", 1)]);
        assert!(out.iter().all(|&(_, n)| n >= 10));
        assert!(!out.iter().any(|&(l, _)| l == "x" || l == "z"));
    }
}
