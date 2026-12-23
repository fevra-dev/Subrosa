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
//! [`scrub`] removes it with zero-phase notch filters on the fundamental and
//! its harmonics. A scrub is only done when [`analyse`] no longer finds it.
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
//! There is deliberately **no** function to add a hum from another time or
//! place: that would forge evidence (ADR-0013).
//!
//! Over digital silence even a heavily attenuated hum stays trackable, because
//! there is no noise to bury it in: [`analyse`] will then still report it after
//! [`scrub`], and the CLI refuses to call the file clean. That is correct.
//!
//! ```
//! use subrosa_enf::{analyse, scrub, Grid, Settings};
//! let rate = 2000;
//! let mut seed = 1u64;
//! let mut noise = move || {
//!     seed = seed.wrapping_mul(6364136223846793005).wrapping_add(1);
//!     (seed >> 40) as f64 / (1u64 << 24) as f64 - 0.5
//! };
//! let mut x: Vec<f32> = (0..rate as usize * 30)
//!     .map(|n| {
//!         let t = n as f64 / rate as f64;
//!         (0.02 * (2.0 * std::f64::consts::PI * 60.0 * t).sin() + 0.05 * noise()) as f32
//!     })
//!     .collect();
//! let s = Settings::default();
//! assert!(analyse(&x, rate, Some(Grid::Hz60), &s).detected);
//! scrub(&mut x, rate, Grid::Hz60, &s);
//! assert!(!analyse(&x, rate, Some(Grid::Hz60), &s).detected);
//! ```

#![forbid(unsafe_code)]

pub mod wav;

use std::f64::consts::PI;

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
    /// How far either side of each nominal harmonic to search, at the fundamental, in Hz.
    pub search_hz: f64,
    /// Harmonics examined by [`analyse`] (1 = the fundamental only).
    pub analyse_harmonics: usize,
    /// Highest harmonic removed by [`scrub`] (capped below Nyquist).
    pub scrub_harmonics: usize,
    /// Notch width at the fundamental, in Hz; harmonic `k` gets `k` times this.
    pub notch_width_hz: f64,
    /// A harmonic counts as present when its median peak stands this many dB above its neighbourhood.
    pub detect_db: f64,
    /// [`scrub`] notches a harmonic whose median peak stands this many dB above its
    /// neighbourhood. Pure noise scores about -1.5 dB, so 1 dB removes faint harmonics too.
    pub presence_db: f64,
}

impl Default for Settings {
    fn default() -> Self {
        Settings {
            window_s: 8.0,
            hop_s: 1.0,
            search_hz: 0.2,
            analyse_harmonics: 4,
            scrub_harmonics: 20,
            notch_width_hz: 1.0,
            detect_db: 10.0,
            presence_db: 1.0,
        }
    }
}

/// What [`analyse`] found for one harmonic.
#[derive(Debug, Clone, PartialEq)]
pub struct Harmonic {
    /// 1 for the fundamental, 2 for the second harmonic, and so on.
    pub k: usize,
    /// Median, over windows, of the peak's height above the local noise, in dB.
    pub snr_db: f64,
}

/// What [`analyse`] found.
#[derive(Debug, Clone, PartialEq)]
pub struct Report {
    /// The grid examined (given, or the more likely of the two).
    pub grid: Grid,
    /// True when any examined harmonic exceeds [`Settings::detect_db`].
    pub detected: bool,
    /// Per-harmonic strength.
    pub harmonics: Vec<Harmonic>,
    /// The harmonic the trace was read from.
    pub best: usize,
    /// The extracted trace: one frequency per window, scaled to the fundamental, in Hz.
    /// This series is what would be matched against grid logs.
    pub track: Vec<f64>,
    /// Seconds between consecutive points of `track`.
    pub hop_s: f64,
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

/// Power of one frequency in a windowed segment (Goertzel).
fn power(seg: &[f64], freq: f64, rate: f64) -> f64 {
    let w = 2.0 * PI * freq / rate;
    let c = 2.0 * w.cos();
    let (mut s1, mut s2) = (0.0, 0.0);
    for &v in seg {
        let s = v + c * s1 - s2;
        s2 = s1;
        s1 = s;
    }
    s1 * s1 + s2 * s2 - c * s1 * s2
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

/// Per-window (peak frequency at the fundamental scale, SNR in dB) for harmonic `k`.
fn sweep(segs: &[Vec<f64>], rate: f64, f0: f64, k: usize, s: &Settings) -> Vec<(f64, f64)> {
    let step = 0.005;
    let n = (s.search_hz / step).round() as i64;
    let kf = k as f64;
    segs.iter()
        .map(|seg| {
            let bins: Vec<f64> = (-n..=n)
                .map(|i| power(seg, kf * (f0 + i as f64 * step), rate))
                .collect();
            let (imax, &pmax) = bins
                .iter()
                .enumerate()
                .max_by(|a, b| a.1.total_cmp(b.1))
                .unwrap_or((0, &0.0));
            // Parabolic interpolation between neighbouring bins.
            let off = if imax > 0 && imax + 1 < bins.len() {
                let (a, b, c) = (bins[imax - 1], bins[imax], bins[imax + 1]);
                let d = a - 2.0 * b + c;
                if d.abs() > f64::EPSILON {
                    0.5 * (a - c) / d
                } else {
                    0.0
                }
            } else {
                0.0
            };
            let freq = f0 + ((imax as f64 - n as f64) + off) * step;
            // The reference is the highest of as many off-band bins as were swept, so pure
            // noise scores about 0 dB (max against max, not max against median).
            let span = 2 * n + 1;
            let noise = (0..span)
                .map(|i| {
                    let side = if i % 2 == 0 { -1.0 } else { 1.0 };
                    let d = 1.0 + 2.0 * (i / 2) as f64 / span as f64 * 2.0; // 1 to 3 Hz away
                    power(seg, kf * f0 + side * d * kf.sqrt(), rate)
                })
                .fold(0.0, f64::max);
            let snr = 10.0 * ((pmax + 1e-30) / (noise + 1e-30)).log10();
            (freq, snr)
        })
        .collect()
}

fn windows(x: &[f64], rate: f64, s: &Settings) -> Vec<Vec<f64>> {
    let w = (s.window_s * rate).round() as usize;
    let hop = ((s.hop_s * rate).round() as usize).max(1);
    if w < 16 || x.len() < w {
        return Vec::new();
    }
    let hann: Vec<f64> = (0..w)
        .map(|i| 0.5 - 0.5 * (2.0 * PI * i as f64 / (w - 1) as f64).cos())
        .collect();
    (0..=(x.len() - w) / hop)
        .map(|j| {
            x[j * hop..j * hop + w]
                .iter()
                .zip(&hann)
                .map(|(a, b)| a * b)
                .collect()
        })
        .collect()
}

fn analyse_grid(segs: &[Vec<f64>], rate: f64, grid: Grid, s: &Settings) -> Report {
    let f0 = grid.nominal();
    let mut harmonics = Vec::new();
    let mut tracks = Vec::new();
    for k in 1..=s.analyse_harmonics.max(1) {
        if k as f64 * (f0 + s.search_hz) + 3.0 * (k as f64).sqrt() >= 0.38 * rate {
            break;
        }
        let res = sweep(segs, rate, f0, k, s);
        let snr = median(res.iter().map(|r| r.1).collect());
        harmonics.push(Harmonic {
            k,
            snr_db: if snr.is_nan() { f64::NEG_INFINITY } else { snr },
        });
        tracks.push(res.into_iter().map(|r| r.0).collect::<Vec<_>>());
    }
    let best = harmonics
        .iter()
        .enumerate()
        .max_by(|a, b| a.1.snr_db.total_cmp(&b.1.snr_db))
        .map(|(i, _)| i)
        .unwrap_or(0);
    let detected = harmonics.iter().any(|h| h.snr_db > s.detect_db);
    Report {
        grid,
        detected,
        best: harmonics.get(best).map(|h| h.k).unwrap_or(1),
        harmonics,
        track: tracks.into_iter().nth(best).unwrap_or_default(),
        hop_s: s.hop_s,
    }
}

/// Look for a mains-hum trace in mono audio. With `grid = None`, both 50 and 60 Hz
/// are examined and the stronger is reported.
pub fn analyse(samples: &[f32], rate: u32, grid: Option<Grid>, s: &Settings) -> Report {
    let (x, r) = decimate(samples, rate, target_rate(s.analyse_harmonics));
    let segs = windows(&x, r, s);
    let pick = |g| analyse_grid(&segs, r, g, s);
    match grid {
        Some(g) => pick(g),
        None => {
            let (a, b) = (pick(Grid::Hz50), pick(Grid::Hz60));
            let top = |r: &Report| {
                r.harmonics
                    .iter()
                    .map(|h| h.snr_db)
                    .fold(f64::NEG_INFINITY, f64::max)
            };
            if top(&a) > top(&b) {
                a
            } else {
                b
            }
        }
    }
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

/// What [`scrub`] did.
#[derive(Debug, Clone, PartialEq)]
pub struct Scrubbed {
    /// Harmonics found carrying hum (above [`Settings::presence_db`]) and notched.
    pub notched: Vec<usize>,
    /// Harmonics examined (up to [`Settings::scrub_harmonics`], below Nyquist).
    pub examined: usize,
}

/// Remove the grid hum, in place, from one channel.
///
/// First scans harmonics 1 to `scrub_harmonics` and keeps those whose median
/// peak stands [`Settings::presence_db`] above the neighbourhood; notching a
/// harmonic with no hum on it would only damage the content. Each kept harmonic
/// `k` gets a notch `k * notch_width_hz` wide, applied twice, forward and
/// backward, so it adds no phase shift. Check the result with [`analyse`]: the
/// scrub has worked only if nothing is detected.
pub fn scrub(samples: &mut [f32], rate: u32, grid: Grid, s: &Settings) -> Scrubbed {
    let r = rate as f64;
    let f0 = grid.nominal();
    let (dx, dr) = decimate(samples, rate, target_rate(s.scrub_harmonics));
    // Non-overlapping windows: presence needs a median, not a fine trace.
    let scan = Settings {
        hop_s: s.window_s,
        ..s.clone()
    };
    let segs = windows(&dx, dr, &scan);
    let mut notched = Vec::new();
    let mut examined = 0;
    for k in 1..=s.scrub_harmonics.max(1) {
        let kf = k as f64;
        if kf * (f0 + s.search_hz) + 3.0 * kf.sqrt() >= 0.38 * dr
            || kf * (f0 + s.notch_width_hz) >= 0.45 * r
        {
            break;
        }
        examined = k;
        let snr = median(sweep(&segs, dr, f0, k, &scan).iter().map(|v| v.1).collect());
        // Too short to measure: notch the first three harmonics anyway (fail closed).
        if (snr.is_nan() && k <= 3) || snr > s.presence_db {
            notched.push(k);
        }
    }
    let mut x: Vec<f64> = samples.iter().map(|&v| v as f64).collect();
    for &k in &notched {
        for _ in 0..2 {
            notch_zero_phase(&mut x, k as f64 * f0, k as f64 * s.notch_width_hz, r);
        }
    }
    for (o, v) in samples.iter_mut().zip(x) {
        *o = v as f32;
    }
    Scrubbed { notched, examined }
}

/// Mix channels to mono for analysis.
pub fn mono(channels: &[Vec<f32>]) -> Vec<f32> {
    let n = channels.first().map(|c| c.len()).unwrap_or(0);
    let k = channels.len().max(1) as f32;
    (0..n)
        .map(|i| channels.iter().map(|c| c[i]).sum::<f32>() / k)
        .collect()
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
    fn recording(hum: Option<f64>) -> Vec<f32> {
        let mut rng = Lcg(7);
        let n = RATE as usize * SECS;
        let mut phase = 0.0;
        (0..n)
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
            .collect()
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
        let r = analyse(&recording(Some(60.0)), RATE, Some(Grid::Hz60), &s);
        assert!(r.detected, "{:?}", r.harmonics);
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
        scrub(&mut x, RATE, Grid::Hz60, &s);
        let r = analyse(&x, RATE, Some(Grid::Hz60), &s);
        assert!(
            !r.detected,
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
        let r = analyse(&recording(None), RATE, None, &Settings::default());
        assert!(
            !r.detected,
            "false positive on a battery recording: {:?}",
            r.harmonics
        );
    }

    #[test]
    fn deny_scrub_damaging_content_outside_the_notches() {
        let before = recording(Some(60.0));
        let mut after = before.clone();
        scrub(&mut after, RATE, Grid::Hz60, &Settings::default());
        for f in [440.0, 1000.0] {
            let db = 10.0 * (band_power(&after, f) / band_power(&before, f)).log10();
            assert!(db.abs() < 0.5, "{f} Hz changed by {db:.2} dB");
        }
    }

    #[test]
    fn picks_the_right_grid() {
        let r = analyse(&recording(Some(50.0)), RATE, None, &Settings::default());
        assert_eq!(r.grid, Grid::Hz50);
        assert!(r.detected);
    }

    #[test]
    fn deny_metadata_chunks_surviving_a_rewrite() {
        let a = wav::Audio {
            rate: RATE,
            encoding: wav::Encoding::Int(16),
            channels: vec![vec![0.0, 0.25, -0.5, 0.75], vec![0.1, -0.1, 0.2, -0.2]],
            dropped_chunks: vec![],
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
    fn float_and_24_bit_round_trip() {
        for enc in [wav::Encoding::Float32, wav::Encoding::Int(24)] {
            let a = wav::Audio {
                rate: 48000,
                encoding: enc,
                channels: vec![vec![0.5, -0.25, 0.125]],
                dropped_chunks: vec![],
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
        let done = scrub(&mut x, RATE, Grid::Hz60, &Settings::default());
        assert_eq!(
            done.notched,
            vec![1, 2, 3],
            "only the harmonics that carry hum may be notched"
        );
        let mut quiet = recording(None);
        assert!(scrub(&mut quiet, RATE, Grid::Hz60, &Settings::default())
            .notched
            .is_empty());
    }
}
