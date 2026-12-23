# The mains-hum trace (ENF)

A signal inside the audio itself, not in its metadata, that can date a recording and narrow down where it was made. Stripping tags does nothing to it.

> **Do not rely on `scrub` yet.** A review on 2026-12-23 found that it can exit 0 while the full trace is still in the file: with out-of-phase stereo, phone-band audio, a supply more than 0.2 Hz off nominal, or clips under 8 seconds (ADR-0013, *Independent Grill*). Until this notice is removed, treat a scrubbed file as unscrubbed.

**Composable with:**
- `av-metadata.md`: strip the container metadata too. A WAV's `bext` chunk holds the origination date and time, and `LIST/INFO` can hold a name.
- `opsec-review`: room sound, voices and background events identify places too.
- Code: `code/crates/subrosa-enf` (`subrosa-enf check` / `subrosa-enf scrub`, ADR-0013).

---

## What it is

Mains electricity is nominally 50 or 60 Hz, but the real frequency wanders slightly, second by second, as load and supply shift. The wander is the same everywhere on one synchronous grid. A microphone, preamp or camera near mains wiring, a transformer, or mains-powered lighting picks up the hum, and the wander comes along with it.

Forensic analysts call this the electrical network frequency (ENF) criterion. They extract the hum's frequency from a recording and compare it with logged grid frequency. Because the wander is effectively random, a long enough match pins down when the recording was made, shows whether it was edited (a cut shows as a jump), and indicates which grid it came from.

| Grid | Nominal |
|---|---|
| North America: separate traces for the Eastern, Western, Texas (ERCOT) and Québec interconnections | 60 Hz |
| Continental Europe (one synchronous area), Great Britain, Ireland and the Nordic area (separate traces) | 50 Hz |
| Japan: east / west | 50 / 60 Hz |

## When a recording carries it

| Situation | Risk |
|---|---|
| Mains-powered recorder, interface, laptop on charger, or camera | High |
| Battery recorder near mains wiring, a transformer, fluorescent or LED lighting, or a dimmer | Medium |
| Video under mains lighting | High: lighting flicker puts the trace into the picture, which this audio tool does not touch |
| Battery recorder outdoors, away from wiring | Low |
| Phone call or VoIP audio | Varies: the capturing end's environment decides |

## Decide before you scrub

The trace cuts both ways.

- **Keep it** if the recording may need to be proven genuine. Journalists and courts use ENF to show that a recording is authentic and unedited.
- **Remove it** if the recording could identify a source by time or place, and its authenticity will rest on other evidence.

Removing it is a one-way choice for the published copy. Keep the original under the same protection as the source, so authenticity can still be shown privately if it is ever needed.

The tool will not add a hum from a different time or place. Doing that would forge evidence of when a recording was made (ADR-0013).

## Procedure

**1. Prevent it at capture,** when the source needs protecting: battery power only, away from wall wiring, power bricks, transformers and mains lighting. No scrub is as good as never capturing the trace.

**2. Check.**

```
subrosa-enf check interview.wav            # exits 1 if a trace is found
```

It reports each harmonic's strength above the local noise and the extracted trace's wander, in millihertz. That wander is what a match against grid logs would use.

**3. Scrub,** if you decided to remove it.

```
subrosa-enf scrub interview.wav interview-clean.wav [--grid 50|60]
```

- It notches only the harmonics found carrying hum, up to the 20th, so the rest of the audio is untouched.
- It re-checks every examined harmonic at a stricter bar and exits 3 if any trace remains.
- It drops every WAV chunk except `fmt ` and `data`, which removes `LIST`, `bext`, `iXML` and similar chunks.
- It never overwrites a file.

**4. Verify.** Run `subrosa-enf check` on the output, then strip any other metadata (`av-metadata.md`), then listen.

**5. Video:** handle the picture separately. This tool reads WAV audio only. Extract the audio, scrub it, and remux; the flicker in the picture remains.

## Limits

- **Digital silence.** Over a near-silent background, even a heavily attenuated hum stays trackable, because there is no noise to bury it in. The tool will keep reporting a trace, correctly. Re-record, or accept the risk.
- **Harmonics above the 20th, or above the scanned band,** are not examined (`--harmonics` raises the limit).
- **Very short clips** (under about 10 seconds) give too few windows to measure. The scrub then notches the first three harmonics regardless.
- **WAV only** (PCM 16/24/32-bit integer, 32-bit float). Convert compressed formats first, and treat the compressed original as unscrubbed.
- **A library is not a workflow.** Container metadata, voices, room acoustics, background sounds and file timestamps can each place a recording; see the crate's `# Preconditions`.

## Sources

| Claim | Source | Grade |
|---|---|---|
| ENF is embedded in recordings via interference from nearby power lines, and via mains-lighting flicker in video; its variation in the US is on the order of 50–100 mHz | US Patent 9,363,467, *Environmental signatures for forensic analysis and alignment of media recordings* (USPTO) | primary (patent) |
| Comparing a recording's hum with a database logging grid frequency around the clock gives a date and time stamp and exposes edits | [Schneier on Security, "Detecting Edited Audio" (2012)](https://www.schneier.com/blog/archives/2012/12/detecting_edite.html), reporting forensic practice | secondary |
| Open-source ENF analysis tools exist to validate when a recording was made and detect edits | [Open ENF (npm)](https://www.npmjs.org/package/openenf) | primary (tool documentation) |
| Grid interconnections and nominal frequencies | General engineering knowledge, not re-checked in this pass | `[VERIFY]` before citing |
