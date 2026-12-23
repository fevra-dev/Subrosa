//! Can a scrubbed file still be dated? The attacker here undoes the notch filter, then matches what
//! is left against the true grid log and 100 logs from other times. This is a stronger attack than
//! the crate's own re-check, which only looks for hum standing above the sound around it.

use std::{f64::consts::PI, fs, path::PathBuf, process::Command};
use subrosa_enf::wav;

const RATE: usize = 8000;
const SECS: usize = 120;
const DECOYS: u64 = 100;
/// The baseband rate used for matching, in Hz.
const BASE: usize = 4;

struct Rng(u64);
impl Rng {
    fn uniform(&mut self) -> f64 {
        self.0 = self
            .0
            .wrapping_mul(6364136223846793005)
            .wrapping_add(1442695040888963407);
        (self.0 >> 11) as f64 / (1u64 << 53) as f64
    }
}

/// Phase in cycles that a grid log adds to the nominal hum: the sum of slow swings of its frequency.
struct Log(Vec<(f64, f64, f64)>);
impl Log {
    /// `rms_hz` is how far the frequency wanders.
    fn new(seed: u64, rms_hz: f64) -> Self {
        let mut r = Rng(seed.wrapping_mul(7919) + 13);
        for _ in 0..20 {
            r.uniform();
        }
        let swings = 12;
        let depth = rms_hz * (2.0 / swings as f64).sqrt();
        Log((0..swings)
            .map(|_| {
                let period = 6.0 * (90.0f64 / 6.0).powf(r.uniform());
                (
                    1.0 / period,
                    2.0 * PI * r.uniform(),
                    depth * period / (2.0 * PI),
                )
            })
            .collect())
    }
    fn cycles(&self, t: f64) -> f64 {
        self.0
            .iter()
            .map(|(f, p, a)| a * (2.0 * PI * f * t + p).sin())
            .sum()
    }
}

/// The supply offsets the tool notches: the 5th, 50th and 95th percentile of the frequency it
/// tracks in 8 s windows. Someone holding the true log can work them out.
fn notch_offsets(log: &Log) -> [f64; 3] {
    let mut track: Vec<f64> = (0..SECS - 8)
        .map(|t| (log.cycles(t as f64 + 8.0) - log.cycles(t as f64)) / 8.0)
        .collect();
    track.sort_by(f64::total_cmp);
    [0.05, 0.5, 0.95].map(|p| track[((track.len() - 1) as f64 * p) as usize])
}

/// Shift harmonic `k` of 60 Hz down to 0 Hz and keep `BASE` complex samples a second, behind a
/// Kaiser filter steep enough (about -150 dB) that nothing outside the notch folds into it.
fn baseband(x: &[f32], k: usize) -> Vec<(f64, f64)> {
    let bessel = |v: f64| {
        let (mut sum, mut term) = (1.0, 1.0);
        for n in 1..80 {
            term *= (v / (2.0 * n as f64)).powi(2);
            sum += term;
        }
        sum
    };
    let len = 4 * RATE;
    let window: Vec<f64> = (0..len)
        .map(|i| 2.0 * (i as f64 + 0.5) / len as f64 - 1.0)
        .map(|u| bessel(20.0 * (1.0 - u * u).sqrt()) / bessel(20.0))
        .collect();
    // 60 k Hz repeats exactly every second, so one second of the oscillator is enough.
    let turn: Vec<(f64, f64)> = (0..RATE)
        .map(|i| (2.0 * PI * ((60 * k * i) % RATE) as f64 / RATE as f64).sin_cos())
        .collect();
    let step = RATE / BASE;
    (0..x.len() / step)
        .map(|b| {
            let first = (b * step + step / 2) as isize - (len / 2) as isize;
            window
                .iter()
                .enumerate()
                .fold((0.0, 0.0), |(re, im), (i, w)| {
                    let n = first + i as isize;
                    match usize::try_from(n).ok().and_then(|n| Some((n, *x.get(n)?))) {
                        Some((n, v)) => {
                            let (s, c) = turn[n % RATE];
                            (re + w * v as f64 * c, im - w * v as f64 * s)
                        }
                        None => (re, im),
                    }
                })
        })
        .collect()
}

/// Divide out the notch's response, with the gain limited by `eps`.
fn undo_notch(z: &[(f64, f64)], k: usize, offsets: &[f64], eps: f64) -> Vec<(f64, f64)> {
    let n = z.len();
    let turn = |sign: f64, v: &[(f64, f64)], i: usize| {
        v.iter()
            .enumerate()
            .fold((0.0, 0.0), |(re, im), (j, &(a, b))| {
                let (s, c) = (sign * 2.0 * PI * ((i * j) % n) as f64 / n as f64).sin_cos();
                (re + a * c - b * s, im + a * s + b * c)
            })
    };
    let half_width = 0.5 * k as f64;
    let spectrum: Vec<(f64, f64)> = (0..n)
        .map(|i| {
            let bin = if i > n / 2 {
                i as f64 - n as f64
            } else {
                i as f64
            };
            let f = bin * BASE as f64 / n as f64;
            let h: f64 = offsets
                .iter()
                .map(|o| (f - k as f64 * o).powi(2))
                .map(|d| d / (d + half_width * half_width))
                .product();
            let (re, im) = turn(-1.0, z, i);
            let g = h / (h * h + eps * eps);
            (re * g, im * g)
        })
        .collect();
    (0..n).map(|i| turn(1.0, &spectrum, i)).collect()
}

fn match_level(z: &[(f64, f64)], log: &Log, k: usize) -> f64 {
    let (re, im) = z
        .iter()
        .enumerate()
        .fold((0.0, 0.0), |(re, im), (j, &(a, b))| {
            let t = (j as f64 + 0.5) / BASE as f64;
            let (s, c) = (2.0 * PI * k as f64 * log.cycles(t)).sin_cos();
            (re + a * c + b * s, im + b * c - a * s)
        });
    re.hypot(im)
}

/// How far the true log stands above the best of the wrong ones, over every way of attacking.
/// 75 unrelated logs per case scored a median of 0.8 to 0.95, 95th percentile 1.08 to 1.23.
fn advantage(x: &[f32], truth: &Log, wander: f64) -> f64 {
    let decoys: Vec<Log> = (1..=DECOYS).map(|d| Log::new(1000 + d, wander)).collect();
    let mut best: f64 = 0.0;
    for k in 1..=3 {
        let z = baseband(x, k);
        let mut views = vec![z.clone()];
        for eps in [1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8] {
            views.push(undo_notch(&z, k, &notch_offsets(truth), eps));
        }
        for y in views {
            let wrong = decoys
                .iter()
                .map(|d| match_level(&y, d, k))
                .fold(0.0, f64::max);
            best = best.max(match_level(&y, truth, k) / wrong);
        }
    }
    best
}

fn dated_before_and_after(
    name: &str,
    seed: u64,
    level: f64,
    wander: f64,
    encoding: wav::Encoding,
) -> (f64, f64) {
    let truth = Log::new(seed, wander);
    let mut noise = Rng(seed + 500);
    let x: Vec<f32> = (0..SECS * RATE)
        .map(|i| {
            let t = i as f64 / RATE as f64;
            let cycles = 60.0 * t + truth.cycles(t);
            let hum: f64 = (1..=3).map(|k| (2.0 * PI * k as f64 * cycles).sin()).sum();
            let n = (0..6).map(|_| noise.uniform()).sum::<f64>() - 3.0;
            (level * hum + 0.014 * n) as f32
        })
        .collect();
    let path = PathBuf::from(env!("CARGO_TARGET_TMPDIR")).join(format!("log-{name}{seed}.wav"));
    let out = path.with_extension("out.wav");
    let _ = fs::remove_file(&out);
    let audio = wav::Audio {
        rate: RATE as u32,
        encoding,
        channels: vec![x],
        dropped_chunks: vec![],
    };
    fs::write(&path, wav::encode(&audio).unwrap()).unwrap();
    let run = Command::new(env!("CARGO_BIN_EXE_subrosa-enf"))
        .args(["scrub", path.to_str().unwrap(), out.to_str().unwrap()])
        .output()
        .unwrap();
    assert_eq!(
        run.status.code(),
        Some(0),
        "{}",
        String::from_utf8_lossy(&run.stdout)
    );
    let read = |p: &PathBuf| {
        wav::decode(&fs::read(p).unwrap())
            .unwrap()
            .channels
            .remove(0)
    };
    (
        advantage(&read(&path), &truth, wander),
        advantage(&read(&out), &truth, wander),
    )
}

fn assert_undatable(name: &str, level: f64, wander: f64, encoding: wav::Encoding) {
    let runs: Vec<_> = (1..=5)
        .map(|seed| {
            let name = name.to_string();
            std::thread::spawn(move || dated_before_and_after(&name, seed, level, wander, encoding))
        })
        .collect();
    let (mut before, mut after): (Vec<f64>, Vec<f64>) =
        runs.into_iter().map(|r| r.join().unwrap()).unzip();
    before.sort_by(f64::total_cmp);
    after.sort_by(f64::total_cmp);
    println!("{name}: true log over best wrong log: before {before:.2?}, after {after:.2?}");
    assert!(
        before[0] > 1.5,
        "{name}: the fixture must be datable, got {before:.2?}"
    );
    assert!(
        after[2] < 1.15,
        "{name}: still datable after a scrub that exited 0: {after:.2?}"
    );
}

#[test]
fn deny_dating_a_scrubbed_file_with_loud_hum() {
    // Float samples: no rounding noise to hide what is left.
    assert_undatable("loud", 0.02, 0.02, wav::Encoding::Float32);
}

#[test]
fn deny_dating_a_scrubbed_file_from_a_restless_grid() {
    assert_undatable("restless", 0.02, 0.05, wav::Encoding::Int(16));
}

#[test]
fn deny_dating_a_scrubbed_file_with_quiet_hum() {
    assert_undatable("quiet", 0.002, 0.02, wav::Encoding::Int(16));
}
