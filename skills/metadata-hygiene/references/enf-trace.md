# The mains-hum trace (ENF)

A signal inside the audio itself, not in its metadata, that can date a recording and narrow down where it was made. Stripping tags does nothing to it.

> **Do not rely on `scrub` to protect a source yet, with or without `--always`.** It can exit 0 on a file that still carries the whole trace. It is unaudited and tested mainly on synthetic audio. Three known gaps (ADR-0013):
>
> - **Hum whose level is modulated,** by automatic gain control or a compressor for example, also puts the trace a few hertz either side of each harmonic. Neither `scrub` nor `scrub --always` removes it there, and the re-check does not see it (X1).
> - **Hum masked by louder sound that is not equally loud in every channel,** or in a recording of three or more channels, can go unnoticed by `check` and plain `scrub`. `--always` removes it on the first ten harmonics only (X2).
> - **Quiet hum** can still be matched against a grid log. Plain `scrub` leaves it alone, and `--always` covers the first ten harmonics only (G10).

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

**If only the words matter, publish a transcript.** It carries no audio, so it carries no hum. The words themselves can still identify someone (`opsec-review`).

## Procedure

**1. Prevent it at capture,** when the source needs protecting: battery power only, away from wall wiring, power bricks, transformers and mains lighting. No scrub is as good as never capturing the trace.

**2. Check.**

```
subrosa-enf check interview.wav            # 0 none found, 1 found, 4 could not check
```

It examines every channel, their equal mix and each channel's difference from the first, on both grids. Other combinations of the channels are not examined, and hum can hide in them (see Limits). It reports the harmonics that stand out and the extracted trace's wander, in millihertz. **Exit 4 is not a pass:** it means the clip was too short, or held a steady tone that could be hum or a musical note. That wander is what a match against grid logs would use.

**3. Scrub,** if you decided to remove it.

```
subrosa-enf scrub --always interview.wav interview-clean.wav
```

- **`--always`** also replaces the first ten harmonics of 50 and 60 Hz when no hum is found. When hum is found, it replaces narrow bands at the rest of its first 20 harmonics as well. It covers more than plain `scrub`, but is not enough to protect a source (see the warning at the top). Leave it out to alter only recordings with audible hum lines. It is slow: about four minutes and 1.6 GB of memory for ten minutes of 44.1 kHz stereo.

- Otherwise it replaces only the harmonics found carrying hum, up to the 20th. The replacement is noise as loud as the sound beside them. The noise is random, so two runs differ slightly.
- It re-checks the bytes it writes. It exits 3 if it still finds a trace and 4 if it could not check; in both cases treat the file as unscrubbed. Exit 0 means only that the same check found nothing.
- It drops every WAV chunk except `fmt ` and `data`, which removes `LIST`, `bext`, `iXML` and similar chunks.
- It never overwrites a file.

**4. Finish.** Strip any other metadata (`av-metadata.md`), then listen. Running `subrosa-enf check` on the output repeats the check `scrub` already made, with the same blind spots, so it is not independent proof.

**5. Video:** handle the picture separately. This tool reads WAV audio only. Extract the audio, scrub it, and remux; the flicker in the picture remains.

## Limits

- **Music.** Sustained notes often end in exit 4, because a note and a hum harmonic can look alike. The tool then leaves the audio alone. It is meant for speech and field recordings.
- **Digital silence.** Over a near-silent background, even a heavily attenuated hum stays trackable, because there is no noise to bury it in. The tool will keep reporting a trace, correctly. Re-record, or accept the risk.
- **Modulated hum.** Anything that makes the hum louder and quieter a few times a second copies the trace to both sides of each harmonic, outside the band that is replaced and checked. In synthetic tests with the level varying 1.5 to 8 times a second, the trace was as readable after `scrub` and `scrub --always` as before, and both exited 0 (ADR-0013, X1).
- **Stereo and multichannel.** Someone who subtracts the channels in the right proportion can uncover hum that no single channel, the equal mix or the plain difference shows. In synthetic tests `check` and plain `scrub` exited 0 on such files with the trace intact (ADR-0013, X2).
- **Quiet hum.** "Not found" means no hum stands out. Hum below that can still date a recording for someone who holds the grid's log. `--always` covers its first ten harmonics; hum above them, as from buzzing equipment, stays unless some hum is loud enough to be found (ADR-0013, G10).
- **Clipped recordings.** Clipping spreads loud hum onto more harmonics, some of them too quiet for plain `scrub` to notice. In synthetic tests 5 of 8 clipped files exited 0, and 4 of those could still be dated. Use `--always` for a clipped recording: after it they could not, up to the 20th harmonic (ADR-0013, Y5).
- **Sudden near-silence.** Where the sound drops by 40 dB or more at once, as in gated or edited recordings, `scrub --always` often exits 3, probably because it takes its own noise for hum: 6 to 12 of 24 in synthetic tests. One real recording was refused every time. Treat such a file as not scrubbed.
- **Recordings resampled without a filter.** Cheap or old equipment can halve the sample rate without filtering first. Hum above half the new rate, as from buzzing equipment, then lands between the harmonics, where neither `scrub` nor `--always` looks. In synthetic tests such files exited 0 and could still be dated, 8 of 8 (ADR-0013, Y5).
- **The edit may show.** Each hum line is replaced by a narrow band of steady noise. That is less obvious than a gap, but a close look may still reveal it, and with it the grid.
- **Supplies more than 1 Hz off nominal,** such as some generators, are not searched for.
- **Hum lasting less than about 15 seconds** in a longer recording can be missed.
- **Harmonics above the 20th** are not examined, however loud. `--harmonics` raises the limit, but never past 0.38 of the sample rate: about 3,000 Hz in an 8 kHz file. In synthetic tests hum on harmonics 34 to 60 of 60 Hz stayed and could be dated, with exit 0; with `--harmonics 66`, what lay above 3,000 Hz still did.
- **Clips under 8 seconds** cannot be measured. The scrub notches the first three harmonics of both grids and exits 4.
- **WAV only** (PCM 16/24/32-bit integer, 32-bit float). Convert compressed formats first, and treat the compressed original as unscrubbed.
- **A library is not a workflow.** Container metadata, voices, room acoustics, background sounds and file timestamps can each place a recording; see the crate's `# Preconditions`.

## Sources

| Claim | Source | Grade |
|---|---|---|
| ENF is embedded in recordings via interference from nearby power lines, and via mains-lighting flicker in video; its variation in the US is on the order of 50–100 mHz | US Patent 9,363,467, *Environmental signatures for forensic analysis and alignment of media recordings* (USPTO) | primary (patent) |
| Comparing a recording's hum with a database logging grid frequency around the clock gives a date and time stamp and exposes edits | [Schneier on Security, "Detecting Edited Audio" (2012)](https://www.schneier.com/blog/archives/2012/12/detecting_edite.html), reporting forensic practice | secondary |
| Open-source ENF analysis tools exist to validate when a recording was made and detect edits | [Open ENF (npm)](https://www.npmjs.org/package/openenf) | primary (tool documentation) |
| Grid interconnections and nominal frequencies | General engineering knowledge, not re-checked in this pass | `[VERIFY]` before citing |
