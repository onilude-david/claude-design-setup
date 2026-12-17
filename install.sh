#!/usr/bin/env bash
# Installs this setup into Claude Code on Mac or Linux. See README.md.
#   ./install.sh                    the design pack
#   ./install.sh design motion      more than one pack
#   ./install.sh all                everything
#   ./install.sh --update design    also replace skills you already have (old copies are backed up)
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
target="${CLAUDE_TARGET:-$HOME/.claude}"
update=0; plugins=1; packs=""
for a in "$@"; do
  case "$a" in
    --update) update=1 ;;
    --skip-plugins) plugins=0 ;;
    all) for f in "$here"/packs/*.txt; do packs="$packs $(basename "$f" .txt)"; done ;;
    -*) echo "Unknown option: $a"; exit 1 ;;
    *) packs="$packs $a" ;;
  esac
done
[ -n "$packs" ] || packs="design"
backup="$target/setup-backup-$(date +%Y%m%d-%H%M%S)"
added=0; kept=0; replaced=0
put() { # source kind replace
  local to="$target/$2/$(basename "$1")"
  mkdir -p "$target/$2"
  if [ -e "$to" ] || [ -L "$to" ]; then
    if [ "$3" != 1 ] || [ -L "$to" ]; then kept=$((kept+1)); return; fi
    mkdir -p "$backup/$2"; mv "$to" "$backup/$2/"; replaced=$((replaced+1))
  else added=$((added+1)); fi
  cp -R "$1" "$to"
}
# Your own versions in my/skills win over the ones in skills/.
for d in "$here"/my/skills/*/; do [ -d "$d" ] && put "${d%/}" skills 1; done
for p in $packs; do
  list="$here/packs/$p.txt"
  [ -f "$list" ] || { echo "There is no pack called '$p'. Look in the packs folder for the names."; exit 1; }
  while IFS= read -r n || [ -n "$n" ]; do
    n="$(printf '%s' "$n" | tr -d '\r' | sed 's/^ *//;s/ *$//')"
    case "$n" in ''|\#*) continue ;; esac
    [ -d "$here/my/skills/$n" ] && continue
    [ -d "$here/skills/$n" ] || { echo "No skill called '$n' (listed in $p.txt)"; continue; }
    put "$here/skills/$n" skills "$update"
  done < "$list"
done
for a in "$here"/agents/*.md; do put "$a" agents "$update"; done
# my/*.md (brand, rules) are loaded by Claude in every chat through CLAUDE.md.
for f in "$here"/my/*.md; do
  b="$(basename "$f")"; [ "$b" = README.md ] && continue; [ -f "$f" ] || continue
  cp "$f" "$target/my-$b"; touch "$target/CLAUDE.md"
  grep -qF "@my-$b" "$target/CLAUDE.md" || printf '\n@my-%s\n' "$b" >> "$target/CLAUDE.md"
  echo "Loaded your $b"
done
if [ -f "$target/settings.json" ]; then echo "Kept your settings.json. To add the automatic design check, see CUSTOMIZE.md."
else cp "$here/settings.json" "$target/settings.json"; echo "Added settings.json (automatic design check)."; fi
[ -f "$target/skills/impeccable/scripts/impeccable" ] && chmod +x "$target/skills/impeccable/scripts/impeccable"
echo "Added $added, replaced $replaced, already there $kept."
[ "$replaced" -gt 0 ] && echo "Old copies are in $backup"
if [ "$plugins" = 1 ]; then
  if command -v claude >/dev/null 2>&1; then
    while IFS= read -r l || [ -n "$l" ]; do
      l="$(printf '%s' "$l" | tr -d '\r')"; case "$l" in ''|\#*) continue ;; esac
      echo "> claude $l"; claude $l </dev/null || true
    done < "$here/plugins.txt"
  else echo "Plugins skipped: the claude command was not found."; fi
fi
echo "Done. Restart Claude to load the skills."
