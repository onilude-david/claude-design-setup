#!/usr/bin/env bash
# snap.sh <url> <out-dir>
# Opens <url> with playwright-cli at 390x844 and 1440x900, saves a screenshot for each
# plus the console log, and prints the paths. Fails loudly if playwright-cli is missing.
set -euo pipefail
URL="${1:?usage: snap.sh <url> <out-dir>}"
OUT="${2:?usage: snap.sh <url> <out-dir>}"
command -v playwright-cli >/dev/null 2>&1 || { echo "playwright-cli is not installed (npm i -g @playwright/cli)"; exit 3; }
mkdir -p "$OUT"
playwright-cli close >/dev/null 2>&1 || true
playwright-cli open "$URL" >/dev/null
for size in "390 844 phone" "1440 900 desktop"; do
  set -- $size
  playwright-cli resize "$1" "$2" >/dev/null
  sleep 1.5
  playwright-cli screenshot --filename "$OUT/$3-$1x$2.png" >/dev/null 2>&1 \
    || playwright-cli screenshot >/dev/null
  echo "$OUT/$3-$1x$2.png"
done
playwright-cli console > "$OUT/console.log" 2>&1 || true
echo "$OUT/console.log"
playwright-cli close >/dev/null 2>&1 || true
