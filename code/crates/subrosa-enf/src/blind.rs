//! The search an attacker without a grid log would make (ADR-0013, X1 and G10).
//!
//! It follows one slowly drifting supply through all harmonics together, and through the squared
//! sidebands beside the first three, then compares the result with the same search at frequencies
//! that are no supply. Squaring turns a pair of sidebands into a line at twice the hum's own drift.

use crate::{decimate, fft, median, twiddles, Grid, Settings, Spectra};
use std::f64::consts::PI;

const SUPPLIES: [Grid; 2] = [Grid::Hz50, Grid::Hz60];
/// Frequencies in Hz that are no supply, and whose first harmonics are none of a supply's.
const NO_SUPPLY: [f64; 12] = [
    43.19, 44.43, 45.31, 46.37, 47.21, 48.27, 51.79, 52.83, 53.61, 54.47, 56.29, 57.13,
];
pub(crate) const WINDOW_S: f64 = 8.0;
/// Shorter audio gives too few windows to follow: noise alone scored 5.9 at 9 s, 3.6 at 16 s.
const SHORTEST_S: f64 = 16.0;
pub(crate) const HOP_S: f64 = 2.0;
/// The drift searched, either side of nominal at the fundamental.
const STEP_HZ: f64 = 0.005;
const STEPS: i32 = 60;
/// A drift of this much between two windows costs as much as a factor of e in power.
const DRIFT_HZ: f64 = 0.03;
/// Harmonics followed together at least. Hum on these alone would drown in the noise of many more,
/// so when more are asked for, they are searched as well as all of them together.
const HARMONICS: usize = 20;
/// From this harmonic most of the sweep is empty even when it holds a line, so the line has to
/// stand out from the sweep too. The noise [`crate::scrub`] fills in is a wide plateau, not a line.
const SWEEP_WIDER_THAN_LINE: usize = 3;
const SIDEBAND_HARMONICS: usize = 3;
/// Sidebands are read from this distance, times the harmonic, up to [`SIDEBANDS_TO_HZ`].
const SIDEBANDS_FROM_HZ: f64 = 0.75;
const SIDEBANDS_TO_HZ: f64 = 16.0;

/// The supply a search fits best.
#[derive(Clone)]
pub(crate) struct Line {
    pub grid: Grid,
    /// Distance from the mean at [`NO_SUPPLY`], in their standard deviations.
    pub score: f64,
    /// The supply frequency every [`HOP_S`] seconds, in Hz.
    pub track: Vec<f64>,
}

pub(crate) struct Blind {
    pub harmonics: Line,
    pub sidebands: Line,
}

/// How strongly each drift tried stands out: a row for each window.
type Levels = Vec<Vec<f64>>;

/// `None` when the audio is too short, or its rate too low, to be searched.
pub(crate) fn search(x: &[f32], rate: u32, harmonics: usize) -> Option<Blind> {
    if (x.len() as f64) < SHORTEST_S * rate as f64 {
        return None;
    }
    let mut together = vec![HARMONICS];
    if harmonics > HARMONICS {
        together.push(harmonics);
    }
    let lines = together
        .into_iter()
        .filter_map(|harmonics| strongest(harmonic_levels(&spectra(x, rate, harmonics)?)));
    Some(Blind {
        harmonics: lines.max_by(|a, b| a.score.total_cmp(&b.score))?,
        sidebands: strongest(sideband_levels(x, rate)?)?,
    })
}

/// The first `harmonics` of `grid` that stand out along `track` by more than three standard deviations of
/// the levels along the same drift at [`NO_SUPPLY`].
pub(crate) fn carriers(
    x: &[f32],
    rate: u32,
    grid: Grid,
    track: &[f64],
    harmonics: usize,
) -> Vec<usize> {
    let Some(spectra) = spectra(x, rate, harmonics) else {
        return Vec::new();
    };
    let mut sums = vec![[0.0; 1 + NO_SUPPLY.len()]; spectra.ks.len()];
    for (power, f) in powers(&spectra).zip(track) {
        let step = ((f - grid.nominal()) / STEP_HZ).round() as i32 + STEPS;
        for (sums, &k) in sums.iter_mut().zip(&spectra.ks) {
            let tried = [grid.nominal()].into_iter().chain(NO_SUPPLY);
            for (sum, f0) in sums.iter_mut().zip(tried) {
                *sum += levels(&power, spectra.bin_hz, f0, k)[step as usize];
            }
        }
    }
    let stands_out = |sums: &[f64]| score(sums[0], &sums[1..]) > 3.0;
    let ks = spectra.ks.iter().zip(&sums);
    ks.filter(|(_, sums)| stands_out(&sums[..]))
        .map(|(&k, _)| k)
        .collect()
}

fn spectra(x: &[f32], rate: u32, harmonics: usize) -> Option<Spectra> {
    let s = Settings {
        window_s: WINDOW_S,
        harmonics,
        ..Settings::default()
    };
    Spectra::new(x, rate, &s).ok()
}

fn powers(spectra: &Spectra) -> impl Iterator<Item = Vec<f64>> + '_ {
    spectra
        .transforms(HOP_S)
        .map(|window| window.iter().map(|(re, im)| re * re + im * im).collect())
}

fn drifts() -> impl Iterator<Item = f64> {
    (-STEPS..=STEPS).map(|i| i as f64 * STEP_HZ)
}

fn supplies_then_no_supply() -> impl Iterator<Item = f64> {
    SUPPLIES.map(Grid::nominal).into_iter().chain(NO_SUPPLY)
}

/// `ln(1 + P / median)`, so that one loud tone cannot outweigh all the other harmonics.
fn level(power: f64, median: f64) -> f64 {
    (power / (median + 1e-30)).ln_1p()
}

/// The level of harmonic `k` of `f0` at each drift, against the sound around it.
fn levels(power: &[f64], bin_hz: f64, f0: f64, k: usize) -> Vec<f64> {
    let kf = k as f64;
    let at = |f: f64| ((kf * f / bin_hz).round() as usize).min(power.len() - 1);
    let beside = (3.0 * kf.sqrt() / bin_hz) as usize;
    let span = STEPS as f64 * STEP_HZ;
    let (first, last) = (at(f0 - span), at(f0 + span));
    let around = first.saturating_sub(beside)..(last + beside).min(power.len());
    let mut typical = median(power[around].to_vec());
    if k >= SWEEP_WIDER_THAN_LINE {
        typical = typical.max(median(power[first..=last].to_vec()));
    }
    drifts()
        .map(|d| level(power[at(f0 + d)], typical))
        .collect()
}

fn harmonic_levels(spectra: &Spectra) -> Vec<Levels> {
    let share = 1.0 / (spectra.ks.len() as f64).sqrt();
    let mut out = vec![Levels::new(); SUPPLIES.len() + NO_SUPPLY.len()];
    for power in powers(spectra) {
        for (out, f0) in out.iter_mut().zip(supplies_then_no_supply()) {
            let mut sum = vec![0.0; drifts().count()];
            for &k in &spectra.ks {
                add(&mut sum, &levels(&power, spectra.bin_hz, f0, k), share);
            }
            out.push(sum);
        }
    }
    out
}

fn add(sum: &mut [f64], v: &[f64], share: f64) {
    sum.iter_mut().zip(v).for_each(|(s, v)| *s += share * v);
}

fn sideband_levels(x: &[f32], rate: u32) -> Option<Vec<Levels>> {
    let top = SIDEBAND_HARMONICS as f64 * 60.0 + SIDEBANDS_TO_HZ;
    let whole = Whole::new(x, rate, top)?;
    let shrink = whole.shrink_to(4.0 * SIDEBANDS_TO_HZ);
    let window = (WINDOW_S * whole.rate / shrink as f64).round() as usize;
    let window_twiddles = twiddles((8 * window).next_power_of_two());
    let share = 1.0 / (SIDEBAND_HARMONICS as f64).sqrt();
    Some(
        supplies_then_no_supply()
            .map(|f0| {
                let mut sum = Levels::new();
                for k in 1..=SIDEBAND_HARMONICS {
                    let one = squared_levels(&whole, f0, k, shrink, &window_twiddles);
                    sum.resize(one.len(), vec![0.0; drifts().count()]);
                    for (sum, one) in sum.iter_mut().zip(&one) {
                        add(sum, one, share);
                    }
                }
                sum
            })
            .collect(),
    )
}

/// The spectrum of a whole signal, from which narrow bands are cut.
pub(crate) struct Whole {
    re: Vec<f64>,
    im: Vec<f64>,
    /// Samples per second of the signal behind the spectrum.
    pub rate: f64,
    pub seconds: f64,
}

impl Whole {
    /// `None` when the rate is too low to hold sound up to `top_hz`, or there is next to no sound.
    pub fn new(x: &[f32], rate: u32, top_hz: f64) -> Option<Self> {
        let (mut re, rate) = decimate(x, rate, top_hz / 0.36);
        if top_hz > 0.48 * rate || re.len() < rate as usize {
            return None;
        }
        let seconds = re.len() as f64 / rate;
        let n = re.len().next_power_of_two();
        re.resize(n, 0.0);
        let mut im = vec![0.0; n];
        fft(&mut re, &mut im, &twiddles(n));
        Some(Whole {
            re,
            im,
            rate,
            seconds,
        })
    }

    /// The largest power of two that leaves a band at least `rate` samples a second.
    pub fn shrink_to(&self, rate: f64) -> usize {
        1 << (self.rate / rate).log2() as u32
    }

    /// The sound between two distances, in Hz, either side of `centre_hz`, moved down to 0 Hz and
    /// sampled `shrink` times slower. The second value is how far from 0 Hz the centre came to lie.
    pub fn cut(
        &self,
        centre_hz: f64,
        distances: [f64; 2],
        shrink: usize,
    ) -> (Vec<(f64, f64)>, f64) {
        let bin_hz = self.rate / self.re.len() as f64;
        let centre = (centre_hz / bin_hz).round() as usize;
        let n = self.re.len() / shrink;
        let from = (distances[0] / bin_hz).ceil() as usize;
        let to = (distances[1] / bin_hz) as usize;
        let (mut re, mut im) = (vec![0.0; n], vec![0.0; n]);
        for d in from..=to {
            for (i, o) in [(centre + d, d), (centre - d, (n - d) % n)] {
                (re[o], im[o]) = (self.re[i], -self.im[i]);
            }
        }
        // A forward transform of the conjugate is the conjugate of the inverse transform.
        fft(&mut re, &mut im, &twiddles(n));
        let samples = (self.seconds * self.rate / shrink as f64) as usize;
        let band = re.into_iter().zip(im).map(|(a, b)| (a, -b));
        let off = centre_hz - centre as f64 * bin_hz;
        (band.take(samples).collect(), off)
    }
}

/// The level of the squared sidebands of harmonic `k` of `f0` at each drift.
fn squared_levels(
    whole: &Whole,
    f0: f64,
    k: usize,
    shrink: usize,
    twiddle: &[(f64, f64)],
) -> Levels {
    let kf = k as f64;
    let distances = [SIDEBANDS_FROM_HZ * kf, SIDEBANDS_TO_HZ];
    let (band, off) = whole.cut(kf * f0, distances, shrink);
    let square = |(a, b): (f64, f64)| (a * a - b * b, 2.0 * a * b);
    let y: Vec<(f64, f64)> = band.into_iter().map(square).collect();
    let rate = whole.rate / shrink as f64;
    let window = (WINDOW_S * rate).round() as usize;
    let n = 2 * twiddle.len();
    let bin = |f: f64| (f * n as f64 / rate).round().rem_euclid(n as f64) as usize % n;
    let half = (0.5 * SIDEBANDS_TO_HZ * n as f64 / rate) as usize;
    let starts = (0..).map(|i| (i as f64 * HOP_S * rate).round() as usize);
    starts
        .take_while(|start| start + window <= y.len())
        .map(|start| {
            let (mut re, mut im) = (vec![0.0; n], vec![0.0; n]);
            for (i, v) in y[start..start + window].iter().enumerate() {
                let hann = 0.5 - 0.5 * (2.0 * PI * i as f64 / (window - 1) as f64).cos();
                (re[i], im[i]) = (hann * v.0, hann * v.1);
            }
            fft(&mut re, &mut im, twiddle);
            let power: Vec<f64> = re.iter().zip(&im).map(|(a, b)| a * a + b * b).collect();
            let typical = median(power[..half].to_vec()).max(median(power[n - half..].to_vec()));
            drifts()
                .map(|d| level(power[bin(2.0 * (off + kf * d))], typical))
                .collect()
        })
        .collect()
}

/// How far `one` lies above the mean of `others`, in their standard deviations.
fn score(one: f64, others: &[f64]) -> f64 {
    let n = others.len() as f64;
    let mean = others.iter().sum::<f64>() / n;
    let spread = (others.iter().map(|v| (v - mean).powi(2)).sum::<f64>() / n).sqrt();
    if spread > 0.0 {
        (one - mean) / spread
    } else {
        0.0
    }
}

/// The better of the two supplies. `tried` holds the levels at both, then at [`NO_SUPPLY`].
fn strongest(tried: Vec<Levels>) -> Option<Line> {
    let followed: Vec<_> = tried.iter().map(follow).collect::<Option<_>>()?;
    let (supplies, others) = followed.split_at(SUPPLIES.len());
    let others: Vec<f64> = others.iter().map(|v| v.0).collect();
    SUPPLIES
        .into_iter()
        .zip(supplies)
        .map(|(grid, (total, drift))| Line {
            grid,
            score: score(*total, &others),
            track: drift.iter().map(|d| grid.nominal() + d).collect(),
        })
        .max_by(|a, b| a.score.total_cmp(&b.score))
}

/// The drifting line with the highest total level, less the cost of its drift: that total per
/// window, and the drift in each.
fn follow(levels: &Levels) -> Option<(f64, Vec<f64>)> {
    let best = |v: &mut dyn Iterator<Item = f64>| {
        v.enumerate()
            .fold((0, f64::NEG_INFINITY), |m, x| if x.1 > m.1 { x } else { m })
    };
    let mut total = levels.first()?.clone();
    let mut came_from = Vec::with_capacity(levels.len());
    for level in &levels[1..] {
        let steps: Vec<(usize, f64)> = (0..level.len())
            .map(|to| {
                let cost = |from: usize| from.abs_diff(to) as f64 * STEP_HZ / DRIFT_HZ;
                best(&mut total.iter().enumerate().map(|(from, t)| t - cost(from)))
            })
            .collect();
        total = steps.iter().zip(level).map(|(s, l)| s.1 + l).collect();
        came_from.push(steps.into_iter().map(|s| s.0).collect::<Vec<_>>());
    }
    let (mut at, sum) = best(&mut total.into_iter());
    let mut path = vec![at];
    for steps in came_from.iter().rev() {
        at = steps[at];
        path.push(at);
    }
    let drift = |at: usize| (at as i32 - STEPS) as f64 * STEP_HZ;
    let path = path.into_iter().rev().map(drift).collect();
    Some((sum / levels.len() as f64, path))
}

#[cfg(test)]
mod tests {
    use super::*;

    const RATE: u32 = 8000;

    fn noise(seed: u64, secs: u32) -> Vec<f32> {
        let mut state = seed;
        let mut uniform = || {
            state = state
                .wrapping_mul(6364136223846793005)
                .wrapping_add(1442695040888963407);
            (state >> 40) as f32 / (1u64 << 24) as f32
        };
        (0..secs * RATE)
            .map(|_| 0.014 * ((0..6).map(|_| uniform()).sum::<f32>() - 3.0))
            .collect()
    }

    #[test]
    fn deny_taking_the_noise_scrub_fills_in_for_hum() {
        let scores = (1..=4).map(|seed| {
            let mut x = [noise(seed, 60)];
            crate::replace_always(&mut x, RATE, &[], &Settings::default()).unwrap();
            search(&x[0], RATE, HARMONICS).unwrap().harmonics.score
        });
        let mean = scores.sum::<f64>() / 4.0;
        assert!(mean < 4.5, "{mean:.1}");
    }

    #[test]
    fn deny_missing_a_harmonic_with_hum_or_replacing_most_others() {
        let mut x = noise(6, 120);
        let mut cycles = 0.0;
        for (i, v) in x.iter_mut().enumerate() {
            let t = i as f64 / RATE as f64;
            cycles += (50.0 + 0.03 * (2.0 * PI * t / 17.0).sin()) / RATE as f64;
            for k in [2.0, 4.0, 6.0] {
                *v += (0.0003 * (2.0 * PI * k * cycles).sin()) as f32;
            }
        }
        let line = search(&x, RATE, HARMONICS).unwrap().harmonics;
        assert!(line.score > 6.0, "the hum must be found: {:.1}", line.score);
        let chosen = carriers(&x, RATE, line.grid, &line.track, HARMONICS);
        assert!([2, 4, 6].iter().all(|k| chosen.contains(k)), "{chosen:?}");
        assert!(chosen.len() <= 7, "{chosen:?}");
    }

    #[test]
    fn deny_judging_a_clip_too_short_to_follow() {
        assert!(search(&noise(5, 15), RATE, HARMONICS).is_none());
        assert!(search(&noise(5, 16), RATE, HARMONICS).is_some());
    }
}
