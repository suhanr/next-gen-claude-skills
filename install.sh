#!/usr/bin/env bash
# Next-Gen Claude Skills: one-line installer.
#
#   curl -fsSL https://raw.githubusercontent.com/suhanr/next-gen-claude-skills/main/install.sh | bash
#
# Options (pass after `bash -s --`):
#   --core            only the original skills (skip the bundled open-source plugins)
#   --project         copy-mode only: install into ./.claude/skills instead of ~/.claude/skills
#   --copy            skip the `claude` CLI and just copy skill folders (works for Claude.ai zips, other agents)
#   --list            list what would be installed and exit
#   --dry-run         print the steps without changing anything
#   -h, --help        show this help
# Environment:
#   NGS_SOURCE        local clone to install from instead of GitHub (used for testing)
#   NGS_REF           git ref to download in copy mode (default: main)
#   CLAUDE_SKILLS_DIR copy-mode target directory (overrides --project)
set -euo pipefail

REPO="suhanr/next-gen-claude-skills"
MARKET="next-gen-skills"
REF="${NGS_REF:-main}"
MODE="auto"; SCOPE_ALL=1; PROJECT=0; DRY=0; LIST=0

say()  { printf '\033[1;38;5;209m▸\033[0m %s\n' "$*"; }
ok()   { printf '\033[1;32m✓\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m!\033[0m %s\n' "$*" >&2; }
die()  { printf '\033[1;31m✗\033[0m %s\n' "$*" >&2; exit 1; }
run()  { if [ "$DRY" = 1 ]; then printf '   $ %s\n' "$*"; else "$@"; fi; }

while [ $# -gt 0 ]; do
  case "$1" in
    --core) SCOPE_ALL=0 ;;
    --project) PROJECT=1 ;;
    --copy) MODE="copy" ;;
    --list) LIST=1 ;;
    --dry-run) DRY=1 ;;
    -h|--help) sed -n '2,16p' "$0" 2>/dev/null | sed 's/^# \{0,1\}//' || true; exit 0 ;;
    *) die "unknown option: $1 (try --help)" ;;
  esac
  shift
done

command -v python3 >/dev/null 2>&1 || die "python3 is required (used to read the plugin list)."

# --- locate the source tree (a local clone, or a fresh download) -------------
TMP=""
cleanup() { if [ -n "$TMP" ] && [ -d "$TMP" ]; then rm -rf "${TMP:?}"; fi; }
trap cleanup EXIT

fetch_source() {
  if [ -n "${NGS_SOURCE:-}" ]; then SRC="$(cd "$NGS_SOURCE" && pwd)"; return; fi
  command -v curl >/dev/null 2>&1 && command -v tar >/dev/null 2>&1 || die "curl and tar are required to download the repository."
  TMP="$(mktemp -d)"
  say "Downloading $REPO@$REF"
  curl -fsSL "https://codeload.github.com/$REPO/tar.gz/$REF" | tar -xz -C "$TMP" --strip-components=1
  SRC="$TMP"
}

plugins_json() { python3 - "$1" <<'PY'
import json, sys
m = json.load(open(sys.argv[1] + "/.claude-plugin/marketplace.json"))
print("\n".join(p["name"] for p in m["plugins"]))
PY
}

# --- list ---------------------------------------------------------------------
if [ "$LIST" = 1 ]; then
  fetch_source
  echo "Original skills:"; ls "$SRC/skills" | sed 's/^/  /'
  echo "Bundled open-source plugins:"; ls "$SRC/third-party" | sed 's/^/  /'
  exit 0
fi

# --- mode A: Claude Code plugin marketplace -----------------------------------
if [ "$MODE" = "auto" ] && command -v claude >/dev/null 2>&1 && claude plugin --help >/dev/null 2>&1; then
  SRCARG="${NGS_SOURCE:-$REPO}"
  say "Adding the $MARKET marketplace ($SRCARG)"
  if [ "$DRY" = 1 ]; then
    printf '   $ claude plugin marketplace add %s\n' "$SRCARG"
  elif ! out="$(claude plugin marketplace add "$SRCARG" 2>&1)"; then
    # Already added is fine: refresh it instead.
    case "$out" in
      *already*) claude plugin marketplace update "$MARKET" >/dev/null 2>&1 || true ;;
      *) printf '%s\n' "$out" >&2; die "could not add the marketplace (see above). Retry with --copy for a plain file copy." ;;
    esac
  fi

  # Plugin list: read it from the marketplace we just added.
  if [ "$DRY" = 1 ]; then
    fetch_source; LOC="$SRC"
  else
    LOC="$(claude plugin marketplace list --json 2>/dev/null | python3 -c '
import json, sys
for m in json.load(sys.stdin):
    if m.get("name") == "'"$MARKET"'":
        print(m.get("installLocation", "")); break')"
    [ -n "$LOC" ] && [ -f "$LOC/.claude-plugin/marketplace.json" ] || { fetch_source; LOC="$SRC"; }
  fi
  PLUGINS=(); while IFS= read -r line; do PLUGINS+=("$line"); done < <(plugins_json "$LOC")
  FAILED=()
  for p in "${PLUGINS[@]}"; do
    if [ "$SCOPE_ALL" = 0 ] && [ "$p" != "$MARKET" ]; then continue; fi
    say "Installing $p"
    if [ "$DRY" = 1 ]; then printf '   $ claude plugin install %s@%s\n' "$p" "$MARKET"
    elif ! claude plugin install "$p@$MARKET" >/dev/null 2>&1; then warn "could not install $p"; FAILED+=("$p"); fi
  done
  if [ ${#FAILED[@]} -gt 0 ]; then warn "Not installed: ${FAILED[*]}"; fi  # bash 3.2-safe: length check only
  ok "Done. Restart Claude Code, then try: \"use the deep-research-analyst skill\""
  echo "   Plugins that list connectors in their README need those services authorized before their data features work."
  exit 0
fi

# --- mode B: plain copy into a skills directory --------------------------------
[ "$MODE" = "auto" ] && warn "'claude' CLI not found: falling back to copying skill folders."
fetch_source
if [ -n "${CLAUDE_SKILLS_DIR:-}" ]; then DEST="$CLAUDE_SKILLS_DIR"
elif [ "$PROJECT" = 1 ]; then DEST="$PWD/.claude/skills"
else DEST="$HOME/.claude/skills"; fi
say "Copying skills to $DEST"
run mkdir -p "$DEST"
COUNT=0; SKIPPED=0
copy_skill() {  # $1 = skill folder
  local name; name="$(basename "$1")"
  if [ -e "$DEST/$name" ]; then SKIPPED=$((SKIPPED + 1)); warn "skip $name (already exists in $DEST)"; return; fi
  run cp -R "$1" "$DEST/$name"; COUNT=$((COUNT + 1))
}
for d in "$SRC"/skills/*/; do [ -f "$d/SKILL.md" ] && copy_skill "${d%/}"; done
if [ "$SCOPE_ALL" = 1 ]; then
  while IFS= read -r f; do
    d="$(dirname "$f")"
    case "$d" in */node_modules/*|*/tests/*|*/test/*|*/fixtures/*) continue ;; esac
    copy_skill "$d"
  done < <(find "$SRC/third-party" -path '*/skills/*/SKILL.md' -not -path '*/skills/*/*/*/SKILL.md' | sort)
  warn "Copy mode installs bundled skills without their plugin hooks/connectors. Use the 'claude' CLI mode for the full plugins."
fi
ok "Copied $COUNT skill(s) ($SKIPPED skipped). Restart Claude Code to load them."
