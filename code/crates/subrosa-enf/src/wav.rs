//! Minimal RIFF/WAVE reader and writer: PCM 16/24/32-bit integer and 32-bit float,
//! including `WAVE_FORMAT_EXTENSIBLE`. Only `fmt ` and `data` are kept; every other
//! chunk (`LIST`/`INFO`, `bext`, `iXML`, `id3 `, cue points) is reported and dropped,
//! because those chunks carry names, software and the recording date.

use std::fmt;

/// Sample encoding of a WAV file.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Encoding {
    /// Signed integer PCM with this many bits per sample (16, 24 or 32).
    Int(u16),
    /// IEEE 754 32-bit float.
    Float32,
}

/// A decoded WAV file: one `Vec<f32>` per channel, samples in [-1, 1].
#[derive(Debug, Clone, PartialEq)]
pub struct Audio {
    /// Sample rate in Hz.
    pub rate: u32,
    /// How samples were stored, so a rewrite keeps the same encoding.
    pub encoding: Encoding,
    /// De-interleaved channels.
    pub channels: Vec<Vec<f32>>,
    /// Four-character ids of chunks that were present and dropped.
    pub dropped_chunks: Vec<String>,
    /// How much shorter the sound is than the file's header says.
    pub missing_bytes: usize,
}

/// Why a file could not be read or written.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct WavError(pub String);

impl fmt::Display for WavError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(&self.0)
    }
}

impl std::error::Error for WavError {}

fn err<T>(m: &str) -> Result<T, WavError> {
    Err(WavError(m.to_string()))
}

fn u16_at(b: &[u8], i: usize) -> Result<u16, WavError> {
    b.get(i..i + 2)
        .map(|s| u16::from_le_bytes([s[0], s[1]]))
        .ok_or_else(|| WavError("truncated header".into()))
}

fn u32_at(b: &[u8], i: usize) -> Result<u32, WavError> {
    b.get(i..i + 4)
        .map(|s| u32::from_le_bytes([s[0], s[1], s[2], s[3]]))
        .ok_or_else(|| WavError("truncated header".into()))
}

/// Decode a WAV file from bytes.
pub fn decode(bytes: &[u8]) -> Result<Audio, WavError> {
    if bytes.len() < 12 || &bytes[0..4] != b"RIFF" || &bytes[8..12] != b"WAVE" {
        return err("not a RIFF/WAVE file");
    }
    let (mut fmt_chunk, mut data, mut dropped) = (None, None, Vec::new());
    let mut missing_bytes = 0;
    let mut i = 12;
    while i + 8 <= bytes.len() {
        let id = &bytes[i..i + 4];
        let size = u32_at(bytes, i + 4)? as usize;
        let start = i + 8;
        let end = start
            .checked_add(size)
            .filter(|&e| e <= bytes.len())
            .unwrap_or(bytes.len());
        match id {
            b"fmt " => fmt_chunk = Some(&bytes[start..end]),
            b"data" if data.is_some() => return err("more than one data chunk"),
            b"data" => {
                data = Some(&bytes[start..end]);
                missing_bytes = size - (end - start);
            }
            other => dropped.push(other.escape_ascii().to_string()),
        }
        i = end + (size & 1); // chunks are word-aligned
    }
    let f = fmt_chunk.ok_or_else(|| WavError("no fmt chunk".into()))?;
    let data = data.ok_or_else(|| WavError("no data chunk".into()))?;
    let mut tag = u16_at(f, 0)?;
    let nch = u16_at(f, 2)? as usize;
    let rate = u32_at(f, 4)?;
    let bits = u16_at(f, 14)?;
    if tag == 0xFFFE {
        tag = u16_at(f, 24)?; // first two bytes of the SubFormat GUID
    }
    let encoding = match (tag, bits) {
        (1, 16) | (1, 24) | (1, 32) => Encoding::Int(bits),
        (3, 32) => Encoding::Float32,
        _ => {
            return err(&format!(
                "unsupported WAV encoding (format {tag}, {bits} bits)"
            ))
        }
    };
    if nch == 0 || rate == 0 {
        return err("zero channels or zero sample rate");
    }
    let width = (bits / 8) as usize;
    let frames = data.len() / (width * nch);
    let mut channels = vec![Vec::with_capacity(frames); nch];
    for n in 0..frames {
        for (c, ch) in channels.iter_mut().enumerate() {
            let o = (n * nch + c) * width;
            let s = &data[o..o + width];
            let v = match encoding {
                Encoding::Int(16) => i16::from_le_bytes([s[0], s[1]]) as f32 / 32768.0,
                Encoding::Int(24) => {
                    (i32::from_le_bytes([0, s[0], s[1], s[2]]) >> 8) as f32 / 8_388_608.0
                }
                Encoding::Int(_) => {
                    i32::from_le_bytes([s[0], s[1], s[2], s[3]]) as f32 / 2_147_483_648.0
                }
                Encoding::Float32 => f32::from_le_bytes([s[0], s[1], s[2], s[3]]),
            };
            if !v.is_finite() {
                return err("a sample is not a finite number; filtering would spread it");
            }
            ch.push(v);
        }
    }
    Ok(Audio {
        rate,
        encoding,
        channels,
        dropped_chunks: dropped,
        missing_bytes,
    })
}

/// Encode as a WAV file with only `fmt ` and `data` chunks.
pub fn encode(a: &Audio) -> Result<Vec<u8>, WavError> {
    let nch = a.channels.len();
    if nch == 0 || a.channels.iter().any(|c| c.len() != a.channels[0].len()) {
        return err("channels missing or of unequal length");
    }
    if a.channels.iter().flatten().any(|v| !v.is_finite()) {
        return err("a sample is not a finite number; it would be written as silence");
    }
    let (tag, bits): (u16, u16) = match a.encoding {
        Encoding::Int(b) => (1, b),
        Encoding::Float32 => (3, 32),
    };
    let width = (bits / 8) as usize;
    let whole = |v: f32, full: f64| (v as f64 * full).round().clamp(-full, full - 1.0) as i32;
    let frames = a.channels[0].len();
    let data_len = frames * nch * width;
    let pad = data_len & 1;
    if 36 + data_len + pad > u32::MAX as usize {
        return err("too long for a RIFF/WAVE file");
    }
    let mut out = Vec::with_capacity(44 + data_len + pad);
    out.extend_from_slice(b"RIFF");
    out.extend_from_slice(&((36 + data_len + pad) as u32).to_le_bytes());
    out.extend_from_slice(b"WAVEfmt ");
    out.extend_from_slice(&16u32.to_le_bytes());
    out.extend_from_slice(&tag.to_le_bytes());
    out.extend_from_slice(&(nch as u16).to_le_bytes());
    out.extend_from_slice(&a.rate.to_le_bytes());
    out.extend_from_slice(&(a.rate * (nch * width) as u32).to_le_bytes());
    out.extend_from_slice(&((nch * width) as u16).to_le_bytes());
    out.extend_from_slice(&bits.to_le_bytes());
    out.extend_from_slice(b"data");
    out.extend_from_slice(&(data_len as u32).to_le_bytes());
    for n in 0..frames {
        for ch in &a.channels {
            let v = ch[n];
            match a.encoding {
                Encoding::Int(16) => {
                    out.extend_from_slice(&(whole(v, 32_768.0) as i16).to_le_bytes())
                }
                Encoding::Int(24) => {
                    out.extend_from_slice(&whole(v, 8_388_608.0).to_le_bytes()[..3])
                }
                Encoding::Int(_) => out.extend_from_slice(&whole(v, 2_147_483_648.0).to_le_bytes()),
                Encoding::Float32 => out.extend_from_slice(&v.to_le_bytes()),
            }
        }
    }
    if pad == 1 {
        out.push(0);
    }
    Ok(out)
}
