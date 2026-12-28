# The mains-hum trace (ENF)

A signal inside the audio itself, not in its metadata, that can date a recording and narrow down where it was made. Stripping tags does nothing to it.

> **Do not rely on `scrub` to protect a source yet, with or without `--always`.** It is unaudited, tested mainly on synthetic audio, and its latest changes have not been reviewed by anyone but their author. It can still exit 0 on a file that can be dated. Known cases (ADR-0013):
>
> - **Plain `scrub` on music or speech over hum.** On 60 real recordings with quiet hum added, it exited 0 on 19, and 11 of those could still be dated: it replaces only the harmonics that stand out. `--always` left none of the 60 datable, but the added hum was on the first ten harmonics only, which `--always` replaces everywhere.
> - **`--always` on quiet hum above the 20th harmonic,** or from a supply more than 0.2 Hz off 50 or 60 Hz, such as a generator. It is replaced only if that hum was found. Up to the 20th harmonic, the attack that dated 5 of 10 such speech files before 2026-12-28 now dates none of 10.
> - **Quiet hum whose level is modulated,** by automatic gain control or a compressor for example, also puts the trace beside each harmonic, where nothing removes it. When the hum is loud, `scrub` notices and exits 3. When it is quiet, it mostly does not (X1).
> - **Clipped recordings** after plain `scrub`, and **recordings resampled without a filter** after either (Y5).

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
subrosa-enf check interview.wav            # 0 none found, 1 found, 2 error, 4 could not check
```

It examines every channel, and the mix of them in which hum stands out most, on both grids. If no harmonic stands out, it also follows one drifting line through all harmonics together, as someone without a grid log would. It reports the harmonics that stand out and the extracted trace's wander, in millihertz. **Exit 4 is not a pass:** it means the clip was too short, or held a steady tone that could be hum or a musical note. That wander is what a match against grid logs would use.

**3. Scrub,** if you decided to remove it.

```
subrosa-enf scrub --always interview.wav interview-clean.wav
```

- **`--always`** also replaces the first 20 harmonics of 50 and 60 Hz, hum or not. That changes the sound more than plain `scrub` does: harmonics 11 to 20 alone changed the worst third of an octave by 4 dB or more in half of the 18 files tried, 7.6 dB at most. On clear speech it adds a hiss, as harmful to understanding it as steady noise about 8 dB below the voice. Listen to the result before you publish it. It covers more than plain `scrub`, but is not enough to protect a source (see the warning at the top). **If you scrub to hide when or where a recording was made, always use it.** Leave it out only when you want less hum and the date does not matter. It is slow: about six and a half minutes and 1.3 GB of memory for ten minutes of 44.1 kHz stereo. On real recordings it exited 3 on 10 of 60 although the hum could no longer be read, so a refusal is not proof of a leak.

- Otherwise it replaces only the harmonics found carrying hum, up to the 20th. The replacement is noise as loud as the sound beside them. The noise is random, so two runs differ slightly.
- It re-checks the bytes it writes, and tries the trace it took out on them, as someone holding the grid's log would. It exits 3 if a trace remains and 4 if it could not check; in both cases treat the file as unscrubbed. Exit 0 means only that these checks found nothing.
- **After exit 3** you may scrub the original again, once, to a new name: steady hum is now and then refused by chance (in tests 6 of 40 files of 30 seconds, 3 of 80 of a minute, none of 40 of two minutes). If it exits 3 again, believe it. Repeating until it passes only hides the answer.
- Clips under 30 seconds in which hum was found always end in exit 4: they are too short to try the trace on.
- If the run is cut off, an empty output and a file ending in `.partial` can stay behind. Delete both.
- It drops every WAV chunk except `fmt ` and `data`, which removes `LIST`, `bext`, `iXML` and similar chunks.
- It never overwrites a file.

**4. Finish.** Strip any other metadata (`av-metadata.md`), then listen. Running `subrosa-enf check` on the output repeats the check `scrub` already made, with the same blind spots, so it is not independent proof.

**5. Video:** handle the picture separately. This tool reads WAV audio only. Extract the audio, scrub it, and remux; the flicker in the picture remains.

## Limits

- **Music.** Sustained notes often end in exit 4, because a note and a hum harmonic can look alike. The tool then leaves the audio alone. It is meant for speech and field recordings.
- **Digital silence.** Over a near-silent background, even a heavily attenuated hum stays trackable, because there is no noise to bury it in. The tool will keep reporting a trace, correctly. Re-record, or accept the risk.
- **Modulated hum.** Anything that makes the hum louder and quieter a few times a second copies the trace to both sides of each harmonic, outside the band that is replaced. `scrub` cannot clean such a file; it refuses it. In synthetic tests with noise at 0.01, it refused all of 20 files with hum at 0.002 or louder, but only 2 of 20 at 0.001, and 4 of those could still be dated. `check` reads the sides of harmonics 1 to 3 only, so it can call a scrubbed file clean that `scrub` refused (ADR-0013, X1).
- **Hum that wanders far.** Where the frequency moved by 0.15 Hz (rms), much more than on a large grid, 5 of 20 files kept a readable trace; `scrub` refused 5 of 20.
- **Stereo and multichannel.** Hum under louder sound that is not equally loud in every channel is found, unless it is very quiet: in synthetic tests at 0.00008, not at 0.00004. Where sound moves between the channels, plain `scrub` leaves quiet hum behind: it exited 0 on 6 files, and 5 could still be dated; after `--always` none could. Where low and high sounds are panned differently, quiet hum can be missed: 1 of 5 synthetic files. Speech with strong reverb ended in exit 4 every time (ADR-0013, X2, Y6 and C7).
- **Two sources of hum.** A loud hum hides a quiet one from another supply: mains beside a generator or inverter, or a recording that was copied in a country with the other frequency. `--always` replaces both up to the 20th harmonic if they are within 0.2 Hz of 50 or 60 Hz. Beyond either limit the quiet one stays, although the tool says that a trace is gone (ADR-0013, Z2 and Y12).
- **300 Hz and its multiples** belong to both 50 and 60 Hz. Quiet hum there can be taken for the wrong one, and its other harmonics stay: seen once in 67 synthetic files (ADR-0013, Z5).
- **Compressed originals.** Speech and noise with hum, through AAC at 24 kbit/s, could not be dated after `--always` (0 of 15 files that passed); after plain `scrub` 1 of 14 could. MP3, phone codecs and other rates were not measured.
- **Quiet hum.** "Not found" means no hum stands out. Hum below that can still date a recording for someone who holds the grid's log. `--always` covers its first 20 harmonics. Hum above them, as from buzzing equipment, stays unless that same hum is loud enough to be found and `--harmonics` is raised (ADR-0013, G10 and Z3).
- **Clipped recordings.** Clipping spreads loud hum onto more harmonics, some of them too quiet for plain `scrub` to notice. In synthetic tests 5 of 8 clipped files exited 0, and 4 of those could still be dated. Use `--always` for a clipped recording: after it they could not, up to the 20th harmonic (ADR-0013, Y5).
- **Sudden near-silence.** Where the sound drops by 40 dB or more at once, as in gated or edited recordings, `scrub --always` often exits 3, probably because it takes its own noise for hum: 6 to 12 of 24 in synthetic tests. One real recording was refused every time. Treat such a file as not scrubbed.
- **Recordings resampled without a filter.** Cheap or old equipment can halve the sample rate without filtering first. Hum above half the new rate, as from buzzing equipment, then lands between the harmonics, where neither `scrub` nor `--always` looks. In synthetic tests such files exited 0 and could still be dated, 8 of 8 (ADR-0013, Y5).
- **The edit may show.** Each hum line is replaced by a narrow band of steady noise. That is less obvious than a gap, but a close look may still reveal it, and with it the grid.
- **Supplies more than 1 Hz off nominal,** such as some generators, are not searched for.
- **Hum lasting less than about 15 seconds** in a longer recording can be missed, and in files under 16 seconds the search through all harmonics together is not made.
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
