//! `subrosa-enf check <in.wav> [--grid 50|60]`
//! `subrosa-enf scrub <in.wav> <out.wav> [--grid 50|60] [--harmonics N]`
//!
//! `check` exits 0 when no trace is found and 1 when one is. `scrub` writes the
//! filtered file, re-checks it, and exits 0 only when the trace is gone; it exits
//! 3 (and keeps the file, clearly labelled) when a trace remains. Usage errors exit 2.
//! It never overwrites an existing file and refuses to write over its input.

use std::{env, fs, path::Path, process::ExitCode};
use subrosa_enf::{analyse, mono, scrub, wav, Grid, Report, Settings};

fn usage() -> ExitCode {
    eprintln!(
        "usage:\n  subrosa-enf check <in.wav> [--grid 50|60]\n  subrosa-enf scrub <in.wav> <out.wav> [--grid 50|60] [--harmonics N]\n\n\
         Not a guarantee of anonymity: see the crate docs (Preconditions) and ADR-0013."
    );
    ExitCode::from(2)
}

fn print_report(label: &str, r: &Report, s: &Settings) {
    let hz = r.grid.nominal();
    println!(
        "{label}: grid {hz} Hz, trace {}",
        if r.detected { "FOUND" } else { "not found" }
    );
    for h in &r.harmonics {
        let mark = if h.snr_db > s.detect_db {
            "  <- above threshold"
        } else {
            ""
        };
        println!(
            "  harmonic {:>2} ({:>5.0} Hz): {:>6.1} dB{mark}",
            h.k,
            h.k as f64 * hz,
            h.snr_db
        );
    }
    if r.detected {
        println!(
            "  trace: {} points every {} s from harmonic {}, wander {:.1} mHz (what a match against grid logs would use)",
            r.track.len(),
            r.hop_s,
            r.best,
            r.wander_mhz()
        );
    }
}

fn main() -> ExitCode {
    let args: Vec<String> = env::args().skip(1).collect();
    let mut pos = Vec::new();
    let (mut grid, mut s) = (None, Settings::default());
    let mut i = 0;
    while i < args.len() {
        match args[i].as_str() {
            "--grid" => {
                grid = match args.get(i + 1).map(String::as_str) {
                    Some("50") => Some(Grid::Hz50),
                    Some("60") => Some(Grid::Hz60),
                    _ => return usage(),
                };
                i += 1;
            }
            "--harmonics" => {
                s.scrub_harmonics = match args.get(i + 1).and_then(|v| v.parse().ok()) {
                    Some(n) if n >= 1 => n,
                    _ => return usage(),
                };
                i += 1;
            }
            a if a.starts_with("--") => return usage(),
            a => pos.push(a.to_string()),
        }
        i += 1;
    }
    let read = |p: &str| -> Result<wav::Audio, String> {
        let b = fs::read(p).map_err(|e| format!("{p}: {e}"))?;
        wav::decode(&b).map_err(|e| format!("{p}: {e}"))
    };
    match (pos.first().map(String::as_str), pos.len()) {
        (Some("check"), 2) => {
            let a = match read(&pos[1]) {
                Ok(a) => a,
                Err(e) => {
                    eprintln!("error: {e}");
                    return ExitCode::from(2);
                }
            };
            let r = analyse(&mono(&a.channels), a.rate, grid, &s);
            print_report(&pos[1], &r, &s);
            if !a.dropped_chunks.is_empty() {
                println!(
                    "  metadata chunks present: {} (scrub drops them)",
                    a.dropped_chunks.join(", ")
                );
            }
            ExitCode::from(u8::from(r.detected))
        }
        (Some("scrub"), 3) => {
            let (inp, out) = (&pos[1], &pos[2]);
            // An existing output is refused, so the input (which exists) can never be overwritten.
            if Path::new(out).exists() {
                eprintln!("error: {out} exists; refusing to overwrite");
                return ExitCode::from(2);
            }
            let mut a = match read(inp) {
                Ok(a) => a,
                Err(e) => {
                    eprintln!("error: {e}");
                    return ExitCode::from(2);
                }
            };
            let before = analyse(&mono(&a.channels), a.rate, grid, &s);
            print_report("before", &before, &s);
            let g = before.grid;
            for (c, ch) in a.channels.iter_mut().enumerate() {
                let done = scrub(ch, a.rate, g, &s);
                println!(
                    "channel {}: notched harmonics {:?} of {} examined",
                    c + 1,
                    done.notched,
                    done.examined
                );
            }
            // Re-check every harmonic that was examined, at a stricter bar than `check` uses.
            let strict = Settings {
                analyse_harmonics: s.scrub_harmonics,
                detect_db: 6.0,
                ..s.clone()
            };
            let after = analyse(&mono(&a.channels), a.rate, Some(g), &strict);
            print_report("after (all harmonics, 6 dB bar)", &after, &strict);
            let bytes = match wav::encode(&a) {
                Ok(b) => b,
                Err(e) => {
                    eprintln!("error: {e}");
                    return ExitCode::from(2);
                }
            };
            if let Err(e) = fs::write(out, bytes) {
                eprintln!("error: {out}: {e}");
                return ExitCode::from(2);
            }
            if !a.dropped_chunks.is_empty() {
                println!("dropped metadata chunks: {}", a.dropped_chunks.join(", "));
            }
            println!("wrote {out}");
            if after.detected {
                eprintln!(
                    "WARNING: a trace is still detectable in {out}; do not treat it as scrubbed"
                );
                return ExitCode::from(3);
            }
            ExitCode::SUCCESS
        }
        _ => usage(),
    }
}
