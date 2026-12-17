#!/usr/bin/env bash
# Extract speech audio from any audio/video file as 16 kHz mono 16-bit WAV (what speech models want).
# usage:  extract_audio.sh INPUT_MEDIA [OUTPUT.wav]
# env:    NORMALIZE=1  -> add a high-pass filter, gentle compression and loudness normalisation (for quiet recordings)
set -euo pipefail

in="${1:?usage: extract_audio.sh INPUT_MEDIA [OUTPUT.wav]}"
out="${2:-${in%.*}.wav}"

command -v ffmpeg >/dev/null 2>&1 || { echo "ffmpeg not found on PATH" >&2; exit 1; }

filters=()
if [ "${NORMALIZE:-0}" = "1" ]; then
  filters=(-af "highpass=f=80,acompressor=threshold=-24dB:ratio=3:attack=20:release=250,loudnorm=I=-18:TP=-2:LRA=11")
fi

ffmpeg -v error -y -i "$in" -vn -ac 1 -ar 16000 -c:a pcm_s16le "${filters[@]}" "$out"

echo "--- loudness of $out"
ffmpeg -hide_banner -i "$out" -af volumedetect -f null - 2>&1 | grep -E "mean_volume|max_volume" || true
echo "--- duration (s): $(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$out")"
echo "$out"
