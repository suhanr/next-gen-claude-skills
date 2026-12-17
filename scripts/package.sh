#!/usr/bin/env bash
# Build one zip per skill (folder at the zip root) for Claude.ai / API upload.
#   package.sh [outdir=dist]
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="${1:-$ROOT/dist}"
command -v zip >/dev/null || { echo "error: 'zip' is required" >&2; exit 1; }
python3 "$ROOT/skills/skill-author/scripts/validate_skill.py" "$ROOT/skills" >/dev/null || {
  echo "error: validation failed; run validate_skill.py for details" >&2; exit 1; }
mkdir -p "$OUT"
cd "$ROOT/skills"
for d in */; do
  n="${d%/}"
  rm -f "${OUT:?}/${n:?}.zip"
  zip -qr "$OUT/$n.zip" "$n" -x "*/__pycache__/*" "*/.DS_Store"
  echo "built $OUT/$n.zip"
done
