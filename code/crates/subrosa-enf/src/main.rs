//! `subrosa-enf check <in.wav> [--harmonics N]`
//! `subrosa-enf scrub <in.wav> <out.wav> [--always] [--harmonics N]`
//!
//! Exit codes: 0 no trace found; 1 (`check`) a trace is present; 2 usage or file error;
//! 3 (`scrub`) a trace remains in the output; 4 could not check, which is not a pass.
//! `scrub` judges the bytes it is about to write, keeps the file on 3 and 4 with a
//! warning, and never overwrites an existing file.

use std::{env, fs, io::Write, process::ExitCode};
use subrosa_enf::{
    analyse, replace_always, scrub, still_readable, wav, Evidence, Report, Settings, Verdict,
    ALWAYS_HARMONICS,
};

const USAGE: &str = "usage:
  subrosa-enf check <in.wav> [--harmonics N]
  subrosa-enf scrub <in.wav> <out.wav> [--always] [--harmonics N]

--always also replaces the first 10 harmonics of 50 and 60 Hz when no hum is found,
because hum too quiet to notice can still date a recording. If hum is found, it also
replaces narrow bands at its harmonics up to the 20th (or N). Without any, quiet hum
above the 10th stays, and so does the trace beside hum whose level is modulated.
Do not rely on scrub to protect a source yet, with or without --always.

exit codes: 0 no trace found, 1 trace found, 2 error, 3 trace remains after scrub, 4 could not check

Not a guarantee of anonymity: see the crate docs (Preconditions) and ADR-0013.";

const ERROR: u8 = 2;
const TRACE_REMAINS: u8 = 3;
const COULD_NOT_CHECK: u8 = 4;

fn print_report(label: &str, r: &Report, s: &Settings) {
    match &r.verdict {
        Verdict::Found => println!("{label}: trace FOUND, supply {:.2} Hz", r.centre_hz),
        Verdict::NotFound => println!(
            "{label}: trace not found within {} Hz of 50 or 60 Hz, up to harmonic {}\n  (hum too quiet to stand out can still date a recording: see scrub --always)",
            s.supply_hz,
            r.harmonics.len()
        ),
        Verdict::CouldNotCheck(why) => println!("{label}: COULD NOT CHECK: {why}"),
    }
    for h in r.harmonics.iter().filter(|h| h.snr_db > s.detect_db) {
        println!(
            "  harmonic {:>2} ({:>5.0} Hz): {:>5.1} dB above its neighbourhood",
            h.k,
            h.k as f64 * r.centre_hz,
            h.snr_db
        );
    }
    if let Some(evidence) = r.evidence {
        let read_from = match evidence {
            Evidence::Harmonics => format!("harmonic {}", r.best),
            Evidence::Drift => "all harmonics together, none of which stands out alone".into(),
            Evidence::Sidebands => "sidebands of the first three harmonics, left by hum whose level was changed; scrub does not remove them".into(),
        };
        println!(
            "  trace: {} points every {} s from {read_from}\n  wander {:.1} mHz (what a match against grid logs would use)",
            r.track.len(),
            r.hop_s,
            r.wander_mhz()
        );
    }
}

fn read(path: &str) -> Result<wav::Audio, String> {
    let bytes = fs::read(path).map_err(|e| format!("{path}: {e}"))?;
    wav::decode(&bytes).map_err(|e| format!("{path}: {e}"))
}

fn check(path: &str, s: &Settings) -> Result<u8, String> {
    let a = read(path)?;
    let r = analyse(&a.channels, a.rate, s);
    print_report(path, &r, s);
    if !a.dropped_chunks.is_empty() {
        println!(
            "  metadata chunks present: {} (scrub drops them)",
            a.dropped_chunks.join(", ")
        );
    }
    Ok(match r.verdict {
        Verdict::NotFound => 0,
        Verdict::Found => 1,
        Verdict::CouldNotCheck(_) => COULD_NOT_CHECK,
    })
}

fn scrub_file(input: &str, output: &str, always: bool, s: &Settings) -> Result<u8, String> {
    if fs::symlink_metadata(output).is_ok() {
        return Err(format!("{output} exists; refusing to overwrite"));
    }
    let mut a = read(input)?;
    print_report("before", &analyse(&a.channels, a.rate, s), s);
    let removed = scrub(&mut a.channels, a.rate, s).map_err(|e| e.to_string())?;
    for n in &removed {
        println!(
            "replaced harmonics {:?} of {:.2} Hz",
            n.harmonics, n.centre_hz
        );
    }
    if always {
        replace_always(&mut a.channels, a.rate, &removed, s).map_err(|e| e.to_string())?;
        println!("replaced harmonics 1 to {ALWAYS_HARMONICS} of 50 and 60 Hz, hum or not");
        if !removed.is_empty() {
            println!("replaced narrow bands at the higher harmonics of the supplies found");
        }
    }
    let bytes = wav::encode(&a).map_err(|e| e.to_string())?;
    let written = wav::decode(&bytes).map_err(|e| e.to_string())?;
    let after = analyse(&written.channels, written.rate, s);
    print_report("after", &after, s);
    let mut verdict = after.verdict;
    for n in &removed {
        let hum = format!("harmonics {:?} of {:.2} Hz", n.harmonics, n.centre_hz);
        let readable = still_readable(&written.channels, written.rate, n, s);
        match &readable {
            Verdict::Found => println!(
                "self-check: the trace removed from {hum} can still be read in the result; its level was probably being changed, or its frequency moved further than scrub reaches"
            ),
            Verdict::NotFound => println!("self-check: the trace removed from {hum} is gone"),
            Verdict::CouldNotCheck(why) => println!("self-check: {hum}: COULD NOT CHECK: {why}"),
        }
        verdict = worst(verdict, readable);
    }
    fs::File::create_new(output)
        .and_then(|mut f| f.write_all(&bytes))
        .map_err(|e| format!("{output}: {e}"))?;
    if !a.dropped_chunks.is_empty() {
        println!("dropped metadata chunks: {}", a.dropped_chunks.join(", "));
    }
    println!("wrote {output}");
    Ok(match verdict {
        Verdict::NotFound => 0,
        Verdict::Found => {
            eprintln!("WARNING: a trace is still in {output}; do not treat it as scrubbed");
            TRACE_REMAINS
        }
        Verdict::CouldNotCheck(why) => {
            eprintln!("WARNING: could not check {output} ({why}); do not treat it as scrubbed");
            COULD_NOT_CHECK
        }
    })
}

/// A trace that is there outweighs a check that could not be made, and that outweighs a pass.
fn worst(a: Verdict, b: Verdict) -> Verdict {
    match (a, b) {
        (Verdict::Found, _) | (_, Verdict::Found) => Verdict::Found,
        (Verdict::NotFound, other) | (other, _) => other,
    }
}

fn main() -> ExitCode {
    let args: Vec<String> = env::args().skip(1).collect();
    let mut args: Vec<&str> = args.iter().map(String::as_str).collect();
    let mut s = Settings::default();
    if args.iter().any(|a| matches!(*a, "--help" | "-h")) {
        println!("{USAGE}");
        return ExitCode::SUCCESS;
    }
    if let Some(i) = args.iter().position(|a| *a == "--harmonics") {
        match args.get(i + 1).and_then(|v| v.parse().ok()) {
            Some(n) if n >= 1 => s.harmonics = n,
            _ => args.clear(),
        }
        args.drain(i.min(args.len())..(i + 2).min(args.len()));
    }
    let given = args.len();
    args.retain(|a| *a != "--always");
    let always = args.len() < given;
    let result = match args[..] {
        [_, a] | [_, a, _] if a.starts_with("--") => Err(USAGE.into()),
        ["check", input] if !always => check(input, &s),
        ["scrub", input, output] => scrub_file(input, output, always, &s),
        _ => Err(USAGE.into()),
    };
    match result {
        Ok(code) => ExitCode::from(code),
        Err(e) => {
            eprintln!("error: {e}");
            ExitCode::from(ERROR)
        }
    }
}
