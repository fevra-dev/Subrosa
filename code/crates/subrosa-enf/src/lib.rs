//! # subrosa-enf — find and remove the mains-hum trace in audio
//!
//! **Unaudited reference implementation** for teaching and engagement
//! scaffolding (ADR-0002, ADR-0013). Not published to crates.io. Production use
//! requires an audit.
//!
//! Serves **A3 / P1** (collection limitation): a recording made near mains
//! power picks up the grid's hum at 50 or 60 Hz and its harmonics. The grid's
//! frequency wanders a little, the same way everywhere on one synchronous
//! grid, and utilities and forensic labs log it. Matching the wander in a
//! recording against those logs can date the recording, and narrow down which
//! grid it was made on. That is useful for proving a recording authentic, and
//! unwelcome for a source who must stay anonymous. The trace is collected
//! incidentally, so minimizing it is a collection-limitation step. See
//! `skills/metadata-hygiene/references/enf-trace.md`.
//!
//! Relevant taxonomy records, axis A3 (collection limitation): the GDPR's data
//! minimisation principle in `taxonomy/regulatory-taxonomy--eu-gdpr-uk.md` and
//! PHIPA's necessity test in `taxonomy/regulatory-taxonomy--ca-on-phipa.md`.
//!
//! [`analyse`] reports whether a trace is present and extracts it.
//! [`scrub`] replaces it with noise, on the harmonics that carry it. A scrub is only done when
//! [`analyse`] and [`still_readable`] both answer [`Verdict::NotFound`] on the result;
//! [`Verdict::CouldNotCheck`] is not a pass.
//!
//! # Preconditions
//!
//! A library can filter one signal. It cannot make a recording anonymous. The
//! wrapping workflow must ensure:
//! - the source is protected at capture where possible: battery power, away
//!   from mains wiring, transformers and fluorescent or LED drivers;
//! - container metadata, file timestamps and other content (voices, room sound,
//!   background events) are dealt with separately (`metadata-hygiene`);
//! - video is handled separately: lighting flicker carries the same trace into
//!   the picture, and this crate reads audio only;
//! - the unscrubbed original is protected like the source itself;
//! - the people relying on the recording accept that a scrubbed file can no
//!   longer be checked against grid logs. Removing the trace also removes a way
//!   to prove the recording is genuine.
//!
//! **Known limits (ADR-0013): do not rely on this crate to protect a source yet.**
//! [`Verdict::NotFound`] means no hum stands out, not that there is none.
//! - X1: hum whose level is modulated (automatic gain control, a compressor) also carries the trace
//!   in sidebands a few hertz either side of each harmonic. [`scrub`] and [`replace_always`] leave
//!   them. [`still_readable`] sees them when the hum is loud, and mostly not when it is quiet.
//! - X2: [`analyse`] weighs the channels to find hum under sound panned unequally. Very quiet hum
//!   there can be missed, and sound that moves between the channels was not tested.
//! - Y5: clipping spreads loud hum onto harmonics where it is too quiet to notice. [`scrub`] leaves
//!   it there, [`replace_always`] covers it. Resampling without a filter folds hum to places between
//!   the harmonics, where nothing looks.
//! - G10: quieter hum can still be matched by someone who holds the grid's log, and [`scrub`] leaves
//!   it alone. [`replace_always`] covers its first twenty harmonics, not the ones above.
//!
//! There is deliberately **no** function to add a hum from another time or
//! place: that would forge evidence (ADR-0013).
//!
//! Over digital silence even a heavily attenuated hum stays trackable, because
//! there is no noise to bury it in: [`analyse`] will then still report it after
//! [`scrub`], and the CLI refuses to call the file clean. That is correct.
//!
//! ```
//! use subrosa_enf::{analyse, scrub, Settings, Verdict};
//! let rate = 2000;
//! let mut seed = 1u64;
//! let mut noise = move || {
//!     seed = seed.wrapping_mul(6364136223846793005).wrapping_add(1);
//!     (seed >> 40) as f64 / (1u64 << 24) as f64 - 0.5
//! };
//! let mut x = vec![(0..rate as usize * 30)
//!     .map(|n| {
//!         let t = n as f64 / rate as f64;
//!         (0.02 * (2.0 * std::f64::consts::PI * 60.0 * t).sin() + 0.05 * noise()) as f32
//!     })
//!     .collect::<Vec<f32>>()];
//! let s = Settings::default();
//! assert_eq!(analyse(&x, rate, &s).verdict, Verdict::Found);
//! scrub(&mut x, rate, &s).unwrap();
//! assert_eq!(analyse(&x, rate, &s).verdict, Verdict::NotFound);
//! ```

#![forbid(unsafe_code)]

mod blind;
pub mod own_trace;
pub mod wav;
mod weigh;

use std::f64::consts::PI;
use weigh::{Band, Weigher};

/// Nominal mains frequency of a power grid.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Grid {
    /// 50 Hz: Europe, most of Asia, Africa and Oceania, eastern Japan.
    Hz50,
    /// 60 Hz: the Americas (mostly), South Korea, Taiwan, western Japan.
    Hz60,
}

impl Grid {
    /// The nominal frequency in Hz.
    pub fn nominal(self) -> f64 {
        match self {
            Grid::Hz50 => 50.0,
            Grid::Hz60 => 60.0,
        }
    }
}

/// Analysis and scrub parameters.
#[derive(Debug, Clone, PartialEq)]
pub struct Settings {
    /// Analysis window in seconds. Longer windows resolve finer frequency changes.
    pub window_s: f64,
    /// Step between windows in seconds.
    pub hop_s: f64,
    /// How far from 50 or 60 Hz a supply is searched for, in Hz.
    pub supply_hz: f64,
    /// How far the hum may wander from its own centre, at the fundamental, in Hz.
    pub wander_hz: f64,
    /// Highest harmonic examined and removed (capped below Nyquist).
    pub harmonics: usize,
    /// Notch width at the fundamental, in Hz; harmonic `k` gets `k` times this.
    pub notch_width_hz: f64,
    /// A harmonic counts as hum when its peak stands this many dB above its neighbourhood.
    pub detect_db: f64,
    /// Once hum is found, its other harmonics are notched from this many dB.
    pub presence_db: f64,
}

impl Default for Settings {
    fn default() -> Self {
        Settings {
            window_s: 8.0,
            hop_s: 1.0,
            supply_hz: 1.0,
            wander_hz: 0.2,
            harmonics: 20,
            notch_width_hz: 1.0,
            detect_db: 6.0,
            presence_db: 3.0,
        }
    }
}

/// The answer to "does this audio carry a mains-hum trace?".
#[derive(Debug, Clone, PartialEq)]
pub enum Verdict {
    /// A trace is present.
    Found,
    /// The audio was measured and no trace stands above [`Settings::detect_db`].
    NotFound,
    /// No answer, and why. Never treat this as [`Verdict::NotFound`].
    CouldNotCheck(String),
}

/// How strongly one harmonic stands out.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Harmonic {
    /// 1 for the fundamental, 2 for the second harmonic, and so on.
    pub k: usize,
    /// Height of the peak above the local noise in dB, in the stretch where it is strongest.
    pub snr_db: f64,
}

/// How a trace was found.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Evidence {
    /// One or more harmonics stand out by themselves.
    Harmonics,
    /// None does, but all harmonics together drift as one supply.
    Drift,
    /// Sound beside the first three harmonics drifts with a supply: hum whose level was changed.
    /// [`scrub`] does not remove it.
    Sidebands,
}

/// What [`analyse`] found.
#[derive(Debug, Clone, PartialEq)]
pub struct Report {
    /// Whether a trace is present.
    pub verdict: Verdict,
    /// How the trace was found; `None` unless the verdict is [`Verdict::Found`].
    pub evidence: Option<Evidence>,
    /// The grid whose harmonics stand out most.
    pub grid: Grid,
    /// The supply frequency the harmonics fit best, in Hz.
    pub centre_hz: f64,
    /// Per-harmonic strength at `centre_hz`. Empty when the trace was read from several together.
    pub harmonics: Vec<Harmonic>,
    /// The harmonic the trace was read from, or 1 when that was several together.
    pub best: usize,
    /// The extracted trace: one frequency per window, scaled to the fundamental, in Hz.
    /// This series is what would be matched against grid logs.
    pub track: Vec<f64>,
    /// Seconds between consecutive points of `track`.
    pub hop_s: f64,
    /// The mix of the channels the trace stands out in most: one weight per channel, unit length.
    /// Empty when nothing could be measured.
    pub mix: Vec<f64>,
}

impl Report {
    /// Standard deviation of the trace in millihertz: the wander a match would use.
    pub fn wander_mhz(&self) -> f64 {
        std_dev(&self.track) * 1000.0
    }
}

/// Low-pass and decimate to at least `target` Hz (content kept below 0.38 of the new rate).
fn decimate(x: &[f32], rate: u32, target: f64) -> (Vec<f64>, f64) {
    let factor = ((rate as f64 / target).floor() as usize).max(1);
    let out_rate = rate as f64 / factor as f64;
    if factor == 1 {
        return (x.iter().map(|&v| v as f64).collect(), out_rate);
    }
    // Long enough that content above the new Nyquist is ~70 dB down before it can fold back.
    let taps = 32 * factor + 1;
    let fc = 0.40 / factor as f64; // cycles per input sample
    let mid = (taps / 2) as f64;
    let h: Vec<f64> = (0..taps)
        .map(|i| {
            let m = i as f64 - mid;
            let sinc = if m == 0.0 {
                2.0 * fc
            } else {
                (2.0 * PI * fc * m).sin() / (PI * m)
            };
            let w = 0.42 - 0.5 * (2.0 * PI * i as f64 / (taps - 1) as f64).cos()
                + 0.08 * (4.0 * PI * i as f64 / (taps - 1) as f64).cos();
            sinc * w
        })
        .collect();
    let out = (0..x.len() / factor)
        .map(|j| {
            let c = j * factor;
            h.iter()
                .enumerate()
                .map(|(i, hi)| {
                    let idx = c as isize + i as isize - mid as isize;
                    if idx < 0 || idx as usize >= x.len() {
                        0.0
                    } else {
                        hi * x[idx as usize] as f64
                    }
                })
                .sum()
        })
        .collect();
    (out, out_rate)
}

/// Decimated rate that keeps harmonics up to `h` of a 60 Hz grid (and their noise bands) below 0.38 of it.
fn target_rate(h: usize) -> f64 {
    (60.0 * (h.max(1) as f64 + 1.0) / 0.38).max(1000.0)
}

/// In-place radix-2 FFT of `re + i*im`; the length must be a power of two.
fn fft(re: &mut [f64], im: &mut [f64], twiddle: &[(f64, f64)]) {
    let n = re.len();
    let shift = usize::BITS - n.trailing_zeros();
    for i in 0..n {
        let j = i.reverse_bits() >> shift;
        if i < j {
            re.swap(i, j);
            im.swap(i, j);
        }
    }
    let mut half = 1;
    while half < n {
        let stride = n / (2 * half);
        for start in (0..n).step_by(2 * half) {
            for i in 0..half {
                let (c, s) = twiddle[i * stride];
                let (a, b) = (start + i, start + i + half);
                let (x, y) = (re[b] * c - im[b] * s, re[b] * s + im[b] * c);
                (re[b], im[b]) = (re[a] - x, im[a] - y);
                (re[a], im[a]) = (re[a] + x, im[a] + y);
            }
        }
        half *= 2;
    }
}

fn median(mut v: Vec<f64>) -> f64 {
    if v.is_empty() {
        return f64::NAN;
    }
    v.sort_by(|a, b| a.total_cmp(b));
    v[v.len() / 2]
}

fn std_dev(v: &[f64]) -> f64 {
    if v.len() < 2 {
        return 0.0;
    }
    let m = v.iter().sum::<f64>() / v.len() as f64;
    (v.iter().map(|x| (x - m).powi(2)).sum::<f64>() / (v.len() - 1) as f64).sqrt()
}

/// Supply frequencies tried, in Hz: every 0.1 Hz around each nominal frequency.
fn supplies(s: &Settings) -> Vec<(Grid, f64)> {
    let n = ((s.supply_hz - s.wander_hz).max(0.0) / 0.1).round() as i64;
    [Grid::Hz50, Grid::Hz60]
        .into_iter()
        .flat_map(|g| (-n..=n).map(move |i| (g, g.nominal() + i as f64 * 0.1)))
        .collect()
}

/// The bins that decide about harmonic `k` of a supply at `f0`.
fn band(bin_hz: f64, bins: usize, f0: f64, k: usize, s: &Settings) -> Band {
    let kf = k as f64;
    let at = |f: f64| ((f / bin_hz).round() as usize).min(bins - 1);
    let (near, far) = neighbourhood(k, s);
    Band {
        sweep: at(kf * (f0 - s.wander_hz))..=at(kf * (f0 + s.wander_hz)),
        beside: [
            at(kf * f0 - far)..=at(kf * f0 - near),
            at(kf * f0 + near)..=at(kf * f0 + far),
        ],
    }
}

/// Peak of harmonic `k` of a supply at `f0`: (frequency scaled to the fundamental, dB above the
/// strongest neighbour 1 to 3 Hz away, scaled up with `k`). Max against max, so noise scores below 0.
/// `power` covers [`Band::all`].
fn peak(power: &[f64], band: &Band, bin_hz: f64, f0: f64, k: usize) -> (f64, f64) {
    let kf = k as f64;
    let first = *band.all().start();
    let top = |bins: &std::ops::RangeInclusive<usize>| {
        bins.clone().map(|b| b - first).fold((0, 0.0), |m, i| {
            if power[i] > m.1 {
                (i, power[i])
            } else {
                m
            }
        })
    };
    let (i, p) = top(&band.sweep);
    if p == 0.0 {
        return (f0, 0.0); // digital silence: no peak, so no frequency to report
    }
    let noise = top(&band.beside[0]).1.max(top(&band.beside[1]).1);
    let off = if i > 0 && i + 1 < power.len() {
        let (a, b, c) = (power[i - 1], power[i], power[i + 1]);
        let d = a - 2.0 * b + c;
        if d.abs() > f64::EPSILON * b {
            (0.5 * (a - c) / d).clamp(-0.5, 0.5)
        } else {
            0.0
        }
    } else {
        0.0
    };
    (
        ((first + i) as f64 + off) * bin_hz / kf,
        10.0 * ((p + 1e-30) / (noise + 1e-30)).log10(),
    )
}

/// Windows per stretch when scoring: hum has to last about half of one (some 15 s) to count.
const STRETCH: usize = 24;

/// Highest median over any stretch of consecutive windows, so hum in part of a file still counts.
fn strongest_stretch(v: &[(f64, f64)]) -> (f64, usize) {
    let last = v.len().saturating_sub(STRETCH);
    (0..=last)
        .step_by(STRETCH / 3)
        .chain([last])
        .map(|a| {
            let part = &v[a..(a + STRETCH).min(v.len())];
            (median(part.iter().map(|x| x.1).collect()), a)
        })
        .fold((f64::NEG_INFINITY, 0), |m, x| if x.0 > m.0 { x } else { m })
}

/// How closely the supply frequencies implied by two harmonics must agree, in Hz.
const AGREE_HZ: f64 = 0.05;

/// Rotations for [`fft`] of `n` points.
fn twiddles(n: usize) -> Vec<(f64, f64)> {
    (0..n / 2)
        .map(|i| 2.0 * PI * i as f64 / n as f64)
        .map(|turn| (turn.cos(), -turn.sin()))
        .collect()
}

/// Median frequency, at the fundamental, over the stretch starting at window `a`.
fn stretch_centre(v: &[(f64, f64)], a: usize) -> f64 {
    median(
        v[a..(a + STRETCH).min(v.len())]
            .iter()
            .map(|x| x.0)
            .collect(),
    )
}

fn could_not_check(why: String, s: &Settings) -> Report {
    Report {
        verdict: Verdict::CouldNotCheck(why),
        evidence: None,
        grid: Grid::Hz50,
        centre_hz: Grid::Hz50.nominal(),
        harmonics: Vec::new(),
        best: 1,
        track: Vec::new(),
        hop_s: s.hop_s,
        mix: Vec::new(),
    }
}

/// Whether harmonics `hits` of a supply at `f0` are hum rather than a musical note.
///
/// `hits` already agree on one supply. They count unless all are multiples of 3 or more: hum shows on
/// 1, 2, 3 or, from rectifiers and lighting, on 2, 4, 6, while a note at 247 Hz shows only on 5, 10,
/// 15. Away from nominal, where chords line up by chance, it takes three. A single harmonic counts
/// only among the first four of a nominal supply, where no tempered note lies.
fn is_hum(hits: &[usize], f0: f64, nominal: f64) -> bool {
    let gcd = |mut a: usize, mut b: usize| {
        while b != 0 {
            (a, b) = (b, a % b);
        }
        a
    };
    let nominal_supply = (f0 - nominal).abs() < 0.25;
    match hits {
        [] => false,
        [k] => *k <= 4 && nominal_supply,
        _ => (nominal_supply || hits.len() > 2) && hits.iter().fold(0, |a, &b| gcd(a, b)) <= 2,
    }
}

/// The harmonics that fit, with the sound beside them, into audio of `rate` samples a second.
fn usable_harmonics(rate: f64, s: &Settings) -> Vec<usize> {
    let usable = |k: &usize| {
        let kf = *k as f64;
        kf * (60.0 + s.supply_hz) + 3.0 * kf.sqrt() < 0.38 * rate
    };
    (1..=s.harmonics.max(1)).take_while(usable).collect()
}

/// Spectra of windows of a signal, decimated to the band the harmonics need.
struct Spectra {
    x: Vec<f64>,
    rate: f64,
    hann: Vec<f64>,
    twiddle: Vec<(f64, f64)>,
    bin_hz: f64,
    /// Harmonics that fit below the band limit.
    ks: Vec<usize>,
}

impl Spectra {
    fn new(x: &[f32], rate: u32, s: &Settings) -> Result<Self, String> {
        let (x, r) = decimate(x, rate, target_rate(s.harmonics));
        let w = (s.window_s * r).round() as usize;
        if w < 16 || x.len() < w {
            return Err(format!("shorter than one {} s window", s.window_s));
        }
        let ks = usable_harmonics(r, s);
        if ks.is_empty() {
            return Err(format!("a {rate} Hz sample rate is too low"));
        }
        let n = (2 * w).next_power_of_two();
        Ok(Spectra {
            x,
            rate: r,
            hann: (0..w)
                .map(|i| 0.5 - 0.5 * (2.0 * PI * i as f64 / (w - 1) as f64).cos())
                .collect(),
            twiddle: twiddles(n),
            bin_hz: r / n as f64,
            ks,
        })
    }

    /// One complex spectrum per window, a window every `hop_s` seconds.
    fn transforms(&self, hop_s: f64) -> impl Iterator<Item = Vec<(f64, f64)>> + '_ {
        let hop = ((hop_s * self.rate).round() as usize).max(1);
        let half = self.twiddle.len();
        (0..=self.x.len() - self.hann.len())
            .step_by(hop)
            .map(move |start| {
                let (mut re, mut im) = (vec![0.0; 2 * half], vec![0.0; 2 * half]);
                for (i, h) in self.hann.iter().enumerate() {
                    re[i] = self.x[start + i] * h;
                }
                fft(&mut re, &mut im, &self.twiddle);
                re.into_iter().zip(im).take(half).collect()
            })
    }
}

/// Inner and outer distance from harmonic `k` of the sound it is compared with, in Hz.
fn neighbourhood(k: usize, s: &Settings) -> (f64, f64) {
    let kf = k as f64;
    (kf.sqrt().max(kf * s.wander_hz * 1.05), 3.0 * kf.sqrt())
}

/// The verdict on one signal, from its peak in every window: a row for each supply tried and each of
/// the harmonics `ks`. `mix_at` gives the signal's mix of the channels in the stretch that starts at
/// a window of a row.
fn judge(
    peaks: &[Vec<(f64, f64)>],
    tried: &[(Grid, f64)],
    ks: &[usize],
    mix_at: impl Fn(usize, usize) -> Vec<f64>,
    s: &Settings,
) -> Report {
    let peaks: Vec<_> = peaks.chunks(ks.len()).collect();
    let mut best: Option<(usize, f64, usize)> = None;
    let mut lone = None;
    let mut scores = Vec::new();
    for (c, rows) in peaks.iter().enumerate() {
        let row: Vec<(f64, usize)> = rows.iter().map(|v| strongest_stretch(v)).collect();
        let above: Vec<(usize, f64)> = (0..ks.len())
            .filter(|&i| row[i].0 > s.detect_db)
            .map(|i| (i, stretch_centre(&rows[i], row[i].1)))
            .collect();
        let loudest = above
            .iter()
            .max_by(|a, b| row[a.0].0.total_cmp(&row[b.0].0));
        let hits: Vec<usize> = above
            .iter()
            .filter(|v| loudest.is_some_and(|l| (v.1 - l.1).abs() < AGREE_HZ))
            .map(|v| ks[v.0])
            .collect();
        let hum = is_hum(&hits, tried[c].1, tried[c].0.nominal());
        if !hum && !hits.is_empty() {
            lone = Some(hits[0] as f64 * tried[c].1);
        }
        let weight = if hum {
            hits.iter().map(|&k| row[k - 1].0).sum()
        } else {
            row.iter().map(|v| v.0).fold(f64::NEG_INFINITY, f64::max)
        };
        let rank = if hum { hits.len() } else { 0 };
        if best.is_none_or(|b| (rank, weight) > (b.0, b.1)) {
            best = Some((rank, weight, c));
        }
        scores.push(row);
    }
    let (rank, _, c) = best.unwrap_or((0, 0.0, 0));
    let i = (0..ks.len())
        .max_by(|&a, &b| scores[c][a].0.total_cmp(&scores[c][b].0))
        .unwrap_or(0);
    let track: Vec<f64> = peaks[c][i].iter().map(|v| v.0).collect();
    let centre_hz = stretch_centre(&peaks[c][i], scores[c][i].1);
    let verdict = match lone {
        _ if rank > 0 => Verdict::Found,
        Some(f) => Verdict::CouldNotCheck(format!(
            "a steady tone near {f:.0} Hz, which could be hum or a musical note"
        )),
        None => Verdict::NotFound,
    };
    Report {
        evidence: (verdict == Verdict::Found).then_some(Evidence::Harmonics),
        verdict,
        grid: tried[c].0,
        centre_hz,
        harmonics: ks
            .iter()
            .zip(&scores[c])
            .map(|(&k, v)| Harmonic { k, snr_db: v.0 })
            .collect(),
        best: ks[i],
        track,
        hop_s: s.hop_s,
        mix: mix_at(c * ks.len() + i, scores[c][i].1),
    }
}

/// Look for a mains-hum trace in all channels of a recording, on both grids.
///
/// Reports the strongest trace in any channel, or in the fixed mix of the channels where it stands
/// out most. When no harmonic stands out, it follows one drifting supply through all harmonics
/// together and through the sidebands beside them ([`Evidence`]). If one of those could be hum and
/// none is clearly a trace, or if nothing could be measured, the answer is
/// [`Verdict::CouldNotCheck`].
pub fn analyse(channels: &[Vec<f32>], rate: u32, s: &Settings) -> Report {
    let report = each_harmonic(channels, rate, s);
    if report.verdict == Verdict::Found || report.mix.is_empty() {
        return report;
    }
    search_blind(channels, rate, report, s)
}

/// The score from which a blind search counts as [`Verdict::Found`]. In the prototype the lowest hit
/// was 13.6 and the highest score without hum 4.2 (ADR-0013).
const BLIND_SCORE: f64 = 6.0;

/// `report`, or what a search without a grid log finds in a channel or in the report's mix.
fn search_blind(channels: &[Vec<f32>], rate: u32, report: Report, s: &Settings) -> Report {
    let n = channels.len();
    let mut mixes: Vec<Vec<f64>> = (0..n)
        .map(|c| (0..n).map(|i| f64::from(i == c)).collect())
        .collect();
    if !mixes.contains(&report.mix) {
        mixes.push(report.mix.clone());
    }
    let mut lines: [Option<(blind::Line, Vec<f64>)>; 2] = [None, None];
    for mix in mixes {
        let Some(found) = blind::search(&mixed(channels, &mix), rate, s.harmonics) else {
            continue;
        };
        for (best, line) in lines.iter_mut().zip([found.harmonics, found.sidebands]) {
            let enough = line.score >= BLIND_SCORE;
            if enough && best.as_ref().is_none_or(|b| line.score > b.0.score) {
                *best = Some((line, mix.clone()));
            }
        }
    }
    let [drift, sidebands] = lines;
    let found = drift
        .map(|line| (Evidence::Drift, line))
        .or(sidebands.map(|line| (Evidence::Sidebands, line)));
    let Some((evidence, (line, mix))) = found else {
        return report;
    };
    Report {
        verdict: Verdict::Found,
        evidence: Some(evidence),
        grid: line.grid,
        centre_hz: median(line.track.clone()),
        harmonics: Vec::new(),
        best: 1,
        track: line.track,
        hop_s: blind::HOP_S,
        mix,
    }
}

/// The channels added up, each by its weight in `mix`.
fn mixed(channels: &[Vec<f32>], mix: &[f64]) -> Vec<f32> {
    (0..channels[0].len())
        .map(|i| {
            let parts = channels.iter().zip(mix).map(|(c, w)| w * c[i] as f64);
            parts.sum::<f64>() as f32
        })
        .collect()
}

/// The part of [`analyse`] that looks for harmonics standing out by themselves.
fn each_harmonic(channels: &[Vec<f32>], rate: u32, s: &Settings) -> Report {
    if channels.iter().any(|c| c.len() != channels[0].len()) {
        return could_not_check("channels of unequal length".into(), s);
    }
    if channels.iter().flatten().any(|v| !v.is_finite()) {
        return could_not_check("samples that are not finite numbers".into(), s);
    }
    let spectra = match channels
        .iter()
        .map(|c| Spectra::new(c, rate, s))
        .collect::<Result<Vec<_>, _>>()
    {
        Ok(v) => v,
        Err(why) => return could_not_check(why, s),
    };
    let Some(first) = spectra.first() else {
        return could_not_check("no audio".into(), s);
    };
    let (ks, bin_hz, n) = (&first.ks, first.bin_hz, channels.len());
    let tried = supplies(s);
    let rows: Vec<(f64, usize)> = tried
        .iter()
        .flat_map(|t| ks.iter().map(|&k| (t.1, k)))
        .collect();
    let bands: Vec<Band> = rows
        .iter()
        .map(|&(f0, k)| band(bin_hz, first.twiddle.len(), f0, k, s))
        .collect();
    let peak_at = |row: usize, power: &[f64]| {
        let (f0, k) = rows[row];
        peak(power, &bands[row], bin_hz, f0, k)
    };

    let mut alone = vec![vec![Vec::new(); rows.len()]; n];
    let mut weighed = vec![Vec::new(); rows.len()];
    let mut mixes = vec![Vec::new(); rows.len()];
    let mut keep = |window: Vec<weigh::Weighed>| {
        for (row, w) in window.into_iter().enumerate() {
            weighed[row].push(peak_at(row, &w.power));
            mixes[row].extend(w.mix);
        }
    };
    let mut weigher = Weigher::new(&bands);
    let mut windows: Vec<_> = spectra.iter().map(|v| v.transforms(s.hop_s)).collect();
    while let Some(window) = windows
        .iter_mut()
        .map(Iterator::next)
        .collect::<Option<Vec<_>>>()
    {
        for (peaks, spectrum) in alone.iter_mut().zip(&window) {
            for (row, band) in bands.iter().enumerate() {
                let power: Vec<f64> = spectrum[band.all()]
                    .iter()
                    .map(|(re, im)| re * re + im * im)
                    .collect();
                peaks[row].push(peak_at(row, &power));
            }
        }
        if n > 1 {
            weigher.push(window).into_iter().for_each(&mut keep);
        }
    }
    std::iter::from_fn(|| weigher.next_waiting()).for_each(&mut keep);

    let mut reports: Vec<Report> = alone
        .iter()
        .enumerate()
        .map(|(c, peaks)| {
            let only = |_, _| (0..n).map(|i| f64::from(i == c)).collect();
            judge(peaks, &tried, ks, only, s)
        })
        .collect();
    if n > 1 {
        let mix_at = |row: usize, start: usize| {
            let end = (start + STRETCH) * n;
            weigh::mean_mix(&mixes[row][start * n..end.min(mixes[row].len())], n)
        };
        reports.push(judge(&weighed, &tried, ks, mix_at, s));
    }
    let strength = |r: &Report| {
        let class = match r.verdict {
            Verdict::Found => 2,
            Verdict::CouldNotCheck(_) => 1,
            Verdict::NotFound => 0,
        };
        let top = r
            .harmonics
            .iter()
            .map(|h| h.snr_db)
            .fold(f64::NEG_INFINITY, f64::max);
        (class, top)
    };
    reports
        .into_iter()
        .reduce(|a, b| if strength(&b) > strength(&a) { b } else { a })
        .unwrap_or_else(|| could_not_check("no audio".into(), s))
}

/// One biquad notch (RBJ cookbook), run forward then backward so it adds no phase shift.
fn notch_zero_phase(x: &mut [f64], freq: f64, width: f64, rate: f64) {
    let w0 = 2.0 * PI * freq / rate;
    let q = freq / width;
    let alpha = w0.sin() / (2.0 * q);
    let a0 = 1.0 + alpha;
    let (b0, b1, b2) = (1.0 / a0, -2.0 * w0.cos() / a0, 1.0 / a0);
    let (a1, a2) = (-2.0 * w0.cos() / a0, (1.0 - alpha) / a0);
    let pass = |x: &mut dyn Iterator<Item = &mut f64>| {
        let (mut x1, mut x2, mut y1, mut y2) = (0.0, 0.0, 0.0, 0.0);
        for v in x {
            let y = b0 * *v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2;
            x2 = x1;
            x1 = *v;
            y2 = y1;
            y1 = y;
            *v = y;
        }
    };
    pass(&mut x.iter_mut());
    pass(&mut x.iter_mut().rev());
}

/// Hum removed by [`scrub`]: the supply frequency and the harmonics notched.
#[derive(Debug, Clone, PartialEq)]
pub struct Notched {
    /// The supply frequency, in Hz.
    pub centre_hz: f64,
    /// The range it moved in, without the outermost twentieths, in Hz.
    pub span_hz: [f64; 2],
    /// Harmonics found carrying hum and notched.
    pub harmonics: Vec<usize>,
    /// The trace as it was before; `None` when the audio was too short to read one.
    pub trace: Option<own_trace::Trace>,
    /// The mix of the channels the trace was read from.
    pub mix: Vec<f64>,
}

/// The operating system gave no random numbers, so nothing could be filled in safely.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct RngUnavailable;

impl std::fmt::Display for RngUnavailable {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("the operating system's random number generator is unavailable")
    }
}

impl std::error::Error for RngUnavailable {}

/// Passes before giving up: one per supply or stretch that needs its own notches.
const PASSES: usize = 6;

/// Remove the mains hum, in place, from every channel.
///
/// Finds the strongest trace, notches the harmonics that carry it in all channels alike (so no mix
/// of them brings it back), and repeats until [`analyse`] finds nothing more. Harmonics without hum
/// are left alone, because notching them would only damage the content. Sidebands of hum whose level
/// was changed ([`Evidence::Sidebands`]) are not removed either.
///
/// A notch lowers the hum and the noise around it alike, which leaves the hum readable inside the
/// notch. So each notch is filled with noise like the sound beside it, as loud in every channel,
/// sum and difference (separate noise per channel would stand out in their difference). It comes
/// from the operating system's secure generator: predictable noise could be subtracted again.
///
/// Audio too short to measure gets the first three harmonics of both grids notched, unfilled. Call
/// [`analyse`] on the result, and [`still_readable`] for each [`Notched`]: only [`Verdict::NotFound`]
/// from all of them means no trace stands out.
pub fn scrub(
    channels: &mut [Vec<f32>],
    rate: u32,
    s: &Settings,
) -> Result<Vec<Notched>, RngUnavailable> {
    let mut done = Vec::new();
    if channels.iter().flatten().any(|v| !v.is_finite()) {
        return Ok(done);
    }
    for _ in 0..PASSES {
        let r = analyse(channels, rate, s);
        match r.verdict {
            Verdict::Found => {
                let harmonics = match r.evidence {
                    Some(Evidence::Drift) => {
                        let x = mixed(channels, &r.mix);
                        blind::carriers(&x, rate, r.grid, &r.track, s.harmonics)
                    }
                    _ => r
                        .harmonics
                        .iter()
                        .filter(|h| h.snr_db > s.presence_db)
                        .map(|h| h.k)
                        .collect(),
                };
                if harmonics.is_empty() {
                    break;
                }
                let trace = read_trace(channels, rate, &r);
                let mut track = r.track;
                track.sort_by(f64::total_cmp);
                let at = |part: f64| track[((track.len() - 1) as f64 * part) as usize];
                let line = Notched {
                    centre_hz: r.centre_hz,
                    span_hz: [at(0.05), at(0.95)],
                    harmonics,
                    trace,
                    mix: r.mix,
                };
                replace_with_noise(channels, rate, &line, s)?;
                done.push(line);
            }
            Verdict::CouldNotCheck(_) if r.harmonics.is_empty() => {
                for centre_hz in [50.0, 60.0] {
                    let line = Notched {
                        centre_hz,
                        span_hz: [centre_hz; 2],
                        harmonics: vec![1, 2, 3],
                        trace: None,
                        mix: Vec::new(),
                    };
                    for c in channels.iter_mut() {
                        let mut x: Vec<f64> = c.iter().map(|&v| v as f64).collect();
                        for &k in &line.harmonics {
                            notch(&mut x, k, &line, rate, s);
                        }
                        c.iter_mut().zip(x).for_each(|(o, v)| *o = v as f32);
                    }
                    done.push(line);
                }
                break;
            }
            _ => break,
        }
    }
    Ok(done)
}

/// The trace `r` found, to try on the scrubbed audio later. No single harmonic carries a
/// [`Evidence::Drift`] trace clearly, so that one is taken from the search itself.
fn read_trace(channels: &[Vec<f32>], rate: u32, r: &Report) -> Option<own_trace::Trace> {
    match r.evidence {
        Some(Evidence::Harmonics) => {
            own_trace::Trace::from_harmonic(&mixed(channels, &r.mix), rate, r.centre_hz, r.best)
        }
        _ => Some(own_trace::Trace::from_track(
            &r.track,
            r.hop_s,
            blind::WINDOW_S,
            r.centre_hz,
        )),
    }
}

/// Whether the trace a scrub `removed` can still be read in its result, `channels`.
///
/// Matches it as someone holding the grid's log would, on the harmonics and in the sidebands that
/// [`scrub`] leaves beside them, and compares it with copies of itself that are shifted, reversed or
/// inverted. [`Verdict::Found`] means the real one fits best. Now and then that happens by chance.
/// Audio under 30 s leaves too few copies and is [`Verdict::CouldNotCheck`].
///
/// Call it once for each [`Notched`], on the audio as it will be published.
pub fn still_readable(
    channels: &[Vec<f32>],
    rate: u32,
    removed: &Notched,
    s: &Settings,
) -> Verdict {
    let Some(trace) = &removed.trace else {
        return Verdict::CouldNotCheck("too short to test the result".into());
    };
    let mut signals = vec![mixed(channels, &removed.mix)];
    if channels.len() > 1 {
        signals.extend_from_slice(channels);
    }
    own_trace::judge(
        &signals,
        rate,
        trace,
        removed.centre_hz,
        &removed.harmonics,
        &usable_harmonics(rate as f64, s),
    )
}

/// Highest harmonic [`replace_always`] replaces whether or not there is hum.
pub const ALWAYS_HARMONICS: usize = 20;

/// Width of the bands [`replace_always`] replaces above that, as a part of the usual width. At half
/// the usual width they changed speech and music by up to 11 dB in a third of an octave (ADR-0013, Y5).
const NARROW: f64 = 0.05;

/// Replace the first [`ALWAYS_HARMONICS`] harmonics of both grids with noise in every channel,
/// whether or not any hum was found.
///
/// Hum too quiet for [`analyse`] to notice can still be matched against a grid's log. This removes
/// it unseen, at the cost of narrow bands of the recording. It covers supplies within about 0.2 Hz
/// of 50 or 60 Hz, which is where logged grids stay.
///
/// Run [`scrub`] first, for hum that stands out, and pass what it `removed`. The other examined
/// harmonics of those supplies are replaced too, because clipping spreads loud hum onto more of them,
/// some too quiet to notice. Those bands are much narrower, as the hum's wander is known. Quiet hum
/// above the first [`ALWAYS_HARMONICS`] stays if its own supply was not found, even beside a louder one.
pub fn replace_always(
    channels: &mut [Vec<f32>],
    rate: u32,
    removed: &[Notched],
    s: &Settings,
) -> Result<(), RngUnavailable> {
    // Quiet hum needs less depth than loud hum, so half the width spares more of the recording.
    let narrow = Settings {
        notch_width_hz: 0.5 * s.notch_width_hz,
        window_s: s.window_s / 4.0,
        harmonics: s.harmonics.max(ALWAYS_HARMONICS),
        ..s.clone()
    };
    let mut unseen = Vec::new();
    for centre_hz in [50.0, 60.0] {
        let line = Notched {
            centre_hz,
            span_hz: [centre_hz - 0.1, centre_hz + 0.1],
            harmonics: (1..=ALWAYS_HARMONICS)
                .take_while(|&k| k as f64 * (centre_hz + 1.0) + 10.0 < 0.38 * rate as f64)
                .collect(),
            trace: None,
            mix: Vec::new(),
        };
        replace_with_noise(channels, rate, &line, &narrow)?;
        unseen.push(line);
    }
    let narrower = Settings {
        notch_width_hz: NARROW * s.notch_width_hz,
        window_s: narrow.window_s,
        ..s.clone()
    };
    for (i, line) in removed.iter().enumerate() {
        let has_narrow_bands = |other: &Notched| other.covers(line, narrower.notch_width_hz);
        if removed[..i].iter().any(has_narrow_bands) {
            continue;
        }
        let found = removed.iter().map(|other| (other, s.notch_width_hz));
        let unseen = unseen.iter().map(|other| (other, narrow.notch_width_hz));
        let replaced: Vec<usize> = found
            .chain(unseen)
            .filter(|(other, width_hz)| other.covers(line, *width_hz))
            .flat_map(|(other, _)| &other.harmonics)
            .copied()
            .collect();
        let rest = Notched {
            harmonics: usable_harmonics(rate as f64, s)
                .into_iter()
                .filter(|k| !replaced.contains(k))
                .collect(),
            ..line.clone()
        };
        replace_with_noise(channels, rate, &rest, &narrower)?;
    }
    Ok(())
}

impl Notched {
    /// Whether bands of this width, made for `self`, also take the hum of `other` out: they take
    /// 30 dB off a tone a fifth of their width past the outer notch.
    fn covers(&self, other: &Notched, width_hz: f64) -> bool {
        let [low, high] = self.span_hz;
        other.span_hz[0] >= low - 0.2 * width_hz && other.span_hz[1] <= high + 0.2 * width_hz
    }
}

/// Notch harmonic `k` of `line` at both ends of the range the supply moved in and between them, no
/// further apart than half a notch's width, so its whole wander falls inside the deep part.
fn notch(x: &mut [f64], k: usize, line: &Notched, rate: u32, s: &Settings) {
    let kf = k as f64;
    let [low, high] = line.span_hz;
    let steps = ((high - low) / (0.5 * s.notch_width_hz)).ceil().max(2.0);
    for f in (0..=steps as usize).map(|i| kf * (low + (high - low) * i as f64 / steps)) {
        if f + kf * s.notch_width_hz < 0.5 * rate as f64 {
            notch_zero_phase(x, f, kf * s.notch_width_hz, rate as f64);
        }
    }
}

/// Row by row, how much of each independent noise signal goes into each channel.
type Mix = Vec<Vec<f64>>;

/// Notch the harmonics in `line`, then fill each notch with noise like the sound beside it: as loud
/// in every channel, sum and difference, and following that sound as it gets louder and quieter.
fn replace_with_noise(
    channels: &mut [Vec<f32>],
    rate: u32,
    line: &Notched,
    s: &Settings,
) -> Result<(), RngUnavailable> {
    let mixes = noise_mixes(channels, rate, line, s);
    let wide = |c: &Vec<f32>| c.iter().map(|&v| v as f64).collect::<Vec<f64>>();
    let mut out: Vec<Vec<f64>> = channels.iter().map(wide).collect();
    for x in &mut out {
        for &k in &line.harmonics {
            notch(x, k, line, rate, s);
        }
    }
    // Clips too short to measure stay unfilled.
    let sources = if mixes.is_ok() { channels.len() } else { 0 };
    for source in 0..sources {
        let white = white_noise(channels[0].len())?;
        for (&k, mixes) in line.harmonics.iter().zip(mixes.iter().flatten()) {
            let mut rest = white.clone();
            notch(&mut rest, k, line, rate, s);
            for (channel, x) in out.iter_mut().enumerate() {
                for (n, ((v, w), r)) in x.iter_mut().zip(&white).zip(&rest).enumerate() {
                    let (i, part) = window_at(n as f64 / rate as f64, mixes.len(), s);
                    let gain = |i: usize| mixes[i][channel][source];
                    let next = gain((i + 1).min(mixes.len() - 1));
                    *v += (gain(i) + part * (next - gain(i))) * (w - r);
                }
            }
        }
    }
    for (c, x) in channels.iter_mut().zip(out) {
        c.iter_mut().zip(x).for_each(|(o, v)| *o = v as f32);
    }
    Ok(())
}

/// Seconds between the windows that measure the sound beside the hum.
fn level_hop(s: &Settings) -> f64 {
    s.window_s / 4.0
}

/// The window centred at or before `t` seconds, and how far `t` is towards the next one.
fn window_at(t: f64, windows: usize, s: &Settings) -> (usize, f64) {
    let at = ((t - s.window_s / 2.0) / level_hop(s)).clamp(0.0, (windows - 1) as f64);
    (at as usize, at.fract())
}

/// For each harmonic in `line` and each window, the mix that turns white noise into noise like the
/// sound beside that harmonic.
fn noise_mixes(
    channels: &[Vec<f32>],
    rate: u32,
    line: &Notched,
    s: &Settings,
) -> Result<Vec<Vec<Mix>>, String> {
    let spectra: Vec<Spectra> = channels
        .iter()
        .map(|c| Spectra::new(c, rate, s))
        .collect::<Result<_, _>>()?;
    let mut mixes = vec![Vec::new(); line.harmonics.len()];
    let Some(first) = spectra.first() else {
        return Ok(mixes);
    };
    // White noise of rms 1 at the full rate gives this mean power per bin; the median of noise
    // power is ln 2 of its mean.
    let energy: f64 = first.hann.iter().map(|h| h * h).sum();
    let unit = energy * first.rate / rate as f64 * std::f64::consts::LN_2;
    let mut windows: Vec<_> = spectra.iter().map(|v| v.transforms(level_hop(s))).collect();
    while let Some(window) = windows
        .iter_mut()
        .map(Iterator::next)
        .collect::<Option<Vec<_>>>()
    {
        for (mixes, &k) in mixes.iter_mut().zip(&line.harmonics) {
            let (near, far) = neighbourhood(k, s);
            let bin = |d: f64| ((k as f64 * line.centre_hz + d) / first.bin_hz) as usize;
            let beside: Vec<_> = window
                .iter()
                .map(|c| [&c[bin(-far)..bin(-near)], &c[bin(near)..bin(far)]].concat())
                .collect();
            mixes.push(noise_mix(&beside, unit));
        }
    }
    Ok(mixes)
}

/// The mix for one window, from each channel's bins beside the hum. The level is measured along
/// the principal axes of the channels (for near-mono sound: the sum and the difference), so what
/// the channels share stays shared. Medians over frequency, so a tone does not set the level.
fn noise_mix(beside: &[Vec<(f64, f64)>], unit: f64) -> Mix {
    let n = beside.len();
    let mut shape = vec![vec![0.0; n]; n];
    for b in 0..beside[0].len() {
        let total: f64 = beside.iter().map(|c| c[b].0.powi(2) + c[b].1.powi(2)).sum();
        if total > 0.0 {
            for (i, row) in shape.iter_mut().enumerate() {
                for (j, v) in row.iter_mut().enumerate() {
                    let (p, q) = (beside[i][b], beside[j][b]);
                    *v += (p.0 * q.0 + p.1 * q.1) / total;
                }
            }
        }
    }
    let mut mix = vec![vec![0.0; n]; n];
    for axis in principal_axes(shape) {
        let along = |b: usize| {
            let (re, im) = axis
                .iter()
                .zip(beside)
                .fold((0.0, 0.0), |(re, im), (a, c)| {
                    (re + a * c[b].0, im + a * c[b].1)
                });
            re * re + im * im
        };
        let level = (median((0..beside[0].len()).map(along).collect()) / unit).sqrt();
        for (row, a) in mix.iter_mut().zip(&axis) {
            for (v, b) in row.iter_mut().zip(&axis) {
                *v += level * a * b;
            }
        }
    }
    mix
}

/// Eigenvectors of a symmetric matrix, by Jacobi rotations.
fn principal_axes(mut m: Vec<Vec<f64>>) -> Vec<Vec<f64>> {
    let n = m.len();
    let mut axes: Vec<Vec<f64>> = (0..n)
        .map(|i| (0..n).map(|j| f64::from(i == j)).collect())
        .collect();
    for _ in 0..30 {
        for p in 0..n {
            for q in p + 1..n {
                let angle = 0.5 * (2.0 * m[p][q]).atan2(m[q][q] - m[p][p]);
                let (sin, cos) = angle.sin_cos();
                let turn = |a: f64, b: f64| (cos * a - sin * b, sin * a + cos * b);
                for row in &mut m {
                    (row[p], row[q]) = turn(row[p], row[q]);
                }
                for matrix in [&mut m, &mut axes] {
                    for i in 0..n {
                        (matrix[p][i], matrix[q][i]) = turn(matrix[p][i], matrix[q][i]);
                    }
                }
            }
        }
    }
    axes
}

/// Uniform noise of rms 1 from the operating system's secure generator.
fn white_noise(n: usize) -> Result<Vec<f64>, RngUnavailable> {
    let mut bytes = vec![0u8; 2 * n];
    getrandom::getrandom(&mut bytes).map_err(|_| RngUnavailable)?;
    Ok((0..n)
        .map(|i| i16::from_le_bytes([bytes[2 * i], bytes[2 * i + 1]]))
        .map(|v| (v as f64 + 0.5) / 32768.0 * 3f64.sqrt())
        .collect())
}

/// Pearson correlation of two equal-length series (used to check whether a trace survived).
pub fn correlation(a: &[f64], b: &[f64]) -> f64 {
    let n = a.len().min(b.len());
    if n < 3 {
        return 0.0;
    }
    let (ma, mb) = (
        a[..n].iter().sum::<f64>() / n as f64,
        b[..n].iter().sum::<f64>() / n as f64,
    );
    let (mut sab, mut saa, mut sbb) = (0.0, 0.0, 0.0);
    for i in 0..n {
        let (da, db) = (a[i] - ma, b[i] - mb);
        sab += da * db;
        saa += da * da;
        sbb += db * db;
    }
    if saa == 0.0 || sbb == 0.0 {
        0.0
    } else {
        sab / (saa * sbb).sqrt()
    }
}

/// Negative tests (ADR-0002 rule 3): each `deny_*` asserts a property the crate must reject.
#[cfg(test)]
mod tests {
    use super::*;

    const RATE: u32 = 8000;
    const SECS: usize = 60;

    /// Deterministic pseudo-noise, roughly Gaussian (sum of uniforms).
    struct Lcg(u64);
    impl Lcg {
        fn uniform(&mut self) -> f64 {
            self.0 = self
                .0
                .wrapping_mul(6364136223846793005)
                .wrapping_add(1442695040888963407);
            (self.0 >> 11) as f64 / (1u64 << 53) as f64
        }
        fn gauss(&mut self) -> f64 {
            (0..6).map(|_| self.uniform()).sum::<f64>() - 3.0
        }
    }

    /// The grid's wander: what a forensic match would look for.
    fn wander(t: f64, f0: f64) -> f64 {
        f0 + 0.04 * (2.0 * PI * t / 17.0).sin() + 0.015 * (2.0 * PI * t / 5.3).sin()
    }

    /// Program material (noise and two tones), optionally with mains hum at `f0` and two harmonics.
    fn recording(hum: Option<f64>) -> Vec<Vec<f32>> {
        let mut rng = Lcg(7);
        let n = RATE as usize * SECS;
        let mut phase = 0.0;
        vec![(0..n)
            .map(|i| {
                let t = i as f64 / RATE as f64;
                let mut v = 0.05 * rng.gauss()
                    + 0.2 * (2.0 * PI * 440.0 * t).sin()
                    + 0.1 * (2.0 * PI * 1000.0 * t).sin();
                if let Some(f0) = hum {
                    phase += 2.0 * PI * wander(t, f0) / RATE as f64;
                    v += 0.01 * phase.sin()
                        + 0.006 * (2.0 * phase).sin()
                        + 0.004 * (3.0 * phase).sin();
                }
                v as f32
            })
            .collect()]
    }

    /// How many dB [`replace_always`] takes off a steady tone, seconds 10 to 50.
    fn taken_off_by_always(hz: f64, removed: &[Notched]) -> f64 {
        let turn = |i: usize| (2.0 * PI * hz * i as f64 / RATE as f64).sin_cos();
        let tone: Vec<f32> = (0..RATE as usize * SECS)
            .map(|i| 0.1 * turn(i).0 as f32)
            .collect();
        let level = |x: &[f32]| {
            let (re, im) = (10 * RATE as usize..50 * RATE as usize)
                .map(|i| (turn(i), x[i] as f64))
                .fold((0.0, 0.0), |(re, im), ((s, c), v)| (re + s * v, im + c * v));
            10.0 * (re * re + im * im).log10()
        };
        let mut x = vec![tone.clone()];
        let s = Settings {
            harmonics: 40,
            ..Settings::default()
        };
        replace_always(&mut x, RATE, removed, &s).unwrap();
        level(&tone) - level(&x[0])
    }

    #[test]
    fn deny_always_missing_a_supply_or_taking_too_much() {
        for grid in [50.0, 60.0] {
            for hz in [grid - 0.2, 11.0 * grid, 20.0 * (grid + 0.2)] {
                let taken = taken_off_by_always(hz, &[]);
                assert!(taken > 25.0, "{taken:.1} dB off {hz} Hz");
            }
        }
        for beside in [75.0, 20.0 * 60.7, 21.0 * 60.0] {
            let taken = taken_off_by_always(beside, &[]);
            assert!(taken < 5.0, "{taken:.1} dB off {beside} Hz");
        }
    }

    /// A supply that moved `wander_hz` either side of `centre_hz`, removed from `harmonics`.
    fn found(centre_hz: f64, wander_hz: f64, harmonics: &[usize]) -> Notched {
        Notched {
            centre_hz,
            span_hz: [centre_hz - wander_hz, centre_hz + wander_hz],
            harmonics: harmonics.to_vec(),
            trace: None,
            mix: Vec::new(),
        }
    }

    #[test]
    fn deny_always_leaving_low_harmonics_of_a_supply_far_from_nominal() {
        for k in [4.0, 10.0] {
            let taken = taken_off_by_always(k * 50.6, &[found(50.6, 0.02, &[1, 2, 3])]);
            assert!(taken > 25.0, "{taken:.1} dB off harmonic {k}");
        }
    }

    #[test]
    fn deny_always_leaving_gaps_in_the_range_a_supply_moved_in() {
        for wander_hz in [0.05, 0.18] {
            for part in [-1.0, -0.5, 0.25] {
                let hz = 26.0 * (50.0 + part * wander_hz);
                let taken = taken_off_by_always(hz, &[found(50.0, wander_hz, &[1, 2, 3])]);
                assert!(taken > 25.0, "{taken:.1} dB off {hz} Hz, {wander_hz}");
            }
        }
    }

    /// Noise with hum on `harmonics` of 50 Hz, too quiet to stand out on any one of them.
    fn quiet_hum(harmonics: std::ops::RangeInclusive<usize>) -> Vec<Vec<f32>> {
        let (mut rng, mut phase) = (Lcg(17), 0.0);
        let hum = (0..RATE as usize * 2 * SECS).map(|i| {
            phase += 2.0 * PI * wander(i as f64 / RATE as f64, 50.0) / RATE as f64;
            let h: f64 = harmonics.clone().map(|k| (k as f64 * phase).sin()).sum();
            (0.05 * rng.gauss() + 0.0008 * h) as f32
        });
        vec![hum.collect()]
    }

    #[test]
    fn deny_missing_quiet_hum_on_the_higher_harmonics_asked_for() {
        let s = Settings {
            harmonics: 40,
            ..Settings::default()
        };
        for harmonics in [1..=20, 21..=40] {
            let r = analyse(&quiet_hum(harmonics.clone()), RATE, &s);
            assert_eq!(r.evidence, Some(Evidence::Drift), "{harmonics:?}");
        }
        let removed = scrub(&mut quiet_hum(21..=40), RATE, &s).unwrap();
        assert!(removed[0].harmonics.iter().any(|k| *k > 20), "{removed:?}");
    }

    #[test]
    fn deny_replacing_harmonics_above_the_highest_asked_for() {
        let s = Settings {
            harmonics: 4,
            ..Settings::default()
        };
        for removed in scrub(&mut quiet_hum(1..=20), RATE, &s).unwrap() {
            assert!(removed.harmonics.iter().all(|k| *k <= 4), "{removed:?}");
        }
    }

    #[test]
    fn deny_always_taking_two_supplies_for_one() {
        let removed = [
            found(60.0, 0.02, &[1, 2, 3]),
            found(60.15, 0.02, &[1, 2, 3, 21, 22]),
        ];
        for hz in [24.0 * 60.0, 24.0 * 60.15] {
            let taken = taken_off_by_always(hz, &removed);
            assert!(taken > 25.0, "{taken:.1} dB off {hz} Hz");
        }
    }

    /// The true trace, averaged over each analysis window.
    fn truth(s: &Settings, f0: f64, len: usize) -> Vec<f64> {
        (0..len)
            .map(|j| {
                let start = j as f64 * s.hop_s;
                let n = 200;
                (0..n)
                    .map(|i| wander(start + s.window_s * i as f64 / n as f64, f0))
                    .sum::<f64>()
                    / n as f64
            })
            .collect()
    }

    fn band_power(x: &[f32], f: f64) -> f64 {
        let w = 2.0 * PI * f / RATE as f64;
        let c = 2.0 * w.cos();
        let (mut s1, mut s2) = (0.0, 0.0);
        for &v in x {
            let s = v as f64 + c * s1 - s2;
            s2 = s1;
            s1 = s;
        }
        s1 * s1 + s2 * s2 - c * s1 * s2
    }

    #[test]
    fn finds_and_extracts_the_trace() {
        let s = Settings::default();
        let r = analyse(&recording(Some(60.0)), RATE, &s);
        assert_eq!(r.verdict, Verdict::Found, "{:?}", r.harmonics);
        let c = correlation(&r.track, &truth(&s, 60.0, r.track.len()));
        assert!(
            c > 0.9,
            "extracted trace should follow the grid wander, corr {c}"
        );
    }

    #[test]
    fn deny_trace_survives_scrub() {
        let s = Settings::default();
        let mut x = recording(Some(60.0));
        scrub(&mut x, RATE, &s).unwrap();
        let r = analyse(&x, RATE, &s);
        assert!(
            r.verdict != Verdict::Found,
            "trace still detected after scrub: {:?}",
            r.harmonics
        );
        let c = correlation(&r.track, &truth(&s, 60.0, r.track.len()));
        assert!(
            c.abs() < 0.5,
            "a recoverable trace survived the scrub, corr {c}"
        );
    }

    #[test]
    fn deny_detection_without_mains() {
        let r = analyse(&recording(None), RATE, &Settings::default());
        assert!(
            r.verdict != Verdict::Found,
            "false positive on a battery recording: {:?}",
            r.harmonics
        );
    }

    #[test]
    fn deny_scrub_damaging_content_outside_the_notches() {
        let before = recording(Some(60.0));
        let mut after = before.clone();
        scrub(&mut after, RATE, &Settings::default()).unwrap();
        for f in [440.0, 1000.0] {
            let db = 10.0 * (band_power(&after[0], f) / band_power(&before[0], f)).log10();
            assert!(db.abs() < 0.5, "{f} Hz changed by {db:.2} dB");
        }
    }

    #[test]
    fn the_mix_is_the_one_the_hum_stands_out_in() {
        let mut rng = Lcg(41);
        let f0 = 50.0 + 1.0 / STRETCH as f64;
        let (mut left, mut right) = (Vec::new(), Vec::new());
        for i in 0..RATE as usize * SECS {
            let common = 0.05 * rng.gauss();
            let h = 0.0005 * (2.0 * PI * f0 * i as f64 / RATE as f64).sin();
            left.push((common + h + 0.001 * rng.gauss()) as f32);
            right.push((0.5 * common + h + 0.001 * rng.gauss()) as f32);
        }
        let r = analyse(&[left, right], RATE, &Settings::default());
        assert_eq!(r.verdict, Verdict::Found, "{:?}", r.harmonics);
        let along = (r.mix[0] - 2.0 * r.mix[1]) / 5f64.sqrt();
        assert!(along.abs() > 0.999, "{:?}", r.mix);
        assert_eq!(r.track.len(), SECS - 7, "one point for every 8 s window");
    }

    #[test]
    fn deny_the_mix_depending_on_the_phase_of_the_hum() {
        let mut worst: f64 = 1.0;
        for step in 0..12 {
            let (mut rng, mut channels) = (Lcg(41), vec![Vec::new(); 3]);
            for i in 0..RATE as usize * 32 {
                let common = 0.05 * rng.gauss();
                let turn = 50.0 * i as f64 / RATE as f64 + step as f64 / 24.0;
                let h = 0.0001 * (2.0 * PI * turn).sin();
                for (channel, sign) in channels.iter_mut().zip([1.0, -1.0, 0.0]) {
                    channel.push((common + sign * h + 0.001 * rng.gauss()) as f32);
                }
            }
            let r = analyse(&channels, RATE, &Settings::default());
            let along = (r.mix[0] - r.mix[1]) / 2f64.sqrt();
            worst = worst.min(along.abs());
        }
        assert!(worst > 0.95, "{worst:.3}");
    }

    #[test]
    fn picks_the_right_grid() {
        let r = analyse(&recording(Some(50.0)), RATE, &Settings::default());
        assert_eq!(r.grid, Grid::Hz50);
        assert_eq!(r.verdict, Verdict::Found);
    }

    #[test]
    fn deny_metadata_chunks_surviving_a_rewrite() {
        let a = wav::Audio {
            rate: RATE,
            encoding: wav::Encoding::Int(16),
            channels: vec![vec![0.0, 0.25, -0.5, 0.75], vec![0.1, -0.1, 0.2, -0.2]],
            dropped_chunks: vec![],
            missing_bytes: 0,
        };
        let mut bytes = wav::encode(&a).unwrap();
        // Append a LIST/INFO chunk and a bext chunk, as recorders and DAWs do.
        for (id, body) in [
            (b"LIST", &b"INFOIART\x05\x00\x00\x00Name\x00\x00"[..]),
            (b"bext", &[0u8; 8][..]),
        ] {
            bytes.extend_from_slice(id);
            bytes.extend_from_slice(&(body.len() as u32).to_le_bytes());
            bytes.extend_from_slice(body);
        }
        let riff = (bytes.len() - 8) as u32;
        bytes[4..8].copy_from_slice(&riff.to_le_bytes());
        let back = wav::decode(&bytes).unwrap();
        assert_eq!(
            back.dropped_chunks,
            vec!["LIST".to_string(), "bext".to_string()]
        );
        let again = wav::encode(&back).unwrap();
        assert!(!again.windows(4).any(|w| w == b"LIST" || w == b"bext"));
        let re = wav::decode(&again).unwrap();
        for (x, y) in a
            .channels
            .iter()
            .flatten()
            .zip(re.channels.iter().flatten())
        {
            assert!((x - y).abs() < 1e-4);
        }
    }

    #[test]
    fn noise_keeps_how_the_channels_relate() {
        // Channels 1 and 2 are nearly the same, 3 is separate and louder, 4 is silent.
        let mut rng = Lcg(31);
        let mut bins =
            || -> Vec<(f64, f64)> { (0..4000).map(|_| (rng.gauss(), rng.gauss())).collect() };
        let (common, side, other) = (bins(), bins(), bins());
        let add = |a: &[(f64, f64)], b: &[(f64, f64)], g: f64| -> Vec<(f64, f64)> {
            a.iter()
                .zip(b)
                .map(|(p, q)| (p.0 + g * q.0, p.1 + g * q.1))
                .collect()
        };
        let none = vec![(0.0, 0.0); 4000];
        let beside = [
            add(&common, &side, 0.001),
            add(&common, &side, -0.001),
            add(&none, &other, 3.0),
            none.clone(),
        ];
        let mix = noise_mix(&beside, std::f64::consts::LN_2);
        // The rms of a weighted sum of the channels, when each noise source has rms 1.
        let rms = |weights: [f64; 4]| -> f64 {
            (0..4)
                .map(|j| (0..4).map(|i| weights[i] * mix[i][j]).sum::<f64>().powi(2))
                .sum::<f64>()
                .sqrt()
        };
        for (weights, want) in [
            ([1.0, 0.0, 0.0, 0.0], 1.0),
            ([1.0, 1.0, 0.0, 0.0], 2.0),
            ([1.0, -1.0, 0.0, 0.0], 0.002),
            ([0.0, 0.0, 1.0, 0.0], 3.0),
            ([1.0, 0.0, -1.0, 0.0], 10f64.sqrt()),
        ] {
            let got = rms(weights);
            assert!(
                (got / want - 1.0).abs() < 0.1,
                "{weights:?}: {got} for {want}"
            );
        }
        assert!(
            rms([0.0, 0.0, 0.0, 1.0]) < 1e-9,
            "noise in a silent channel"
        );
    }

    #[test]
    fn deny_writing_samples_that_are_not_numbers() {
        let a = wav::Audio {
            rate: RATE,
            encoding: wav::Encoding::Int(16),
            channels: vec![vec![0.5, f32::NAN]],
            dropped_chunks: vec![],
            missing_bytes: 0,
        };
        assert!(wav::encode(&a).is_err(), "NaN would be written as silence");
    }

    #[test]
    fn deny_always_crashing_when_few_harmonics_are_examined() {
        let mut x = recording(None);
        let s = Settings {
            harmonics: 1,
            ..Settings::default()
        };
        replace_always(&mut x, RATE, &[], &s).unwrap();
        assert!(x[0].iter().all(|v| v.is_finite()));
    }

    #[test]
    fn deny_a_rewrite_changing_samples() {
        for (bits, lowest) in [(16, -(1i32 << 15)), (24, -(1 << 23))] {
            let step = if bits == 16 { 1 } else { 4099 };
            let scale = -lowest as f32;
            let x: Vec<f32> = (lowest..-lowest)
                .step_by(step)
                .map(|v| v as f32 / scale)
                .collect();
            let audio = wav::Audio {
                rate: RATE,
                encoding: wav::Encoding::Int(bits),
                channels: vec![x],
                dropped_chunks: vec![],
                missing_bytes: 0,
            };
            let back = wav::decode(&wav::encode(&audio).unwrap()).unwrap();
            assert_eq!(audio.channels, back.channels, "{bits} bits");
        }
    }

    #[test]
    fn float_and_24_bit_round_trip() {
        for enc in [wav::Encoding::Float32, wav::Encoding::Int(24)] {
            let a = wav::Audio {
                rate: 48000,
                encoding: enc,
                channels: vec![vec![0.5, -0.25, 0.125]],
                dropped_chunks: vec![],
                missing_bytes: 0,
            };
            let back = wav::decode(&wav::encode(&a).unwrap()).unwrap();
            assert_eq!(back.encoding, enc);
            for (x, y) in a.channels[0].iter().zip(&back.channels[0]) {
                assert!((x - y).abs() < 1e-6);
            }
        }
    }

    #[test]
    fn deny_notching_harmonics_without_hum() {
        let mut x = recording(Some(60.0));
        let done = scrub(&mut x, RATE, &Settings::default()).unwrap();
        assert_eq!(
            done.iter().map(|n| &n.harmonics[..]).collect::<Vec<_>>(),
            [[1, 2, 3]],
            "only the harmonics that carry hum may be notched"
        );
        let mut quiet = recording(None);
        assert!(scrub(&mut quiet, RATE, &Settings::default())
            .unwrap()
            .is_empty());
    }
}
