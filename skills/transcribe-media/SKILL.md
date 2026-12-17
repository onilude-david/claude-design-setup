---
name: transcribe-media
description: Use when the user sends a voice note, audio file (.ogg .opus .m4a .mp3 .wav) or a video (.mp4 .mov, e.g. WhatsApp screen recordings and review videos) whose spoken content or visuals matter. Extracts the audio with ffmpeg, transcribes it locally with faster-whisper (the audio never leaves the computer), and for videos also pulls frames into contact sheets so the screen can be reviewed. Covers accented / Nigerian English, phone-camera-pointed-at-a-screen recordings, and the fallbacks that do NOT work.
---

# transcribe-media

Claude cannot hear audio or watch video. This skill turns both into text and still images.

## 0. Ground rules (read first)

1. **Keep the user's audio on their computer.** Never upload it to a transcription website/API unless the user explicitly says yes to *that specific upload*. Local Whisper is the default.
2. **Ask before installing anything.** The one-time install below downloads roughly 0.5 GB (packages + model). State the size, say it runs locally, and wait for a clear yes. If the user declines, do not retry the install.
3. **Do not use the Windows built-in recognizer (`System.Speech`).** It was tested on a real review video (accented speech, phone mic, far from the speaker) and returned gibberish at 0.2-0.3 confidence. It also loops forever at end of audio. Only consider it for clean, close-mic dictation.
4. **Cheapest fallback for WhatsApp voice notes:** the user can screenshot WhatsApp's own "Transcript" under the voice note. Read the screenshots (the Read tool shows images). WhatsApp does not transcribe videos.
5. Say plainly what you could not hear. Flag low-confidence words and ask the user to confirm names, prices and numbers before acting on them.

## 1. Look at what you were given

```bash
ffprobe -v error -show_entries format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate -of default=nw=1 "FILE"
```
Note duration, whether there is an audio stream, and the video size (portrait 9:16 = phone screen recording).

## 2. Extract the audio (safe, no install needed)

```bash
bash ~/.claude/skills/transcribe-media/scripts/extract_audio.sh "FILE" "$SCRATCH/audio.wav"
```
Produces 16 kHz mono WAV and prints mean/max volume. Mean volume around -30 dB with max near -3 dB is fine. If the mean is below about -40 dB the audio is very quiet: re-run with `NORMALIZE=1` (adds a gentle compressor and normaliser) before transcribing.

## 3. Transcribe locally (faster-whisper)

One-time setup (ask first, see rule 2):
```bash
python -m pip install --user faster-whisper
```
The first run also downloads the model into the user's cache (small ~460 MB, base ~140 MB, medium ~1.5 GB).

Run (long files: start it in the background and wait for the notification):
```bash
python ~/.claude/skills/transcribe-media/scripts/transcribe_whisper.py "$SCRATCH/audio.wav" \
  --model small --prompt "Victory Ashaka, WooCommerce, Elementor, Paystack, Lagos" --out "$OUTDIR"
```
- `--model small` is the right default for accented English. Use `medium` for Nigerian Pidgin or poor audio (slower); `base` only for clean speech.
- Leave `--lang` unset to auto-detect; set `--lang en` if the speaker is clearly English.
- `--prompt` takes names, brand words and jargon that will be spoken. It improves spelling a lot.
- Output: `*.txt` with `[mm:ss]` timestamps and `*.srt`. A 3-minute clip takes a couple of minutes on a normal laptop CPU.

## 4. If the file is a video: also look at it

```bash
bash ~/.claude/skills/transcribe-media/scripts/video_sheets.sh "VIDEO" "$OUTDIR/sheets" 7 4 2
```
One frame every 7 s, 8 frames per contact sheet (4x2). Open each `sheet_NN.png` with the Read tool. To inspect a detail, crop and enlarge a frame:
```bash
ffmpeg -y -i frame.jpg -vf "crop=W:H:X:Y,scale=iw*3:-1:flags=lanczos" zoom.png
```
Use the timestamps in the transcript to match what was said to what was on screen (sheet N frame K is at about ((N-1)*8 + K-1) * 7 seconds).

## 5. Report back

- Give a short summary and a list of concrete action items, each with its timestamp.
- Quote only short phrases; do not paste the whole transcript unless asked.
- Mark anything uncertain: "heard as 'twenty one five' at 01:12, please confirm".
- Save the transcript next to the user's project (not only in scratch) so it can be reopened later.

## Known pitfalls

- **PyAV mismatch (hit on 2026-10-09):** pip installed `av` 19 with `faster-whisper` 1.2.1 and decoding failed with `open() got an unexpected keyword argument 'metadata_errors'`. `transcribe_whisper.py` now reads the 16 kHz WAV itself with `soundfile` and passes the samples to Whisper, so always run `extract_audio.sh` first and give the script the WAV, not the original video/ogg.
- **Windows console encoding (hit on 2026-10-09):** printing a non-cp1252 character crashed the run at 02:56 of a 3:23 clip. The script now forces UTF-8 on stdout/stderr; if you write your own wrapper, set `PYTHONIOENCODING=utf-8`.
- **Slow connections:** the model download dominates the first run (small is ~460 MB; it took about 20 minutes here). It is cached afterwards (`~/.cache/huggingface`), so later runs start immediately. Start the first run in the background and wait for the notification.
- `System.Speech` (Windows built-in) is useless for accented or far-field audio, see rule 3.

- ffmpeg on this machine lives in the WinGet packages folder; it is already on PATH in Git Bash.
- The Bash tool times out at 10 minutes. Anything longer must run in the background.
- Chrome extension/CDP tools return `[BLOCKED: Cookie/query string data]` if a result contains a URL with a query string. This does not affect this skill, but keep outputs free of URLs when you test pages.
- Videos filmed with a phone pointing at a laptop are blurry. Frame sampling every 7 s is enough to follow the flow; zoom on a frame if you need to read small text.
