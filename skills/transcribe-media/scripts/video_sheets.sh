#!/usr/bin/env bash
# Turn a video into contact sheets of evenly spaced frames, so it can be reviewed with the Read tool.
# usage:  video_sheets.sh VIDEO OUTDIR [SECONDS_BETWEEN_FRAMES=7] [COLS=4] [ROWS=2]
# Sheet N, frame K (1-based, left-to-right then top-to-bottom) is at about ((N-1)*COLS*ROWS + K-1) * SECONDS seconds.
set -euo pipefail

v="${1:?usage: video_sheets.sh VIDEO OUTDIR [SECONDS] [COLS] [ROWS]}"
d="${2:?usage: video_sheets.sh VIDEO OUTDIR [SECONDS] [COLS] [ROWS]}"
every="${3:-7}"; cols="${4:-4}"; rows="${5:-2}"

command -v ffmpeg >/dev/null 2>&1 || { echo "ffmpeg not found on PATH" >&2; exit 1; }
mkdir -p "$d"
rm -f "$d"/sheet_*.png

ffmpeg -v error -y -i "$v" \
  -vf "fps=1/${every},scale=368:-1,tile=${cols}x${rows}:padding=6:color=white" \
  "$d/sheet_%02d.png"

echo "frames every ${every}s, ${cols}x${rows} per sheet:"
ls -1 "$d"/sheet_*.png
