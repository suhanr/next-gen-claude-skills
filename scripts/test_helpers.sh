#!/usr/bin/env bash
# Executes every bundled helper so we never ship code that was not run.
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
FAIL=0
ok()   { echo "  ok   $1"; }
bad()  { echo "  FAIL $1"; FAIL=1; }
check() { local name="$1"; shift; if "$@" >/dev/null 2>&1; then ok "$name"; else bad "$name"; fi; }
expect_exit() { local name="$1" code="$2"; shift 2; "$@" >/dev/null 2>&1; local got=$?; [ "$got" = "$code" ] && ok "$name" || bad "$name (exit $got, wanted $code)"; }

echo "validator"
check "validate_skill.py passes on all skills" python3 skills/skill-author/scripts/validate_skill.py skills

echo "safety hook"
HOOK=skills/coding-agent-configurator/templates/hooks/protect_files.py
expect_exit "blocks .env write"            2 bash -c "echo '{\"tool_name\":\"Write\",\"tool_input\":{\"file_path\":\"/a/.env\"}}' | python3 $HOOK"
expect_exit "blocks rm -rf /"              2 bash -c "echo '{\"tool_name\":\"Bash\",\"tool_input\":{\"command\":\"rm -rf /\"}}' | python3 $HOOK"
expect_exit "blocks git push --force"      2 bash -c "echo '{\"tool_name\":\"Bash\",\"tool_input\":{\"command\":\"git push --force origin main\"}}' | python3 $HOOK"
expect_exit "allows force-with-lease"      0 bash -c "echo '{\"tool_name\":\"Bash\",\"tool_input\":{\"command\":\"git push --force-with-lease\"}}' | python3 $HOOK"
expect_exit "allows normal edit"           0 bash -c "echo '{\"tool_name\":\"Edit\",\"tool_input\":{\"file_path\":\"src/a.ts\"}}' | python3 $HOOK"
expect_exit "ignores malformed input"      0 bash -c "echo garbage | python3 $HOOK"

echo "eval harness"
check "sample cases pass" python3 skills/prompt-context-engineer/templates/eval_harness.py skills/prompt-context-engineer/templates/cases.example.jsonl --baseline 0.9

echo "seo checker"
check "scores a generated page" python3 skills/seo-geo-specialist/scripts/seo_check.py docs/index.html

echo "hotspots"
check "runs in a git repo" bash skills/legacy-modernization-engineer/scripts/hotspots.sh "10 years ago" 3 .

echo "openapi example"
check "parses as YAML" python3 -c "import yaml;yaml.safe_load(open('skills/api-design-engineer/templates/openapi.example.yaml'))"

echo "installer and packager"
TMP="$(mktemp -d)"
check "install.sh --list"            bash scripts/install.sh --list
check "install.sh single skill"      env CLAUDE_SKILLS_DIR="$TMP/skills" bash scripts/install.sh seo-geo-specialist
[ -f "$TMP/skills/seo-geo-specialist/SKILL.md" ] && ok "installed SKILL.md exists" || bad "installed SKILL.md missing"
expect_exit "install.sh rejects unknown skill" 1 env CLAUDE_SKILLS_DIR="$TMP/skills" bash scripts/install.sh nope
if command -v zip >/dev/null; then
  check "package.sh builds zips" bash scripts/package.sh "$TMP/dist"
  [ "$(ls "$TMP"/dist/*.zip 2>/dev/null | wc -l)" -ge 26 ] && ok "one zip per skill" || bad "zip count"
else
  echo "  skip package.sh (zip not installed)"
fi
rm -rf "${TMP:?}"

echo
[ "$FAIL" = 0 ] && echo "ALL HELPER TESTS PASSED" || { echo "SOME TESTS FAILED"; exit 1; }
