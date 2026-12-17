#!/usr/bin/env python3
"""Local speech-to-text with faster-whisper. The audio never leaves this computer.

usage:
  python transcribe_whisper.py AUDIO [--model small] [--lang en] [--prompt "Names, Brands"] [--out DIR]

Writes AUDIO-name.txt (with [mm:ss] timestamps) and AUDIO-name.srt into --out (default: next to the audio).
Prints each segment as it is produced, so it is safe to run in the background and read the log.
Low-confidence segments are marked with (?) so they can be confirmed with the user.
"""
import argparse
import os
import sys
import time


def stamp(t: float) -> str:
    m, s = divmod(int(t), 60)
    return f"{m:02d}:{s:02d}"


def srt_stamp(t: float) -> str:
    ms = int(round((t - int(t)) * 1000))
    h, rem = divmod(int(t), 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> int:
    # Windows consoles default to cp1252 and crash on some characters (e.g. curly quotes, non-English words).
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("--model", default="small", help="tiny|base|small|medium|large-v3 (default small)")
    ap.add_argument("--lang", default=None, help="language code such as en; omit to auto-detect")
    ap.add_argument("--prompt", default=None, help="names / jargon likely to be spoken (spelling hints)")
    ap.add_argument("--out", default=None, help="output folder (default: next to the audio)")
    a = ap.parse_args()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("faster-whisper is not installed.\n"
              "Ask the user first (about 0.5 GB download, runs locally), then run:\n"
              "  python -m pip install --user faster-whisper", file=sys.stderr)
        return 2

    out_dir = a.out or os.path.dirname(os.path.abspath(a.audio))
    os.makedirs(out_dir, exist_ok=True)
    base = os.path.splitext(os.path.basename(a.audio))[0]
    txt_path = os.path.join(out_dir, base + ".txt")
    srt_path = os.path.join(out_dir, base + ".srt")

    print(f"loading model '{a.model}' (first run downloads it)...", flush=True)
    model = WhisperModel(a.model, device="cpu", compute_type="int8")

    # Feed the samples directly when the input is a 16 kHz WAV (what extract_audio.sh produces).
    # This avoids faster-whisper's own decoder, which breaks with newer PyAV releases
    # ("open() got an unexpected keyword argument 'metadata_errors'").
    audio_input = a.audio
    try:
        import soundfile as sf
        data, rate = sf.read(a.audio, dtype="float32", always_2d=False)
        if getattr(data, "ndim", 1) > 1:
            data = data.mean(axis=1)
        if rate == 16000:
            audio_input = data
        else:
            print(f"note: audio is {rate} Hz, not 16000; run extract_audio.sh first for best results", flush=True)
    except Exception as exc:  # fall back to faster-whisper's decoder
        print(f"note: could not read samples directly ({exc}); using the built-in decoder", flush=True)

    t0 = time.time()
    segments, info = model.transcribe(
        audio_input,
        language=a.lang,
        initial_prompt=a.prompt,
        vad_filter=True,
        beam_size=5,
        condition_on_previous_text=False,  # avoids repetition loops on long, noisy audio
    )
    print(f"language: {info.language} (p={info.language_probability:.2f}), duration: {info.duration:.0f}s", flush=True)

    with open(txt_path, "w", encoding="utf-8") as ftxt, open(srt_path, "w", encoding="utf-8") as fsrt:
        for i, seg in enumerate(segments, 1):
            text = seg.text.strip()
            unsure = seg.avg_logprob < -1.0 or seg.no_speech_prob > 0.6
            line = f"[{stamp(seg.start)}] {text}" + ("  (?)" if unsure else "")
            print(line, flush=True)
            ftxt.write(line + "\n")
            fsrt.write(f"{i}\n{srt_stamp(seg.start)} --> {srt_stamp(seg.end)}\n{text}\n\n")

    print(f"done in {time.time() - t0:.0f}s -> {txt_path}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
