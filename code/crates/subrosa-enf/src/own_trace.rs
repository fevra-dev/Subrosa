//! Trying a removed trace on the scrubbed audio, as someone holding the grid's log would
//! (ADR-0013, X1).
//!
//! The trace read before a scrub is matched against the result, and so are altered copies of it:
//! shifted in time, reversed and inverted. If the real one fits best, the result can still be dated.

use crate::{blind::Whole, median, Verdict};
use std::f64::consts::PI;

/// Shorter audio leaves too few copies to rank the trace against.
const SHORTEST_S: f64 = 30.0;
/// Copies are shifted by at least this much, and by this much less than the whole length at most.
const SHIFT_FROM_S: f64 = 10.0;
/// Shifts tried, at most. Each gives four copies.
const SHIFTS: usize = 50;
/// Points per second at which a trace is read.
const TRACE_RATE: f64 = 32.0;
const SMOOTH_S: f64 = 2.0;
/// The furthest a trace may stray from its median, at the fundamental.
const CLIP_HZ: f64 = 0.6;
/// The hum is added up in step with the trace for this long at a time.
const IN_STEP_S: f64 = 10.0;
/// Hum on harmonic `k` is looked for this far either side, times `k`, but no less than 2 Hz.
const CARRIER_HZ: f64 = 1.5;
const SIDEBANDS_HZ: [f64; 2] = [1.0, 16.0];
/// Squared sidebands reach twice as far, so this many samples a second hold them.
const BAND_RATE: f64 = 4.0 * SIDEBANDS_HZ[1];

type Bin = (f64, f64);

/// The drift of one supply, as read from a recording before it was scrubbed.
#[derive(Debug, Clone, PartialEq)]
pub struct Trace {
    /// Distance from the supply's centre frequency, in Hz.
    drift: Vec<f64>,
    /// Points of `drift` per second.
    rate: f64,
    /// Whether the drift was chosen to fit the sound on every harmonic, noise included. It then
    /// fits that sound best whether or not there is hum in it.
    chosen_to_fit: bool,
}

impl Trace {
    /// From the phase of harmonic `k` of a supply at `centre_hz`.
    pub(crate) fn from_harmonic(x: &[f32], rate: u32, centre_hz: f64, k: usize) -> Option<Self> {
        let kf = k as f64;
        let half_width = 0.5 * kf + 0.5;
        let whole = Whole::new(x, rate, kf * centre_hz + half_width)?;
        let shrink = whole.shrink_to(TRACE_RATE.max(2.0 * half_width));
        let (band, off) = whole.cut(kf * centre_hz, [0.0, half_width], shrink);
        let rate = whole.rate / shrink as f64;
        // The turn from one sample to the next is the frequency; the fraction unwraps it.
        let mut drift: Vec<f64> = band
            .windows(2)
            .map(|w| times(w[1], (w[0].0, -w[0].1)))
            .map(|(re, im)| (im.atan2(re) / (2.0 * PI) * rate - off) / kf)
            .collect();
        drift.push(*drift.last()?);
        let middle = median(drift.clone());
        let drift = smoothed(&drift, (SMOOTH_S * rate / 2.0) as usize)
            .into_iter()
            .map(|d| d.clamp(middle - CLIP_HZ, middle + CLIP_HZ))
            .collect();
        Some(Trace {
            drift,
            rate,
            chosen_to_fit: false,
        })
    }

    /// From the blind search: frequencies measured every `hop_s` seconds in windows of `window_s`.
    pub(crate) fn from_track(track: &[f64], hop_s: f64, window_s: f64, centre_hz: f64) -> Self {
        let last = track.len() - 1;
        let end = last as f64 * hop_s + window_s;
        let drift = (0..(end * TRACE_RATE) as usize)
            .map(|i| (i as f64 / TRACE_RATE - window_s / 2.0) / hop_s)
            .map(|at| at.clamp(0.0, last as f64))
            .map(|at| {
                let (i, part) = (at as usize, at.fract());
                track[i] + part * (track[(i + 1).min(last)] - track[i]) - centre_hz
            })
            .collect();
        Trace {
            drift,
            rate: TRACE_RATE,
            chosen_to_fit: true,
        }
    }

    /// The trace, then its altered copies.
    fn and_copies(&self) -> Vec<Vec<f64>> {
        let seconds = self.drift.len() as f64 / self.rate;
        let span = seconds - 2.0 * SHIFT_FROM_S;
        let step = (span / SHIFTS as f64).max(1.0);
        let shifts = (0..(span / step).round() as usize)
            .map(|i| ((SHIFT_FROM_S + i as f64 * step) * self.rate) as usize);
        let middle = median(self.drift.clone());
        let mut out = vec![self.drift.clone()];
        for shift in shifts {
            for (backwards, sign) in [(false, 1.0), (true, 1.0), (false, -1.0), (true, -1.0)] {
                let mut copy = self.drift.clone();
                if backwards {
                    copy.reverse();
                }
                copy.rotate_right(shift);
                copy.iter_mut()
                    .for_each(|d| *d = middle + sign * (*d - middle));
                out.push(copy);
            }
        }
        out
    }
}

/// Whether `trace` can still be read in any of the `signals`, on the harmonics of `centre_hz` that
/// were `replaced` or on all `examined`, or in the sidebands of either. Harmonics the trace was chosen
/// to fit count only if they were replaced since; [`crate::analyse`] searches the others again.
pub(crate) fn judge(
    signals: &[Vec<f32>],
    rate: u32,
    trace: &Trace,
    centre_hz: f64,
    replaced: &[usize],
    examined: &[usize],
) -> Verdict {
    let could_not = |why: &str| Verdict::CouldNotCheck(why.into());
    if (signals[0].len() as f64) < SHORTEST_S * rate as f64 {
        return could_not("too short to test the result");
    }
    let Some(top) = examined.iter().max() else {
        return could_not("the sample rate is too low to test the result");
    };
    let top = *top as f64 * centre_hz + carrier_half_width(*top).max(SIDEBANDS_HZ[1]);
    let copies = trace.and_copies();
    let mut totals = [[(); 2]; 2].map(|row| row.map(|()| vec![0.0; copies.len()]));
    for x in signals {
        let Some(whole) = Whole::new(x, rate, top) else {
            return could_not("the sample rate is too low to test the result");
        };
        let bands = Bands::new(&whole, centre_hz, examined);
        let fits: Vec<Vec<[f64; 2]>> = copies.iter().map(|c| bands.fit(c, trace.rate)).collect();
        for (i, k) in examined.iter().enumerate() {
            for (kind, totals) in totals.iter_mut().enumerate() {
                let one: Vec<f64> = fits.iter().map(|f| f[i][kind]).collect();
                let typical = one[1..].iter().sum::<f64>() / (one.len() - 1) as f64;
                if typical == 0.0 {
                    continue;
                }
                let ours = replaced.contains(k);
                let unfair = kind == 0 && trace.chosen_to_fit && !ours;
                for (total, counts) in totals.iter_mut().zip([ours, !unfair]) {
                    if counts {
                        total
                            .iter_mut()
                            .zip(&one)
                            .for_each(|(t, v)| *t += v / typical);
                    }
                }
            }
        }
    }
    let first = |v: &Vec<f64>| v[1..].iter().all(|other| v[0] > *other);
    if totals.iter().flatten().any(first) {
        Verdict::Found
    } else {
        Verdict::NotFound
    }
}

fn carrier_half_width(k: usize) -> f64 {
    (CARRIER_HZ * k as f64).max(2.0)
}

/// What is left at and beside each harmonic, shifted down to 0 Hz.
struct Bands {
    rate: f64,
    /// For each harmonic `k`: `k`, the sound at it, and the sidebands beside it, squared.
    each: Vec<(usize, Vec<Bin>, Vec<Bin>)>,
    in_step: [usize; 2],
}

impl Bands {
    fn new(whole: &Whole, centre_hz: f64, ks: &[usize]) -> Self {
        let widest = ks
            .iter()
            .map(|&k| carrier_half_width(k))
            .fold(0.0, f64::max);
        let shrink = whole.shrink_to(BAND_RATE.max(2.0 * widest));
        let rate = whole.rate / shrink as f64;
        let each = ks
            .iter()
            .map(|&k| {
                let at = |distances| {
                    let (band, off) = whole.cut(k as f64 * centre_hz, distances, shrink);
                    let turned = band.into_iter().enumerate().map(move |(i, v)| {
                        let (s, c) = (2.0 * PI * off * i as f64 / rate).sin_cos();
                        times(v, (c, -s))
                    });
                    turned.collect::<Vec<Bin>>()
                };
                let squared = at(SIDEBANDS_HZ).into_iter().map(|v| times(v, v)).collect();
                (k, at([0.0, carrier_half_width(k)]), squared)
            })
            .collect();
        let stretch = |seconds: f64| (seconds * rate) as usize;
        Bands {
            rate,
            each,
            in_step: [
                stretch(IN_STEP_S),
                stretch(IN_STEP_S.min(whole.seconds / 4.0)),
            ],
        }
    }

    /// For each harmonic, how well hum with this drift fits the sound at it and its sidebands.
    fn fit(&self, drift: &[f64], drift_rate: f64) -> Vec<[f64; 2]> {
        let mut cycles = vec![0.0];
        for d in drift {
            cycles.push(cycles[cycles.len() - 1] + d / drift_rate);
        }
        let samples = self.each.first().map_or(0, |b| b.1.len());
        let turns: Vec<Bin> = (0..samples)
            .map(|i| (i as f64 / self.rate * drift_rate).min(drift.len() as f64 - 1e-9))
            .map(|at| {
                let (i, part) = (at as usize, at.fract());
                let (s, c) =
                    (2.0 * PI * (cycles[i] + part * (cycles[i + 1] - cycles[i]))).sin_cos();
                (c, -s)
            })
            .collect();
        let mut turned = vec![(1.0, 0.0); samples];
        let mut turned_by = 0;
        self.each
            .iter()
            .map(|(k, carrier, squared)| {
                while turned_by < *k {
                    turned
                        .iter_mut()
                        .zip(&turns)
                        .for_each(|(v, t)| *v = times(*v, *t));
                    turned_by += 1;
                }
                let sums = |x: &[Bin], stretch: usize, turn: fn(Bin) -> Bin| {
                    x.chunks_exact(stretch)
                        .zip(turned.chunks_exact(stretch))
                        .map(|(x, turned)| {
                            x.iter().zip(turned).fold((0.0, 0.0), |sum, (v, t)| {
                                let v = times(*v, turn(*t));
                                (sum.0 + v.0, sum.1 + v.1)
                            })
                        })
                        .map(|(re, im)| re * re + im * im)
                        .collect::<Vec<f64>>()
                };
                let carrier = sums(carrier, self.in_step[0], |t| t);
                let sidebands = sums(squared, self.in_step[1], |t| times(t, t));
                [
                    carrier.iter().sum(),
                    sidebands.iter().map(|v| v.sqrt()).sum(),
                ]
            })
            .collect()
    }
}

fn times(a: Bin, b: Bin) -> Bin {
    (a.0 * b.0 - a.1 * b.1, a.0 * b.1 + a.1 * b.0)
}

/// A Hann-weighted mean over `side` points either side; the ends are repeated.
fn smoothed(v: &[f64], side: usize) -> Vec<f64> {
    let hann: Vec<f64> = (0..=2 * side)
        .map(|i| 0.5 - 0.5 * (PI * i as f64 / side as f64).cos())
        .collect();
    let total: f64 = hann.iter().sum();
    (0..v.len())
        .map(|at| {
            let point = |i: usize| v[(at + i).saturating_sub(side).min(v.len() - 1)];
            let sum: f64 = hann.iter().enumerate().map(|(i, h)| h * point(i)).sum();
            sum / total
        })
        .collect()
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::Settings;

    const RATE: u32 = 2000;
    const SECS: usize = 60;

    fn uniform(seed: u64) -> impl FnMut() -> f64 {
        let mut state = seed;
        move || {
            state = state
                .wrapping_mul(6364136223846793005)
                .wrapping_add(1442695040888963407);
            (state >> 40) as f64 / (1u64 << 24) as f64 - 0.5
        }
    }

    /// Noise and hum on harmonics 1 and 2 of 50 Hz, and its drift every second.
    fn recording(seed: u64) -> (Vec<f32>, Vec<f64>) {
        let mut uniform = uniform(seed);
        const ALIKE_BETWEEN_SEEDS: usize = 20;
        for _ in 0..ALIKE_BETWEEN_SEEDS {
            uniform();
        }
        let swings: Vec<(f64, f64)> = (0..6)
            .map(|_| (15.0 + 20.0 * uniform(), 7.0 * uniform()))
            .collect();
        let drift = |t: f64| {
            let swing = |(period, start): &(f64, f64)| (2.0 * PI * t / period + start).sin();
            0.03 * swings.iter().map(swing).sum::<f64>()
        };
        let mut cycles = 0.0;
        let x = (0..SECS * RATE as usize)
            .map(|i| {
                cycles += (50.0 + drift(i as f64 / RATE as f64)) / RATE as f64;
                let hum = (2.0 * PI * cycles).sin() + (4.0 * PI * cycles).sin();
                (0.02 * hum + 0.03 * uniform()) as f32
            })
            .collect();
        (x, (0..SECS).map(|t| 50.0 + drift(t as f64)).collect())
    }

    fn verdict(x: &[f32], trace: &Trace) -> Verdict {
        judge(&[x.to_vec()], RATE, trace, 50.0, &[1, 2], &[1, 2, 3])
    }

    #[test]
    fn deny_a_trace_that_does_not_fit_its_own_recording() {
        for seed in 1..=5 {
            let (x, drift) = recording(seed);
            for k in [1, 2] {
                let trace = Trace::from_harmonic(&x, RATE, 50.0, k).unwrap();
                assert_eq!(verdict(&x, &trace), Verdict::Found, "seed {seed}, {k}");
            }
            let track: Vec<f64> = (0..=26).map(|i| drift[2 * i + 4]).collect();
            let trace = Trace::from_track(&track, 2.0, 8.0, 50.0);
            assert_eq!(verdict(&x, &trace), Verdict::Found, "seed {seed}, track");
        }
    }

    #[test]
    fn deny_hum_left_on_a_harmonic_that_was_not_replaced() {
        for seed in 1..=5 {
            let (x, _) = recording(seed);
            let trace = Trace::from_harmonic(&x, RATE, 50.0, 1).unwrap();
            let left = judge(&[x], RATE, &trace, 50.0, &[3], &[1, 2, 3]);
            assert_eq!(left, Verdict::Found, "seed {seed}");
        }
    }

    #[test]
    fn deny_taking_noise_the_search_followed_for_hum() {
        let refused = (1..=6).filter(|&seed| {
            let mut uniform = uniform(seed);
            let x: Vec<f32> = (0..SECS * 4000).map(|_| 0.03 * uniform() as f32).collect();
            let line = crate::blind::search(&x, 4000, 20).unwrap().harmonics;
            let trace = Trace::from_track(&line.track, 2.0, 8.0, 50.0);
            let every: Vec<usize> = (1..=20).collect();
            judge(&[x], 4000, &trace, 50.0, &[], &every) == Verdict::Found
        });
        let refused = refused.count();
        assert!(refused <= 1, "{refused} of 6");
    }

    #[test]
    fn deny_failing_on_high_harmonics() {
        const RATE: u32 = 11025;
        let mut uniform = uniform(8);
        let mut cycles = 0.0;
        let x: Vec<f32> = (0..32 * RATE as usize)
            .map(|i| {
                let t = i as f64 / RATE as f64;
                let drift = 0.03 * (2.0 * PI * t / 17.0).sin() + 0.02 * (2.0 * PI * t / 7.3).sin();
                cycles += (50.0 + drift) / RATE as f64;
                let hum = (2.0 * PI * cycles).sin() + (2.0 * PI * 66.0 * cycles).sin();
                (0.02 * hum + 0.03 * uniform()) as f32
            })
            .collect();
        let trace = Trace::from_harmonic(&x, RATE, 50.0, 1).unwrap();
        let left = judge(&[x], RATE, &trace, 50.0, &[66], &[66]);
        assert_eq!(left, Verdict::Found);
    }

    #[test]
    fn deny_passing_when_nothing_can_be_compared() {
        let (x, _) = recording(1);
        let trace = Trace::from_harmonic(&x, RATE, 50.0, 1).unwrap();
        let none = judge(std::slice::from_ref(&x), RATE, &trace, 50.0, &[1], &[]);
        assert!(matches!(none, Verdict::CouldNotCheck(_)), "{none:?}");
        let short = &x[..29 * RATE as usize];
        assert!(matches!(verdict(short, &trace), Verdict::CouldNotCheck(_)));
        let (mut shorter, s) = ([x[..6 * RATE as usize].to_vec()], Settings::default());
        let removed = crate::scrub(&mut shorter, RATE, &s).unwrap();
        assert!(!removed.is_empty());
        for removed in removed {
            let none = crate::still_readable(&shorter, RATE, &removed, &s);
            assert!(matches!(none, Verdict::CouldNotCheck(_)), "{none:?}");
        }
    }
}
