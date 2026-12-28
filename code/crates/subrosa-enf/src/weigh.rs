//! Weighing the channels against the sound beside a harmonic (ADR-0013, X2).
//!
//! Hum can stand out in one mix of the channels and in no other. For each frequency this scores
//! `v^H N^-1 v`, with `v` the channels' values and `N` their covariance beside the harmonic: the
//! height of the hum in the fixed mix where it stands out most.

use std::{collections::VecDeque, ops::RangeInclusive};

/// One complex spectrum value.
pub(crate) type Bin = (f64, f64);

/// The spectrum bins that decide about one harmonic of one supply.
pub(crate) struct Band {
    /// Where the hum would be.
    pub sweep: RangeInclusive<usize>,
    /// The sound it is compared with, below and above.
    pub beside: [RangeInclusive<usize>; 2],
}

impl Band {
    /// From the first bin of the sound below to the last of the sound above.
    pub fn all(&self) -> RangeInclusive<usize> {
        *self.beside[0].start()..=*self.beside[1].end()
    }
}

/// One window at one harmonic, with the channels weighed.
pub(crate) struct Weighed {
    /// Weighed power for each bin of [`Band::all`].
    pub power: Vec<f64>,
    /// How much of each channel goes into the mix where the strongest bin stands out, unit length.
    pub mix: Vec<f64>,
}

/// Windows either side whose covariance is averaged in, because one window is a noisy estimate.
const EITHER_SIDE: usize = 4;

/// Weighs a recording window by window. It holds the few windows it needs, not the recording.
pub(crate) struct Weigher<'a> {
    bands: &'a [Band],
    /// Windows not weighed yet, one spectrum per channel each.
    waiting: VecDeque<Vec<Vec<Bin>>>,
    /// For each band, the covariances of the windows around the first one waiting.
    around: Vec<VecDeque<Vec<Bin>>>,
    weighed: usize,
}

impl<'a> Weigher<'a> {
    pub fn new(bands: &'a [Band]) -> Self {
        Weigher {
            bands,
            waiting: VecDeque::new(),
            around: bands.iter().map(|_| VecDeque::new()).collect(),
            weighed: 0,
        }
    }

    /// Take the next window. Returns an earlier one, weighed at every band, once enough windows
    /// after it are known.
    pub fn push(&mut self, window: Vec<Vec<Bin>>) -> Option<Vec<Weighed>> {
        for (band, around) in self.bands.iter().zip(&mut self.around) {
            around.push_back(covariance(&window, band));
        }
        self.waiting.push_back(window);
        (self.waiting.len() > EITHER_SIDE)
            .then(|| self.next_waiting())
            .flatten()
    }

    /// After the last [`Weigher::push`]: weigh the first window still waiting.
    pub fn next_waiting(&mut self) -> Option<Vec<Weighed>> {
        let window = self.waiting.pop_front()?;
        let result = self
            .bands
            .iter()
            .zip(&self.around)
            .map(|(band, around)| weigh(&window, band, around))
            .collect();
        if self.weighed >= EITHER_SIDE {
            for around in &mut self.around {
                around.pop_front();
            }
        }
        self.weighed += 1;
        Some(result)
    }
}

/// `a` times the conjugate of `b`.
fn times_conj(a: Bin, b: Bin) -> Bin {
    (a.0 * b.0 + a.1 * b.1, a.1 * b.0 - a.0 * b.1)
}

/// The channels' covariance over the sound beside the harmonic, row by row, lower half only.
fn covariance(window: &[Vec<Bin>], band: &Band) -> Vec<Bin> {
    let n = window.len();
    let mut out = vec![(0.0, 0.0); n * n];
    for i in 0..n {
        for j in 0..=i {
            let v = &mut out[i * n + j];
            for b in band.beside.iter().cloned().flatten() {
                let p = times_conj(window[i][b], window[j][b]);
                *v = (v.0 + p.0, v.1 + p.1);
            }
        }
    }
    out
}

/// The Cholesky factor of the mean covariance, row by row. The small addition to the diagonal
/// keeps it solvable when a channel is silent or repeats another.
fn factor(around: &VecDeque<Vec<Bin>>, bins: usize, n: usize) -> Vec<Bin> {
    let mut l = vec![(0.0, 0.0); n * n];
    for one in around {
        for (sum, v) in l.iter_mut().zip(one) {
            *sum = (sum.0 + v.0, sum.1 + v.1);
        }
    }
    let count = (bins * around.len()) as f64;
    l.iter_mut().for_each(|v| *v = (v.0 / count, v.1 / count));
    let trace: f64 = (0..n).map(|i| l[i * n + i].0).sum();
    let floor = 1e-9 * trace / n as f64 + 1e-30;
    for i in 0..n {
        for j in 0..=i {
            let mut v = l[i * n + j];
            for k in 0..j {
                let p = times_conj(l[i * n + k], l[j * n + k]);
                v = (v.0 - p.0, v.1 - p.1);
            }
            l[i * n + j] = if i == j {
                ((v.0 + floor).max(floor).sqrt(), 0.0)
            } else {
                let d = l[j * n + j].0;
                (v.0 / d, v.1 / d)
            };
        }
    }
    l
}

fn weigh(window: &[Vec<Bin>], band: &Band, around: &VecDeque<Vec<Bin>>) -> Weighed {
    let n = window.len();
    let bins = band.beside.iter().cloned().map(Iterator::count).sum();
    let l = factor(around, bins, n);
    let mut y = vec![(0.0, 0.0); n];
    let mut strongest = (0.0, vec![(0.0, 0.0); n]);
    let mut power = Vec::with_capacity(band.all().count());
    for b in band.all() {
        // Solve L y = v; then |y|^2 is v^H N^-1 v.
        for i in 0..n {
            let mut v = window[i][b];
            for (k, &y) in y.iter().enumerate().take(i) {
                let (re, im) = l[i * n + k];
                v = (v.0 - (re * y.0 - im * y.1), v.1 - (re * y.1 + im * y.0));
            }
            let d = l[i * n + i].0;
            y[i] = (v.0 / d, v.1 / d);
        }
        let p = y.iter().map(|v| v.0 * v.0 + v.1 * v.1).sum();
        if band.sweep.contains(&b) && p > strongest.0 {
            strongest = (p, y.clone());
        }
        power.push(p);
    }
    // Solve L^H u = y, which makes u = N^-1 v: the mix in which this bin stands out most.
    let mut u = strongest.1;
    for i in (0..n).rev() {
        for k in i + 1..n {
            let p = times_conj(u[k], l[k * n + i]);
            u[i] = (u[i].0 - p.0, u[i].1 - p.1);
        }
        let d = l[i * n + i].0;
        u[i] = (u[i].0 / d, u[i].1 / d);
    }
    Weighed {
        power,
        mix: unit(without_phase(&u)),
    }
}

/// The real weights closest to `u`, whatever phase its line had in this window.
fn without_phase(u: &[Bin]) -> Vec<f64> {
    let (re, im) = u.iter().fold((0.0, 0.0), |(re, im), (a, b)| {
        (re + a * a - b * b, im + 2.0 * a * b)
    });
    let (sin, cos) = (0.5 * f64::atan2(im, re)).sin_cos();
    u.iter().map(|(a, b)| a * cos + b * sin).collect()
}

/// Scaled to unit length; all zeros stay as they are.
fn unit(mut v: Vec<f64>) -> Vec<f64> {
    let length = v.iter().map(|x| x * x).sum::<f64>().sqrt();
    if length > 0.0 {
        v.iter_mut().for_each(|x| *x /= length);
    }
    v
}

/// The mean of several windows' mixes, `n` weights each. A mix and its negative are the same mix,
/// so the signs are matched to the sum so far.
pub(crate) fn mean_mix(mixes: &[f64], n: usize) -> Vec<f64> {
    unit(mixes.chunks(n).fold(vec![0.0; n], |sum, mix| {
        let along: f64 = sum.iter().zip(mix).map(|(a, b)| a * b).sum();
        let sign = if along < 0.0 { -1.0 } else { 1.0 };
        sum.iter().zip(mix).map(|(a, b)| a + sign * b).collect()
    }))
}
