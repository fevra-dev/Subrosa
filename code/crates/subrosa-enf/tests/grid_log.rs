//! Can a scrubbed file still be dated? The attacker here undoes the notch filter, then matches what
//! is left against the true grid log and 100 logs from other times. This is a stronger attack than
//! the crate's own re-check, which only looks for hum standing above the sound around it. It also
//! reads the sidebands that a changing level gives the hum, which no notch reaches.

use std::{
    f64::consts::PI,
    fs,
    path::{Path, PathBuf},
    process::{Command, Output},
};
use subrosa_enf::wav;

const RATE: usize = 8000;
const SECS: usize = 120;
const DECOYS: u64 = 100;
/// The baseband rate used for matching, in Hz.
const BASE: usize = 4;
/// The one that also holds the sidebands, and hum that wanders further on high harmonics.
const WIDE: usize = 64;
/// A leak: the true log this far above the best of the wrong ones.
const DATABLE: f64 = 1.3;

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

/// Shift `hz` down to 0 Hz and keep `base` complex samples a second, behind a Kaiser filter steep
/// enough (about -150 dB) that nothing outside the notch folds into it.
fn baseband(x: &[f32], rate: usize, hz: usize, base: usize) -> Vec<(f64, f64)> {
    let bessel = |v: f64| {
        let (mut sum, mut term) = (1.0, 1.0);
        for n in 1..80 {
            term *= (v / (2.0 * n as f64)).powi(2);
            sum += term;
        }
        sum
    };
    let len = 16 * rate / base;
    let window: Vec<f64> = (0..len)
        .map(|i| 2.0 * (i as f64 + 0.5) / len as f64 - 1.0)
        .map(|u| bessel(20.0 * (1.0 - u * u).sqrt()) / bessel(20.0))
        .collect();
    // A whole number of hertz repeats every second, so one second of the oscillator is enough.
    let turn: Vec<(f64, f64)> = (0..rate)
        .map(|i| (2.0 * PI * ((hz * i) % rate) as f64 / rate as f64).sin_cos())
        .collect();
    let step = rate / base;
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
                            let (s, c) = turn[n % rate];
                            (re + w * v as f64 * c, im - w * v as f64 * s)
                        }
                        None => (re, im),
                    }
                })
        })
        .collect()
}

/// Divide out the notch's response, with the gain limited by `eps`.
fn undo_notch(
    z: &[(f64, f64)],
    k: usize,
    offsets: &[f64],
    width: f64,
    eps: f64,
) -> Vec<(f64, f64)> {
    let n = z.len();
    let circle: Vec<(f64, f64)> = (0..n)
        .map(|i| (2.0 * PI * i as f64 / n as f64).sin_cos())
        .collect();
    let turn = |sign: f64, v: &[(f64, f64)], i: usize| {
        v.iter()
            .enumerate()
            .fold((0.0, 0.0), |(re, im), (j, &(a, b))| {
                let (s, c) = circle[(i * j) % n];
                let s = sign * s;
                (re + a * c - b * s, im + a * s + b * c)
            })
    };
    let half_width = 0.5 * width * k as f64;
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

/// A log's phase, in cycles, at each of `base` samples a second.
fn phases(log: &Log, base: usize) -> Vec<f64> {
    (0..SECS * base)
        .map(|j| log.cycles((j as f64 + 0.5) / base as f64))
        .collect()
}

/// How well `z` turns `times` as fast as the log.
fn match_level(z: &[(f64, f64)], phases: &[f64], times: f64) -> f64 {
    let (re, im) = z
        .iter()
        .zip(phases)
        .fold((0.0, 0.0), |(re, im), (&(a, b), p)| {
            let (s, c) = (2.0 * PI * times * p).sin_cos();
            (re + a * c + b * s, im + b * c - a * s)
        });
    re.hypot(im)
}

/// The true log, then the wrong ones.
fn candidates(truth: &Log, wander: f64, base: usize) -> Vec<Vec<f64>> {
    std::iter::once(phases(truth, base))
        .chain((1..=DECOYS).map(|d| phases(&Log::new(1000 + d, wander), base)))
        .collect()
}

fn lead(scores: &[f64]) -> f64 {
    scores[0] / scores[1..].iter().copied().fold(0.0, f64::max)
}

/// Each log's level at one place after another, added up so that every place weighs the same.
fn added_up(scores: impl Iterator<Item = Vec<f64>>) -> Vec<f64> {
    scores.fold(vec![0.0; 1 + DECOYS as usize], |mut sum, scores| {
        let typical = scores[1..].iter().sum::<f64>() / DECOYS as f64;
        sum.iter_mut()
            .zip(&scores)
            .for_each(|(sum, v)| *sum += v / typical);
        sum
    })
}

/// The true log's lead in the sidebands of the first `harmonics`. A changing level puts them on both
/// sides alike, so squaring them gives a line at twice the hum's phase, whatever the level did.
fn sideband_advantage(x: &[f32], truth: &Log, wander: f64, harmonics: usize) -> f64 {
    let logs = candidates(truth, wander, WIDE);
    let each = (1..=harmonics).map(|k| {
        let z = baseband(x, RATE, 60 * k, WIDE);
        let squared: Vec<(f64, f64)> = (0..z.len())
            .map(|i| {
                // Without what lies within about 1 Hz of the harmonic: the scrub's own noise.
                let near = &z[i.saturating_sub(WIDE / 2)..(i + WIDE / 2).min(z.len())];
                let sum = near.iter().fold((0.0, 0.0), |s, v| (s.0 + v.0, s.1 + v.1));
                let n = near.len() as f64;
                (z[i].0 - sum.0 / n, z[i].1 - sum.1 / n)
            })
            .map(|(re, im)| (re * re - im * im, 2.0 * re * im))
            .collect();
        let stretch = 10 * WIDE;
        logs.iter()
            .map(|log| {
                squared
                    .chunks(stretch)
                    .zip(log.chunks(stretch))
                    .map(|(z, log)| match_level(z, log, 2.0 * k as f64))
                    .sum()
            })
            .collect()
    });
    lead(&added_up(each))
}

/// The true log's lead on harmonics of 60 Hz that lie above half the sample rate, and so were folded
/// back from it by sampling without a filter. Folding turns the hum's phase the other way.
fn folded_advantage(x: &[f32], rate: usize, truth: &Log, wander: f64, ks: &[usize]) -> f64 {
    let logs = candidates(truth, wander, WIDE);
    let each = ks.iter().map(|k| {
        let z = baseband(x, rate, rate - 60 * k, WIDE);
        logs.iter()
            .map(|log| match_level(&z, log, -(*k as f64)))
            .collect()
    });
    lead(&added_up(each))
}

/// How far the true log stands above the best of 100 wrong ones: the best result over every way of
/// attacking, on each harmonic alone and on all of them together.
fn advantage(x: &[f32], truth: &Log, wander: f64, harmonics: usize) -> f64 {
    let logs = candidates(truth, wander, BASE);
    // The notches of a plain scrub, those of `--always`, and its narrow ones above the tenth harmonic.
    let shapes = [
        (notch_offsets(truth), 1.0),
        ([-0.1, 0.0, 0.1], 0.5),
        (notch_offsets(truth), 0.05),
    ];
    let mut views = vec![None];
    for shape in shapes {
        views.extend([1e-2, 1e-4, 1e-6, 1e-8].map(|eps| Some((shape, eps))));
    }
    let bands: Vec<Vec<(f64, f64)>> = (1..=harmonics)
        .map(|k| baseband(x, RATE, 60 * k, BASE))
        .collect();
    let mut best = sideband_advantage(x, truth, wander, harmonics);
    for view in views {
        let mut together = vec![0.0; logs.len()];
        for (k, z) in (1..).zip(&bands) {
            let y = match view {
                Some(((offsets, width), eps)) => undo_notch(z, k, &offsets, width, eps),
                None => z.clone(),
            };
            let scores: Vec<f64> = logs.iter().map(|l| match_level(&y, l, k as f64)).collect();
            best = best.max(lead(&scores));
            let typical = scores[1..].iter().map(|v| v * v).sum::<f64>() / DECOYS as f64;
            for (sum, v) in together.iter_mut().zip(&scores) {
                *sum += v * v / typical;
            }
        }
        let together: Vec<f64> = together.iter().map(|v| v.sqrt()).collect();
        best = best.max(lead(&together));
    }
    best
}

#[derive(Clone, Copy)]
struct Case {
    name: &'static str,
    /// Amplitude of each hum harmonic; the noise is about 0.01 rms.
    level: f64,
    harmonics: usize,
    wander: f64,
    encoding: wav::Encoding,
    options: &'static [&'static str],
}

fn read(path: &PathBuf) -> Vec<f32> {
    let mut audio = wav::decode(&fs::read(path).unwrap()).unwrap();
    audio.channels.remove(0)
}

/// Noise of about 0.01 rms, and 60 Hz hum with these harmonics, each with its amplitude.
fn recording(truth: &Log, seed: u64, harmonics: &[(usize, f64)]) -> Vec<f64> {
    let mut noise = Rng(seed + 500);
    (0..SECS * RATE)
        .map(|i| {
            let t = i as f64 / RATE as f64;
            let cycles = 60.0 * t + truth.cycles(t);
            let hum: f64 = harmonics
                .iter()
                .map(|(k, level)| level * (2.0 * PI * *k as f64 * cycles).sin())
                .sum();
            let n = (0..6).map(|_| noise.uniform()).sum::<f64>() - 3.0;
            hum + 0.014 * n
        })
        .collect()
}

fn write(name: &str, x: &[f64], rate: usize, encoding: wav::Encoding) -> PathBuf {
    let path = PathBuf::from(env!("CARGO_TARGET_TMPDIR")).join(format!("log-{name}.wav"));
    let audio = wav::Audio {
        rate: rate as u32,
        encoding,
        channels: vec![x.iter().map(|v| *v as f32).collect()],
        dropped_chunks: vec![],
        missing_bytes: 0,
    };
    fs::write(&path, wav::encode(&audio).unwrap()).unwrap();
    path
}

fn scrub(path: &Path, options: &[&str]) -> (Output, PathBuf) {
    let out = path.with_extension("out.wav");
    let _ = fs::remove_file(&out);
    let run = Command::new(env!("CARGO_BIN_EXE_subrosa-enf"))
        .args(["scrub", path.to_str().unwrap(), out.to_str().unwrap()])
        .args(options)
        .output()
        .unwrap();
    (run, out)
}

/// Now and then the self-check refuses steady hum by chance, and every scrub fills in new noise, so
/// someone who is refused may well try again.
fn scrub_again_if_refused(path: &Path, options: &[&str]) -> (Output, PathBuf) {
    let (mut run, mut out) = scrub(path, options);
    for _ in 0..2 {
        if run.status.success() {
            break;
        }
        (run, out) = scrub(path, options);
    }
    (run, out)
}

/// Write the fixture and scrub it.
fn scrubbed(case: Case, seed: u64) -> (PathBuf, PathBuf) {
    let harmonics: Vec<(usize, f64)> = (1..=case.harmonics).map(|k| (k, case.level)).collect();
    let x = recording(&Log::new(seed, case.wander), seed, &harmonics);
    let path = write(&format!("{}{seed}", case.name), &x, RATE, case.encoding);
    let (run, out) = scrub_again_if_refused(&path, case.options);
    assert_eq!(
        run.status.code(),
        Some(0),
        "{}{}",
        String::from_utf8_lossy(&run.stdout),
        String::from_utf8_lossy(&run.stderr)
    );
    (path, out)
}

/// The true log's lead before and after a scrub, sorted, over five recordings.
fn leads(case: Case) -> (Vec<f64>, Vec<f64>) {
    let runs: Vec<_> = (1..=5)
        .map(|seed| {
            std::thread::spawn(move || {
                let (path, out) = scrubbed(case, seed);
                let truth = Log::new(seed, case.wander);
                let lead = |p| advantage(&read(p), &truth, case.wander, case.harmonics);
                (lead(&path), lead(&out))
            })
        })
        .collect();
    let (mut before, mut after): (Vec<f64>, Vec<f64>) =
        runs.into_iter().map(|r| r.join().unwrap()).unzip();
    before.sort_by(f64::total_cmp);
    after.sort_by(f64::total_cmp);
    println!("{}: before {before:.2?}, after {after:.2?}", case.name);
    (before, after)
}

fn assert_undatable(case: Case) {
    let (before, after) = leads(case);
    assert!(before[0] > 1.5, "the fixture must be datable: {before:.2?}");
    assert!(
        after[2] < DATABLE,
        "{}: still datable after a scrub that exited 0: {after:.2?}",
        case.name
    );
}

const LOUD: Case = Case {
    name: "loud",
    level: 0.02,
    harmonics: 3,
    wander: 0.02,
    encoding: wav::Encoding::Float32, // no rounding noise to hide what is left
    options: &[],
};

#[test]
fn deny_dating_a_scrubbed_file_with_loud_hum() {
    assert_undatable(LOUD);
}

#[test]
fn deny_dating_a_scrubbed_file_from_a_restless_grid() {
    assert_undatable(Case {
        name: "restless",
        wander: 0.05,
        ..LOUD
    });
}

/// No harmonic stands out by itself. The search through all of them together finds these files, so
/// the scrub first replaces what it traced, then `--always` replaces the rest unseen.
const FAINT: Case = Case {
    name: "faint",
    level: 0.00025,
    harmonics: 10,
    options: &["--always"],
    ..LOUD
};

#[test]
fn deny_dating_a_file_with_faint_hum_after_scrub_always() {
    assert_undatable(FAINT);
}

#[test]
fn deny_dating_a_file_with_fainter_hum_after_scrub_always() {
    assert_undatable(Case {
        name: "fainter",
        level: 0.000125,
        ..FAINT
    });
}

/// Five files changed the same way: the true log's lead in those that `scrub` passed, sorted.
fn leads_of_passed(
    name: &'static str,
    harmonics: &'static [(usize, f64)],
    change: fn(Vec<f64>) -> (Vec<f64>, usize),
    options: &'static [&'static str],
    attack: fn(&[f32], &Log) -> f64,
) -> Vec<f64> {
    let runs: Vec<_> = (1..=5)
        .map(|seed| {
            std::thread::spawn(move || {
                let truth = Log::new(seed, LOUD.wander);
                let (x, rate) = change(recording(&truth, seed, harmonics));
                let path = write(&format!("{name}{seed}"), &x, rate, LOUD.encoding);
                let (run, out) = scrub_again_if_refused(&path, options);
                let code = run.status.code().unwrap();
                assert!([0, 3, 4].contains(&code), "{name}, seed {seed}: {code}");
                (code == 0).then(|| attack(&read(&out), &truth))
            })
        })
        .collect();
    let mut leads: Vec<f64> = runs.into_iter().filter_map(|r| r.join().unwrap()).collect();
    leads.sort_by(f64::total_cmp);
    println!("{name}: {} of 5 passed, {leads:.2?}", leads.len());
    leads
}

fn rounded(x: &[f64], bits: i32) -> Vec<f64> {
    let steps = 2f64.powi(bits - 1);
    x.iter().map(|v| (v * steps).round() / steps).collect()
}

fn clip(x: Vec<f64>) -> (Vec<f64>, usize) {
    let rms = (x.iter().map(|v| v * v).sum::<f64>() / x.len() as f64).sqrt();
    let clipped = x.iter().map(|v| v.clamp(-1.5 * rms, 1.5 * rms));
    (clipped.collect(), RATE)
}

const HUM: &[(usize, f64)] = &[(1, 0.02), (2, 0.02), (3, 0.02)];

/// Distortion adds harmonics of its own, so this attack reads all twenty that are examined.
fn on_every_harmonic(x: &[f32], truth: &Log) -> f64 {
    advantage(x, truth, LOUD.wander, 20)
}

#[test]
fn deny_dating_a_distorted_file_that_passed() {
    // Six times louder, or nearly every sample would round to silence at 4 bits.
    let to_4_bits = |x: Vec<f64>| {
        let louder: Vec<f64> = x.iter().map(|v| 6.0 * v).collect();
        (rounded(&louder, 4), RATE)
    };
    let to_8_bits = |x: Vec<f64>| (rounded(&x, 8), RATE);
    for leads in [
        leads_of_passed("8-bit", HUM, to_8_bits, &[], on_every_harmonic),
        leads_of_passed("4-bit", HUM, to_4_bits, &[], on_every_harmonic),
    ] {
        assert_most_undatable(leads);
    }
}

const LEAKS: &str = "still datable after a scrub that exited 0";

/// A known leak (ADR-0013, Y5): clipping spreads loud hum onto more harmonics, and some of those are
/// too quiet for `scrub` to notice. When that is fixed, this test fails: make it a plain one.
#[test]
#[should_panic(expected = "still datable after a scrub that exited 0")]
fn deny_dating_a_clipped_file() {
    let leads = leads_of_passed("clipped", HUM, clip, &[], on_every_harmonic);
    let worst = leads.last().expect("some file must pass");
    assert!(*worst < DATABLE, "{LEAKS}: {leads:.2?}");
}

/// `--always` replaces the harmonics that are too quiet to notice as well, in narrow bands.
#[test]
fn deny_dating_a_clipped_file_after_scrub_always() {
    let always = &["--always"];
    assert_most_undatable(leads_of_passed(
        "clipped-always",
        HUM,
        clip,
        always,
        on_every_harmonic,
    ));
}

fn assert_most_undatable(leads: Vec<f64>) {
    assert!(leads.len() > 2, "too few passed to judge: {leads:.2?}");
    assert!(leads[leads.len() / 2] < DATABLE, "{LEAKS}: {leads:.2?}");
}

/// A known leak (ADR-0013, Y5): `scrub` looks at whole multiples of the supply, and hum folded back
/// by sampling without a filter lies between them. When that is fixed, this test fails: make it a
/// plain one.
#[test]
#[should_panic(expected = "still datable after a scrub that exited 0")]
fn deny_dating_a_file_sampled_without_a_filter() {
    const FOLDED: [usize; 4] = [34, 37, 40, 43];
    const BUZZ: &[(usize, f64)] = &[
        (1, 0.02),
        (2, 0.02),
        (3, 0.02),
        (34, 0.005),
        (37, 0.005),
        (40, 0.005),
        (43, 0.005),
    ];
    let halved = |x: Vec<f64>| (x.into_iter().step_by(2).collect(), RATE / 2);
    let leads = leads_of_passed("halved", BUZZ, halved, &[], |x, truth| {
        folded_advantage(x, RATE / 2, truth, LOUD.wander, &FOLDED)
    });
    let worst = leads.last().expect("some file must pass");
    assert!(*worst < DATABLE, "{LEAKS}: {leads:.2?}");
}

/// The attack must see a leak where there is one: hum whose level never rests keeps its trace in the
/// sidebands. `scrub` refuses these files, so what it wrote is there to attack.
#[test]
fn deny_an_attack_that_misses_modulated_hum() {
    let leads: Vec<f64> = (1..=3)
        .map(|seed| {
            let truth = Log::new(seed, LOUD.wander);
            let mut x = recording(&truth, seed, HUM);
            for (i, v) in x.iter_mut().enumerate() {
                let t = 2.0 * PI * i as f64 / RATE as f64;
                let swings = [1.7, 2.9, 4.3, 5.9, 7.6].map(|f| (f * t).sin());
                *v *= (0.35 * swings.iter().sum::<f64>() / 2.5f64.sqrt()).exp();
            }
            let path = write(&format!("ridden{seed}"), &x, RATE, LOUD.encoding);
            let (run, out) = scrub(&path, &[]);
            assert_eq!(run.status.code(), Some(3), "seed {seed}");
            advantage(&read(&out), &truth, LOUD.wander, 3)
        })
        .collect();
    println!("ridden: {leads:.2?}");
    assert!(leads.iter().all(|lead| *lead > DATABLE), "{leads:.2?}");
}
