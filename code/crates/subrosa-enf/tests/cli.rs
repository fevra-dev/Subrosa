//! What a user of the command sees: exit codes, and whether the hum is really gone from the
//! file it wrote. The hum is measured here by a separate matched filter, not by the crate.

use std::{
    f64::consts::PI,
    fs,
    path::{Path, PathBuf},
    process::Command,
};
use subrosa_enf::wav;

const RATE: u32 = 8000;
const FOUND: i32 = 1;
const ERROR: i32 = 2;
const TRACE_REMAINS: i32 = 3;
const COULD_NOT_CHECK: i32 = 4;

struct Rng(u64);
impl Rng {
    fn uniform(&mut self) -> f64 {
        self.0 = self
            .0
            .wrapping_mul(6364136223846793005)
            .wrapping_add(1442695040888963407);
        (self.0 >> 11) as f64 / (1u64 << 53) as f64
    }
    fn noise(&mut self, secs: usize) -> Vec<f64> {
        (0..secs * RATE as usize)
            .map(|_| 0.014 * ((0..6).map(|_| self.uniform()).sum::<f64>() - 3.0))
            .collect()
    }
}

/// Offset from the centre frequency, in Hz: the part a grid log would match.
/// It does not repeat, reversed or upside down either, because a real grid does not.
fn wander(t: f64) -> f64 {
    let swings = [
        (41.0, 0.3),
        (23.0, 1.9),
        (13.7, 4.0),
        (9.1, 2.6),
        (6.3, 5.5),
    ];
    let swing = |(period, start): (f64, f64)| (2.0 * PI * t / period + start).sin();
    0.015 * swings.into_iter().map(swing).sum::<f64>()
}

fn hum(secs: usize, f0: f64, harmonics: &[usize], level: f64) -> Vec<f64> {
    let mut phase = 0.0;
    (0..secs * RATE as usize)
        .map(|i| {
            phase += 2.0 * PI * (f0 + wander(i as f64 / RATE as f64)) / RATE as f64;
            harmonics
                .iter()
                .map(|&k| level * (k as f64 * phase).sin())
                .sum()
        })
        .collect()
}

/// The gain of a level control that never rests, always above zero.
fn ride(secs: usize) -> Vec<f64> {
    let swings: Vec<f64> = (0..secs * RATE as usize)
        .map(|i| 2.0 * PI * i as f64 / RATE as f64)
        .map(|t| {
            [1.7, 2.9, 4.3, 5.9, 7.6]
                .iter()
                .map(|f| (f * t).sin())
                .sum()
        })
        .collect();
    let rms = (swings.iter().map(|v| v * v).sum::<f64>() / swings.len() as f64).sqrt();
    swings.iter().map(|v| (0.35 * v / rms).exp()).collect()
}

fn mix(a: &[f64], b: &[f64], gain: f64) -> Vec<f32> {
    a.iter()
        .zip(b)
        .map(|(x, y)| (x + gain * y) as f32)
        .collect()
}

/// Amplitude of the known hum at harmonic `k`: what is left for someone who has the grid's log.
fn hum_level(x: &[f32], f0: f64, k: usize) -> f64 {
    let (mut phase, mut re, mut im) = (0.0, 0.0, 0.0);
    for (i, &v) in x.iter().enumerate() {
        phase += 2.0 * PI * (f0 + wander(i as f64 / RATE as f64)) / RATE as f64;
        re += v as f64 * (k as f64 * phase).cos();
        im += v as f64 * (k as f64 * phase).sin();
    }
    2.0 * re.hypot(im) / x.len() as f64
}

/// Noise alone passes this about once in 6,500 tries, when compared with eight levels beside it.
const STANDS_OUT: f64 = 4.0;

/// The known hum's level over the typical level at eight frequencies just beside it.
fn stands_out(x: &[f32], f0: f64, k: usize) -> f64 {
    let beside = [-0.3, -0.25, -0.2, -0.15, 0.15, 0.2, 0.25, 0.3];
    let power: f64 = beside.iter().map(|d| hum_level(x, f0 + d, k).powi(2)).sum();
    hum_level(x, f0, k) / (power / beside.len() as f64).sqrt()
}

/// A hundredth of the hum's level, -40 dB, counts as removed.
fn removed(before: &[f32], after: &[f32], f0: f64, k: usize) -> bool {
    hum_level(after, f0, k) < 0.01 * hum_level(before, f0, k)
}

fn write(name: &str, channels: Vec<Vec<f32>>, encoding: wav::Encoding) -> PathBuf {
    let dir = PathBuf::from(env!("CARGO_TARGET_TMPDIR"));
    let path = dir.join(format!("{name}.wav"));
    let _ = fs::remove_file(dir.join(format!("{name}.out.wav")));
    let audio = wav::Audio {
        rate: RATE,
        encoding,
        channels,
        dropped_chunks: vec![],
        missing_bytes: 0,
    };
    fs::write(&path, wav::encode(&audio).unwrap()).unwrap();
    path
}

fn run(args: &[&str]) -> (i32, String) {
    let o = Command::new(env!("CARGO_BIN_EXE_subrosa-enf"))
        .args(args)
        .output()
        .unwrap();
    let text =
        String::from_utf8_lossy(&o.stdout).into_owned() + &String::from_utf8_lossy(&o.stderr);
    (o.status.code().unwrap(), text)
}

fn check(path: &Path) -> (i32, String) {
    run(&["check", path.to_str().unwrap()])
}

fn scrub(path: &Path) -> (i32, String, PathBuf) {
    let out = path.with_extension("out.wav");
    let _ = fs::remove_file(&out);
    let (code, text) = run(&["scrub", path.to_str().unwrap(), out.to_str().unwrap()]);
    (code, text, out)
}

/// The first scrub of three that passes, or the last. Now and then a check refuses a clean result by
/// chance, and every scrub fills in new noise.
fn first_pass(path: &Path, scrub: fn(&Path) -> (i32, String, PathBuf)) -> (i32, String, PathBuf) {
    let mut last = scrub(path);
    for _ in 0..2 {
        if last.0 == 0 {
            break;
        }
        last = scrub(path);
    }
    last
}

fn read(path: &Path) -> Vec<Vec<f32>> {
    wav::decode(&fs::read(path).unwrap()).unwrap().channels
}

/// `check` finds the hum, `scrub` says it is gone, and the separate tracker agrees.
fn assert_found_then_gone(name: &str, channels: Vec<Vec<f32>>, f0: f64, k: usize) {
    let before = channels[0].clone();
    let path = write(name, channels, wav::Encoding::Int(16));
    let (code, text) = check(&path);
    assert_eq!(code, FOUND, "{name}: check missed the hum\n{text}");
    let (code, text, out) = first_pass(&path, scrub);
    assert!(
        removed(&before, &read(&out)[0], f0, k),
        "{name}: scrub exited {code} but the hum is still there\n{text}"
    );
    assert_eq!(code, 0, "{name}: {text}");
}

#[test]
fn plain_mono_hum_is_found_and_removed() {
    let x = mix(&Rng(71).noise(60), &hum(60, 60.0, &[1, 2, 3], 0.02), 1.0);
    assert_found_then_gone("plain", vec![x], 60.0, 1);
}

#[test]
fn deny_out_of_phase_stereo_hiding_the_hum() {
    let h = hum(40, 60.0, &[1, 2, 3], 0.02);
    let (l, r) = (
        mix(&Rng(2).noise(40), &h, 1.0),
        mix(&Rng(3).noise(40), &h, -1.0),
    );
    assert_found_then_gone("antiphase", vec![l, r], 60.0, 1);
}

#[test]
fn deny_hum_hidden_under_content_common_to_both_channels() {
    // Loud shared content masks the hum in each channel; subtracting them reveals it.
    let shared: Vec<f64> = Rng(4).noise(40).iter().map(|v| v * 8.0).collect();
    let h = hum(40, 60.0, &[1, 2, 3], 0.001);
    let (l, r) = (mix(&shared, &h, 1.0), mix(&shared, &h, -1.0));
    let side = |c: &[Vec<f32>]| {
        c[0].iter()
            .zip(&c[1])
            .map(|(a, b)| a - b)
            .collect::<Vec<f32>>()
    };
    let path = write("shared", vec![l, r], wav::Encoding::Float32);
    assert_eq!(check(&path).0, FOUND);
    let (code, text, out) = scrub(&path);
    let c = read(&out);
    let (before, after) = (
        stands_out(&side(&read(&path)), 60.0, 1),
        stands_out(&side(&c), 60.0, 1),
    );
    assert!(before > 20.0, "the fixture must carry hum, got {before:.1}");
    assert!(
        after < STANDS_OUT,
        "hum still stands out {after:.1} times in the difference signal, exit {code}\n{text}"
    );
}

/// `gain` times the common sound at 0.05 rms, `sign` times the hum, and this channel's own noise at
/// 0.001 rms.
fn panned(common: &[f64], gain: f64, h: &[f64], sign: f64, seed: u64) -> Vec<f32> {
    let own = Rng(seed).noise(common.len() / RATE as usize);
    (0..common.len())
        .map(|i| (5.0 * gain * common[i] + sign * h[i] + 0.1 * own[i]) as f32)
        .collect()
}

/// `a` plus `gain` times `b`: what a listener can derive from two channels.
fn derived(a: &[f32], b: &[f32], gain: f32) -> Vec<f32> {
    a.iter().zip(b).map(|(a, b)| a + gain * b).collect()
}

/// `check` finds hum that shows only in the signal `mix` derives, and `scrub` leaves none there.
fn assert_hidden_hum_found_then_gone(
    name: &str,
    channels: Vec<Vec<f32>>,
    mix: impl Fn(&[Vec<f32>]) -> Vec<f32>,
) {
    let path = write(name, channels, wav::Encoding::Float32);
    let before = stands_out(&mix(&read(&path)), 50.0, 1);
    assert!(before > 20.0, "{name}: no hum in the fixture: {before:.1}");
    let (code, text) = check(&path);
    assert_eq!(code, FOUND, "{name}: check missed the hum\n{text}");
    let (code, text, out) = scrub(&path);
    let after = mix(&read(&out));
    for k in 1..=3 {
        let left = stands_out(&after, 50.0, k);
        assert!(
            left < STANDS_OUT,
            "{name}: harmonic {k} still stands out {left:.1} times, exit {code}\n{text}"
        );
    }
}

#[test]
fn deny_hum_under_unequally_panned_sound_passing() {
    let (common, h) = (Rng(30).noise(60), hum(60, 50.0, &[1, 2, 3], 0.0003));
    let left = panned(&common, 1.0, &h, 1.0, 31);
    let right = panned(&common, 0.5, &h, 1.0, 32);
    let silent = vec![0.0; left.len()];
    for (name, channels) in [
        ("panned", vec![left.clone(), right.clone()]),
        ("panned-silent", vec![left.clone(), right.clone(), silent]),
        ("panned-doubled", vec![left.clone(), right, left]),
    ] {
        assert_hidden_hum_found_then_gone(name, channels, |c| derived(&c[0], &c[1], -2.0));
    }
}

#[test]
fn deny_hum_between_the_second_and_third_channel_passing() {
    let h = hum(60, 50.0, &[1, 2, 3], 0.0003);
    let (other, common) = (Rng(33).noise(60), Rng(34).noise(60));
    let channels = vec![
        panned(&other, 1.0, &h, 0.0, 35),
        panned(&common, 1.0, &h, 1.0, 36),
        panned(&common, 1.0, &h, -1.0, 37),
    ];
    assert_hidden_hum_found_then_gone("three", channels, |c| derived(&c[1], &c[2], -1.0));
}

#[test]
fn deny_quiet_hum_on_many_harmonics_passing_check() {
    let every: Vec<usize> = (1..=20).collect();
    let x = mix(&Rng(40).noise(120), &hum(120, 50.0, &every, 0.000125), 1.0);
    let path = write("many", vec![x], wav::Encoding::Float32);
    let standing = |x: &[f32]| {
        let levels = every.iter().map(|&k| stands_out(x, 50.0, k));
        levels.filter(|level| *level > STANDS_OUT).count()
    };
    let before = standing(&read(&path)[0]);
    assert!(before >= 18, "the fixture must carry hum, got {before}");
    let (code, text) = check(&path);
    assert_eq!(code, FOUND, "{text}");
    let (code, text, out) = first_pass(&path, scrub);
    let after = standing(&read(&out)[0]);
    assert!(after <= 2, "{after} of 20 left, exit {code}\n{text}");
    assert_eq!(code, 0, "{text}");
}

#[test]
fn deny_quiet_hum_under_unequally_panned_sound_passing_check() {
    let every: Vec<usize> = (1..=20).collect();
    let (common, h) = (Rng(42).noise(120), hum(120, 50.0, &every, 0.00008));
    let left = panned(&common, 1.0, &h, 1.0, 43);
    let right = panned(&common, 0.5, &h, 1.0, 44);
    let path = write("panned-many", vec![left, right], wav::Encoding::Float32);
    let (code, text) = check(&path);
    assert_eq!(code, FOUND, "{text}");
    assert!(text.contains("all harmonics together"), "{text}");
}

#[test]
fn deny_sidebands_left_by_a_notch_passing_check() {
    let (gain, h) = (ride(120), hum(120, 50.0, &[1, 2, 3], 0.02));
    let steady = gain.iter().sum::<f64>() / gain.len() as f64;
    let noise = Rng(41).noise(120);
    let x = (0..gain.len())
        .map(|i| (gain[i] * noise[i] + (gain[i] - steady) * h[i]) as f32)
        .collect();
    let path = write("sidebands", vec![x], wav::Encoding::Float32);
    let (code, text) = check(&path);
    assert_eq!(code, FOUND, "{text}");
    assert!(text.contains("sidebands"), "{text}");
    let (code, text, out) = scrub(&path);
    assert_eq!(code, TRACE_REMAINS, "{text}");
    assert_eq!(read(&path), read(&out), "a scrub has nothing to replace");
}

const STILL_READABLE: &str = "can still be read in the result";

/// Noise and hum, both under one gain that never rests.
fn ridden(seed: u64, h: &[f64]) -> Vec<f32> {
    let noise = Rng(seed).noise(h.len() / RATE as usize);
    let gain = ride(h.len() / RATE as usize);
    (0..h.len())
        .map(|i| (gain[i] * (noise[i] + h[i])) as f32)
        .collect()
}

#[test]
fn deny_modulated_hum_passing_a_scrub() {
    for (name, level) in [("ridden-loud", 0.02), ("ridden", 0.002)] {
        let x = ridden(50, &hum(60, 50.0, &[1, 2, 3], level));
        let path = write(name, vec![x], wav::Encoding::Float32);
        for (options, (code, text, _)) in [("plain", scrub(&path)), ("always", scrub_always(&path))]
        {
            assert_eq!(code, TRACE_REMAINS, "{name}, {options}\n{text}");
            assert!(text.contains(STILL_READABLE), "{name}, {options}\n{text}");
        }
    }
}

#[test]
fn deny_modulated_hum_only_in_the_phone_band_passing_a_scrub() {
    let x = ridden(55, &hum(60, 50.0, &[6, 8, 10], 0.02));
    let path = write("ridden-phoneband", vec![x], wav::Encoding::Float32);
    let (code, text, out) = scrub(&path);
    assert_ne!(check(&out).0, FOUND, "{text}");
    assert_eq!(code, TRACE_REMAINS, "{text}");
}

#[test]
fn deny_one_modulated_supply_hiding_behind_a_clean_one() {
    let steady = hum(60, 50.0, &[1, 2, 3], 0.02);
    let x = ridden(51, &hum(60, 60.0, &[1, 2, 3], 0.02));
    let x = x.iter().zip(&steady).map(|(a, b)| a + *b as f32).collect();
    let path = write("one-ridden", vec![x], wav::Encoding::Float32);
    let (code, text, _) = scrub(&path);
    assert_eq!(code, TRACE_REMAINS, "{text}");
    assert!(text.contains(STILL_READABLE), "{text}");
}

#[test]
fn deny_a_modulated_channel_hiding_behind_a_steady_one() {
    let h = hum(60, 50.0, &[1, 2, 3], 0.02);
    let quiet: Vec<f64> = h.iter().map(|v| 0.25 * v).collect();
    let channels = vec![mix(&Rng(52).noise(60), &h, 1.0), ridden(53, &quiet)];
    let path = write("ridden-right", channels, wav::Encoding::Float32);
    let (code, text, _) = scrub(&path);
    assert_eq!(code, TRACE_REMAINS, "{text}");
    assert!(text.contains(STILL_READABLE), "{text}");
}

#[test]
fn deny_a_clip_too_short_to_judge_passing() {
    let h = hum(20, 50.0, &[1, 2, 3], 0.02);
    let steady = write(
        "short-steady",
        vec![mix(&Rng(54).noise(20), &h, 1.0)],
        wav::Encoding::Float32,
    );
    let (code, text, _) = scrub(&steady);
    assert_eq!(code, COULD_NOT_CHECK, "{text}");
    assert!(text.contains("too short to test the result"), "{text}");
    let path = write("short-ridden", vec![ridden(54, &h)], wav::Encoding::Float32);
    let (code, text, _) = scrub(&path);
    assert_ne!(code, 0, "{text}");
}

#[test]
fn steady_hum_still_passes() {
    let passed = (69..79).filter(|&seed| {
        let x = mix(&Rng(seed).noise(60), &hum(60, 50.0, &[1, 2, 3], 0.02), 1.0);
        let path = write("steady", vec![x], wav::Encoding::Float32);
        scrub(&path).0 == 0
    });
    let passed = passed.count();
    assert!(passed >= 9, "{passed} of 10");
}

#[test]
fn a_ride_without_hum_passes() {
    let noise = Rng(41).noise(120);
    let x = noise.iter().zip(ride(120)).map(|(v, g)| (v * g) as f32);
    let path = write("ride", vec![x.collect()], wav::Encoding::Float32);
    let (code, text) = check(&path);
    assert_eq!(code, 0, "{text}");
}

#[test]
fn a_silent_or_doubled_channel_changes_nothing() {
    for (hums, level, expected) in [("hum", 0.002, FOUND), ("none", 0.0, 0)] {
        let x = mix(&Rng(38).noise(60), &hum(60, 50.0, &[1, 2, 3], level), 1.0);
        let silent = vec![0.0; x.len()];
        for (name, channels) in [
            ("mono", vec![x.clone()]),
            ("silent", vec![x.clone(), silent]),
            ("doubled", vec![x.clone(), x]),
        ] {
            let path = write(&format!("{hums}-{name}"), channels, wav::Encoding::Float32);
            let (code, text) = check(&path);
            assert_eq!(code, expected, "{hums}, {name}\n{text}");
        }
    }
}

#[test]
fn deny_hum_only_in_the_phone_band_passing() {
    let x = mix(&Rng(5).noise(40), &hum(40, 60.0, &[6, 8, 10], 0.02), 1.0);
    assert_found_then_gone("phoneband", vec![x], 60.0, 6);
}

#[test]
fn deny_hum_from_an_off_frequency_supply_passing() {
    for (name, f0) in [("off50", 50.6), ("off60", 59.3)] {
        let x = mix(&Rng(6).noise(40), &hum(40, f0, &[1, 2, 3], 0.02), 1.0);
        assert_found_then_gone(name, vec![x], f0, 1);
    }
}

#[test]
fn deny_a_second_grid_left_behind() {
    let both: Vec<f64> = hum(40, 50.0, &[1, 2, 3], 0.02)
        .iter()
        .zip(hum(40, 60.0, &[1, 2, 3], 0.03))
        .map(|(a, b)| a + b)
        .collect();
    let x = mix(&Rng(7).noise(40), &both, 1.0);
    assert_found_then_gone("bothgrids", vec![x], 50.0, 1);
}

#[test]
fn deny_hum_in_part_of_a_recording_passing() {
    let mut h = hum(40, 60.0, &[1, 2, 3], 0.02);
    h.resize(120 * RATE as usize, 0.0);
    let x = mix(&Rng(8).noise(120), &h, 1.0);
    let path = write("partial", vec![x], wav::Encoding::Int(16));
    assert_eq!(check(&path).0, FOUND);
    let (code, text, out) = scrub(&path);
    let head = 40 * RATE as usize;
    for k in 1..=3 {
        assert!(
            removed(&read(&path)[0][..head], &read(&out)[0][..head], 60.0, k),
            "harmonic {k} survived, exit {code}\n{text}"
        );
    }
}

#[test]
fn deny_calling_an_unmeasurable_clip_clean() {
    let x = mix(&Rng(9).noise(6), &hum(6, 60.0, &[1, 2, 3], 0.1), 1.0);
    let path = write("short", vec![x], wav::Encoding::Int(16));
    let (code, text) = check(&path);
    assert_eq!(code, COULD_NOT_CHECK, "{text}");
    assert!(!text.contains("not found"), "{text}");
    assert_eq!(scrub(&path).0, COULD_NOT_CHECK);
}

#[test]
fn deny_a_non_finite_sample_destroying_the_audio() {
    let x = mix(&Rng(10).noise(20), &hum(20, 60.0, &[1, 2, 3], 0.02), 1.0);
    let path = write("nan", vec![x], wav::Encoding::Float32);
    // The crate refuses to write such a file, so patch one sample after the 44-byte header.
    let mut bytes = fs::read(&path).unwrap();
    bytes[44 + 4 * 5000..][..4].copy_from_slice(&f32::NAN.to_le_bytes());
    fs::write(&path, bytes).unwrap();
    assert_eq!(check(&path).0, ERROR);
    let (code, _, out) = scrub(&path);
    assert_eq!(code, ERROR);
    assert!(
        !out.exists(),
        "nothing may be written from a file that cannot be read safely"
    );
}

#[test]
fn a_recording_without_hum_passes_untouched() {
    for seed in 20..26 {
        let x: Vec<f32> = Rng(seed).noise(40).iter().map(|&v| v as f32).collect();
        let path = write(&format!("clean{seed}"), vec![x], wav::Encoding::Float32);
        let (code, text) = check(&path);
        assert_eq!(code, 0, "seed {seed}\n{text}");
        let (code, text, out) = scrub(&path);
        assert_eq!(code, 0, "seed {seed}\n{text}");
        assert_eq!(
            read(&path),
            read(&out),
            "seed {seed}: nothing to remove, so nothing may change"
        );
    }
}

#[test]
fn deny_mistaking_music_for_hum() {
    // B3 and its overtones fall on every fifth harmonic of a 49.4 Hz supply, G3 on the fourth of
    // 49 Hz, and C#5 with E5 on the 11th of 50.40 Hz and the 13th of 50.71 Hz: not one supply.
    for (name, notes) in [
        ("b3", &[246.94, 493.88, 740.82, 987.76][..]),
        ("g3", &[196.0]),
        ("chord", &[554.37, 659.26]),
    ] {
        let tone = |i: usize| {
            let t = 2.0 * PI * i as f64 / RATE as f64;
            notes.iter().map(|f| (f * t).sin()).sum::<f64>()
        };
        let tones: Vec<f64> = (0..40 * RATE as usize).map(tone).collect();
        let played = tones.iter().zip(ride(40)).map(|(v, g)| v * g);
        let played = mix(&Rng(11).noise(40), &played.collect::<Vec<_>>(), 0.02);
        let path = write(
            &format!("{name}-played"),
            vec![played],
            wav::Encoding::Float32,
        );
        let (code, text) = check(&path);
        assert_ne!(code, FOUND, "{name} with a tremolo\n{text}");
        let x = mix(&Rng(11).noise(40), &tones, 0.02);
        let path = write(name, vec![x], wav::Encoding::Float32);
        let (code, text) = check(&path);
        assert_eq!(code, COULD_NOT_CHECK, "{name}\n{text}");
        let (code, text, out) = scrub(&path);
        assert_eq!(code, COULD_NOT_CHECK, "{name}\n{text}");
        assert_eq!(read(&path), read(&out), "{name}: the music must not be cut");
    }
}

/// Mean power of `x` at the given distances either side of harmonic `k` of 60 Hz.
fn power_near(x: &[f32], k: usize, distances: &[f64]) -> f64 {
    let at = |f: f64| {
        let (s, c) = (2.0 * PI * f / RATE as f64).sin_cos();
        let (mut re, mut im, mut turn) = (0.0, 0.0, (1.0, 0.0));
        for &v in x {
            re += v as f64 * turn.0;
            im += v as f64 * turn.1;
            turn = (turn.0 * c - turn.1 * s, turn.0 * s + turn.1 * c);
        }
        re * re + im * im
    };
    let both = distances.iter().flat_map(|d| [-d, *d]);
    both.map(|d| at(60.0 * k as f64 + d)).sum::<f64>() / (2 * distances.len()) as f64
}

/// The first three harmonics of 60 Hz hold about as much sound as the band 12 Hz away.
fn assert_filled(name: &str, x: &[f32]) {
    for k in 1..=3 {
        let steps = |from: f64| {
            (0..24)
                .map(|i| from + 0.0125 * i as f64)
                .collect::<Vec<_>>()
        };
        let inside = power_near(x, k, &steps(0.0));
        let beside = power_near(x, k, &steps(12.0));
        let db = 10.0 * (inside / beside).log10();
        println!("{name}, harmonic {k}: inside the notch is {db:.1} dB against beside it");
        assert!(db.abs() < 6.0, "{name}, harmonic {k}: {db:.1} dB");
    }
}

fn scrub_always(input: &Path) -> (i32, String, PathBuf) {
    let out = input.with_extension("out.wav");
    let _ = fs::remove_file(&out);
    let run = Command::new(env!("CARGO_BIN_EXE_subrosa-enf"))
        .args(["scrub", "--always"])
        .args([input, &out])
        .output()
        .unwrap();
    let text = String::from_utf8_lossy(&run.stdout).into_owned();
    (run.status.code().unwrap(), text, out)
}

#[test]
fn deny_noise_that_stands_out_between_channels() {
    // Nearly mono, as most music is at these frequencies: left minus right is 40 dB down.
    let (common, side) = (Rng(21).noise(60), Rng(22).noise(60));
    let channels = vec![mix(&common, &side, 0.01), mix(&common, &side, -0.01)];
    let path = write("between", channels, wav::Encoding::Float32);
    let (code, text, out) = first_pass(&path, scrub_always);
    let after = read(&out);
    let with = |sign: f32| -> Vec<f32> {
        after[0]
            .iter()
            .zip(&after[1])
            .map(|(l, r)| l + sign * r)
            .collect()
    };
    assert_filled("left plus right", &with(1.0));
    assert_filled("left minus right", &with(-1.0));
    assert_eq!(code, 0, "{text}");
}

#[test]
fn deny_noise_that_stands_out_in_quiet_parts() {
    let half = 60 * RATE as usize;
    let mut x = mix(&Rng(23).noise(120), &vec![0.0; 2 * half], 0.0);
    x[half..].iter_mut().for_each(|v| *v *= 0.1);
    let path = write("quiet-part", vec![x], wav::Encoding::Float32);
    let (code, text, out) = first_pass(&path, scrub_always);
    let after = &read(&out)[0];
    // Skip the 8 s around the change, which one measuring window cannot resolve.
    assert_filled("loud part", &after[..half - 8 * RATE as usize]);
    assert_filled("quiet part", &after[half + 8 * RATE as usize..]);
    assert_eq!(code, 0, "{text}");
}

#[test]
fn deny_a_silent_gap_where_the_hum_was() {
    // A notch alone lowers hum and noise alike, so undoing it brings the hum back. Noise as loud as
    // the sound beside it leaves nothing to bring back.
    let x = mix(&Rng(12).noise(120), &hum(120, 60.0, &[1, 2, 3], 0.02), 1.0);
    let path = write("gap", vec![x], wav::Encoding::Float32);
    let (code, text, out) = first_pass(&path, scrub);
    assert_eq!(code, 0, "{text}");
    assert_filled("mono", &read(&out)[0]);
}

#[test]
fn deny_digital_silence_wiping_the_recording() {
    // A gated or edited file: 40 s of sound, then 60 s of exact zeros. The second channel is empty.
    let mut x = mix(&Rng(13).noise(40), &hum(40, 60.0, &[1, 2, 3], 0.02), 1.0);
    let sound = x.len();
    x.resize(100 * RATE as usize, 0.0);
    let silent = vec![0.0; x.len()];
    let path = write("silence", vec![x, silent], wav::Encoding::Int(16));
    let (code, text, out) = scrub(&path);
    let (before, after) = (read(&path), read(&out));
    let rms =
        |v: &[f32]| (v.iter().map(|s| (*s as f64).powi(2)).sum::<f64>() / v.len() as f64).sqrt();
    assert!(
        rms(&after[0][..sound]) > 0.008,
        "the recording was wiped: rms {}, exit {code}\n{text}",
        rms(&after[0][..sound])
    );
    assert!(
        removed(&before[0][..sound], &after[0][..sound], 60.0, 1),
        "{text}"
    );
    let gap = power_near(
        &after[0][..sound],
        1,
        &[0.0, 0.025, 0.05, 0.075, 0.1, 0.125],
    );
    let beside = power_near(&after[0][..sound], 1, &[12.0, 12.1, 12.2, 12.3, 12.4, 12.5]);
    assert!(gap > 0.1 * beside, "the notch was left unfilled\n{text}");
}

#[test]
fn always_goes_above_the_tenth_harmonic_only_where_hum_was_found() {
    for (name, level, expected) in [("high-hum", 0.02, true), ("high-none", 0.0, false)] {
        let x = mix(&Rng(25).noise(60), &hum(60, 60.0, &[1, 2, 3], level), 1.0);
        let path = write(name, vec![x], wav::Encoding::Float32);
        let (_, text, out) = scrub_always(&path);
        let (before, after) = (&read(&path)[0], &read(&out)[0]);
        let change: Vec<f32> = before.iter().zip(after).map(|(a, b)| a - b).collect();
        for k in 11..=20 {
            let share = |distances: &[f64]| {
                power_near(&change, k, distances) / power_near(before, k, distances)
            };
            let at = share(&[0.0, 0.02, 0.04, 0.06, 0.08]);
            assert_eq!(at > 0.1, expected, "{name}, harmonic {k}: {at:.4}\n{text}");
            let beside = share(&[15.0, 15.02, 15.04, 15.06, 15.08]);
            assert!(beside < 0.01, "{name}, beside {k}: {beside:.4}\n{text}");
        }
    }
}

#[test]
fn deny_narrow_bands_carrying_loud_noise_into_a_quiet_part() {
    let half = 30 * RATE as usize;
    let mut x = mix(&Rng(26).noise(60), &hum(60, 60.0, &[1, 2, 3], 0.02), 1.0);
    x[half..].iter_mut().for_each(|v| *v *= 0.01);
    let path = write("drop", vec![x], wav::Encoding::Float32);
    let (_, text, out) = scrub_always(&path);
    let second = RATE as usize;
    let quiet = &read(&out)[0][half + 3 * second..half + 7 * second];
    let level =
        |distances: &[f64]| -> f64 { (11..=20).map(|k| power_near(quiet, k, distances)).sum() };
    let db = 10.0 * (level(&[0.0, 0.1, 0.2]) / level(&[15.0, 15.25, 15.5])).log10();
    println!("in the quiet part the narrow bands are {db:.1} dB against beside them");
    assert!(db < 6.0, "{db:.1} dB\n{text}");
}

#[test]
fn deny_overwriting_an_existing_file() {
    let path = write("kept", vec![vec![0.1; 9]], wav::Encoding::Int(16));
    let out = path.with_extension("out.wav");
    fs::write(&out, "mine").unwrap();
    let (code, text) = run(&["scrub", path.to_str().unwrap(), out.to_str().unwrap()]);
    assert_eq!(code, ERROR, "{text}");
    assert_eq!(fs::read(&out).unwrap(), b"mine");
}

/// `scrub` when no file may grow beyond 50 kB, as on a full disk.
fn scrub_with_little_room(name: &str, before: &str) -> (Option<i32>, PathBuf) {
    let x = Rng(27).noise(20).iter().map(|v| *v as f32).collect();
    let path = write(name, vec![x], wav::Encoding::Int(16));
    let out = path.with_extension("out.wav");
    let partial = path.with_extension("out.wav.partial");
    let _ = fs::remove_file(&partial);
    let script = format!("{before} ulimit -f 100; exec \"$0\" \"$@\"");
    let run = Command::new("sh")
        .args(["-c", &script, env!("CARGO_BIN_EXE_subrosa-enf"), "scrub"])
        .args([&path, &out])
        .output()
        .unwrap();
    (run.status.code(), out)
}

#[test]
fn deny_a_failed_write_leaving_half_a_recording() {
    let (code, out) = scrub_with_little_room("full", "trap '' XFSZ;");
    assert_eq!(code, Some(ERROR));
    assert!(!out.exists(), "{}", fs::metadata(&out).unwrap().len());
    assert!(!out.with_extension("wav.partial").exists());
}

#[test]
fn deny_half_a_recording_under_the_output_name_when_killed() {
    let (code, out) = scrub_with_little_room("killed", "");
    assert_eq!(code, None, "the write must have been cut off");
    let written = fs::metadata(&out).map_or(0, |m| m.len());
    assert_eq!(written, 0, "half a recording must not look like a result");
    let _ = fs::remove_file(&out);
    let (code, text) = run(&[
        "scrub",
        out.with_extension("")
            .with_extension("wav")
            .to_str()
            .unwrap(),
        out.to_str().unwrap(),
    ]);
    assert_eq!(code, ERROR);
    assert!(
        text.contains(".partial"),
        "the leftover must be named\n{text}"
    );
}

#[test]
fn deny_harmonics_narrowing_the_search() {
    let x = mix(&Rng(5).noise(40), &hum(40, 60.0, &[6, 8, 10], 0.02), 1.0);
    let path = write("narrowed", vec![x], wav::Encoding::Float32);
    let (code, text) = run(&["check", path.to_str().unwrap(), "--harmonics", "4"]);
    assert_eq!(code, ERROR, "{text}");
    assert!(text.contains("20 or more"), "{text}");
    let (code, text) = run(&["check", path.to_str().unwrap(), "--harmonics", "30"]);
    assert_eq!(code, FOUND, "{text}");
}

#[test]
fn deny_a_file_named_like_an_option_passing() {
    for name in ["-h", "--help"] {
        assert_eq!(run(&["check", name]).0, ERROR, "check {name}");
        assert_eq!(run(&[name]).0, 0, "{name}");
    }
}

#[cfg(unix)]
#[test]
fn deny_opening_a_private_recording_to_others() {
    use std::os::unix::fs::PermissionsExt;
    let path = write("private", vec![vec![0.1; 9]], wav::Encoding::Int(16));
    fs::set_permissions(&path, fs::Permissions::from_mode(0o600)).unwrap();
    let mode = fs::metadata(scrub(&path).2).unwrap().permissions().mode();
    assert_eq!(mode & 0o777, 0o600);
}

#[test]
#[cfg(unix)]
fn deny_opening_a_scrubbed_file_to_more_than_the_umask_allows() {
    use std::os::unix::fs::PermissionsExt;
    let path = write("open", vec![vec![0.1; 9]], wav::Encoding::Int(16));
    for (umask, given, expected) in [("077", 0o777, 0o600), ("022", 0o777, 0o644)] {
        fs::set_permissions(&path, fs::Permissions::from_mode(given)).unwrap();
        let out = path.with_extension("out.wav");
        let _ = fs::remove_file(&out);
        let script = format!("umask {umask}; exec \"$0\" scrub \"$1\" \"$2\"");
        let run = Command::new("sh")
            .args(["-c", &script, env!("CARGO_BIN_EXE_subrosa-enf")])
            .args([&path, &out])
            .output();
        run.unwrap();
        let mode = fs::metadata(&out).unwrap().permissions().mode();
        assert_eq!(mode & 0o777, expected, "umask {umask}: {mode:o}");
    }
}

#[test]
fn deny_cutting_a_file_short_in_silence() {
    let x = Rng(28).noise(20).iter().map(|v| *v as f32).collect();
    let path = write("cut", vec![x], wav::Encoding::Int(16));
    let bytes = fs::read(&path).unwrap();
    fs::write(&path, &bytes[..bytes.len() - 4000]).unwrap();
    for (_, text) in [
        check(&path),
        run(&[
            "scrub",
            path.to_str().unwrap(),
            path.with_extension("out.wav").to_str().unwrap(),
        ]),
    ] {
        assert!(text.contains("4000 bytes of sound are missing"), "{text}");
    }
}

#[test]
fn deny_noise_that_comes_out_the_same_twice() {
    let x = mix(&Rng(29).noise(20), &hum(20, 60.0, &[1, 2, 3], 0.02), 1.0);
    let path = write("twice", vec![x], wav::Encoding::Float32);
    let (first, second) = (read(&scrub(&path).2), read(&scrub(&path).2));
    let far = |a: &[f32], b: &[f32]| -> f32 { a.iter().zip(b).map(|(a, b)| (a - b).abs()).sum() };
    assert!(far(&first[0], &second[0]) > 1.0);
}

#[test]
fn deny_cutting_off_loud_samples_in_silence() {
    let x = mix(&Rng(30).noise(20), &hum(20, 60.0, &[1, 2, 3], 0.002), 1.0);
    let x = x.iter().map(|v| (40.0 * v).clamp(-1.0, 1.0)).collect();
    let path = write("loud", vec![x], wav::Encoding::Int(16));
    let (_, text, _) = scrub(&path);
    assert!(text.contains("samples were too loud"), "{text}");
}

/// So quiet that rounding to 16 bits changes the measured numbers: they tell the file from the sound
/// before it was written.
#[test]
fn deny_judging_something_else_than_the_file_written() {
    let mut x = ridden(31, &hum(60, 50.0, &[1, 2, 3], 0.02));
    x.iter_mut().for_each(|v| *v /= 1024.0);
    let path = write("judged", vec![x], wav::Encoding::Int(16));
    let (_, text, out) = scrub(&path);
    let (_, checked) = check(&out);
    let (_, after) = text.split_once("after: ").unwrap();
    let measured: Vec<&str> = checked.lines().skip(1).collect();
    assert!(checked.contains("mHz"), "nothing to compare\n{checked}");
    for line in measured {
        assert!(after.contains(line), "{line}\nis not in\n{after}");
    }
}

fn with_chunks(name: &str, chunks: &[(&[u8; 4], &[u8])]) -> PathBuf {
    let path = write(name, vec![vec![0.0; 80]], wav::Encoding::Int(16));
    let mut bytes = fs::read(&path).unwrap()[..36].to_vec();
    for (id, content) in chunks {
        bytes.extend_from_slice(*id);
        bytes.extend_from_slice(&(content.len() as u32).to_le_bytes());
        bytes.extend_from_slice(content);
    }
    fs::write(&path, bytes).unwrap();
    path
}

#[test]
fn deny_leaving_out_a_second_stretch_of_sound() {
    let sound = [0; 320];
    let (code, text) = check(&with_chunks("one-data", &[(b"data", &sound)]));
    assert_eq!(code, COULD_NOT_CHECK, "{text}");
    let twice = with_chunks("two-data", &[(b"data", &sound), (b"data", &sound)]);
    let (code, text) = check(&twice);
    assert_eq!(code, ERROR, "{text}");
}

#[test]
fn deny_a_chunk_name_steering_the_terminal() {
    let path = with_chunks("escape", &[(b"\x1b[2J", &[]), (b"data", &[0; 320])]);
    let (_, text) = check(&path);
    assert!(text.contains(r"\x1b[2J"), "{text}");
    assert!(!text.contains('\x1b'), "{text:?}");
}
