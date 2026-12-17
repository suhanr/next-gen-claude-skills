#!/usr/bin/env bash
# Rank files by change frequency x size: where refactoring pays off first.
# Usage: hotspots.sh [since="12 months ago"] [top=20] [path=.]
set -euo pipefail
SINCE="${1:-12 months ago}"
TOP="${2:-20}"
DIR="${3:-.}"
cd "$DIR"
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || { echo "not a git repository" >&2; exit 1; }
printf "%-8s %-8s %-8s %s\n" SCORE CHANGES LINES FILE
git log --since="$SINCE" --name-only --pretty=format: --no-merges \
  | grep -v '^$' | sort | uniq -c | sort -rn \
  | while read -r count file; do
      [ -f "$file" ] || continue
      case "$file" in *.lock|*package-lock.json|*.min.js|*.svg|*.png|*.jpg|*.pdf|*.zip) continue;; esac
      lines=$(wc -l < "$file" | tr -d ' ')
      printf "%-8s %-8s %-8s %s\n" "$((count * lines))" "$count" "$lines" "$file"
    done | sort -rn | awk -v n="$TOP" 'NR <= n'
