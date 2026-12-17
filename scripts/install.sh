#!/usr/bin/env bash
# Install skills into Claude Code.
#   install.sh [--project] [--list] [skill ...]
# Default: all skills into ~/.claude/skills. --project installs into ./.claude/skills.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="$ROOT/skills"
DEST="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
LIST=0
NAMES=()

for arg in "$@"; do
  case "$arg" in
    --project) DEST="$PWD/.claude/skills" ;;
    --list)    LIST=1 ;;
    -h|--help) sed -n '2,5p' "${BASH_SOURCE[0]}"; exit 0 ;;
    -*)        echo "unknown option: $arg" >&2; exit 2 ;;
    *)         NAMES+=("$arg") ;;
  esac
done

if [ "$LIST" = 1 ]; then
  for d in "$SRC"/*/; do basename "$d"; done
  exit 0
fi

if [ "${#NAMES[@]}" -eq 0 ]; then
  for d in "$SRC"/*/; do NAMES+=("$(basename "$d")"); done
fi

mkdir -p "$DEST"
for n in "${NAMES[@]}"; do
  if [ ! -f "$SRC/$n/SKILL.md" ]; then
    echo "error: no such skill: $n (try --list)" >&2
    exit 1
  fi
  rm -rf "${DEST:?}/${n:?}"
  cp -R "$SRC/$n" "$DEST/$n"
  find "$DEST/$n" -name '__pycache__' -type d -prune -exec rm -rf {} + 2>/dev/null || true
  echo "installed $n -> $DEST/$n"
done
echo "Done. ${#NAMES[@]} skill(s) installed. Restart Claude Code to load them."
