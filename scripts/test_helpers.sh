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
  [ "$(ls "$TMP"/dist/*.zip 2>/dev/null | wc -l)" -ge 43 ] && ok "one zip per skill" || bad "zip count"
else
  echo "  skip package.sh (zip not installed)"
fi
rm -rf "${TMP:?}"

echo "new skill helpers (data, finance, accessibility, i18n, brand)"
W="$(mktemp -d)"
printf 'month,revenue\nJan,100\nFeb,140\nMar,180\n' > "$W/d.csv"
check "csv_profile.py profiles a CSV"        python3 skills/data-wrangling-profiler/scripts/csv_profile.py "$W/d.csv"
check "svg_chart.py draws a bar chart"       python3 skills/data-visualization-designer/scripts/svg_chart.py bar "$W/d.csv" "$W/bar.svg" --x month --y revenue
check "svg_chart.py output is valid XML"     python3 -c "import xml.dom.minidom as m;m.parse('$W/bar.svg')"
check "svg_chart.py draws a line chart"      python3 skills/data-visualization-designer/scripts/svg_chart.py line "$W/d.csv" "$W/line.svg" --x month --y revenue
expect_exit "contrast.py passes #000/#fff"   0 python3 skills/web-accessibility-auditor/scripts/contrast.py "#000000" "#ffffff"
expect_exit "contrast.py fails #777/#fff"    1 python3 skills/web-accessibility-auditor/scripts/contrast.py "#777777" "#ffffff"
check "palette.py makes a CSS scale"         python3 skills/brand-identity-designer/scripts/palette.py "#F2775A" --css
check "unit_economics.py computes LTV"       python3 skills/startup-finance-modeler/scripts/unit_economics.py --arpa 50 --gross-margin 0.8 --monthly-churn 0.03 --cac 400
mkdir -p "$W/loc"
echo '{"hi":"Hello {name}","n":"{count, plural, one {# item} other {# items}}"}' > "$W/loc/en.json"
echo '{"hi":"Hallo {name}","n":"{count, plural, one {# Ding} other {# Dinge}}"}' > "$W/loc/de.json"
expect_exit "check_locales.py accepts matching locales" 0 python3 skills/localization-i18n-engineer/scripts/check_locales.py "$W/loc"
echo '{"hi":"Hallo"}' > "$W/loc/de.json"
expect_exit "check_locales.py flags a missing key"     1 python3 skills/localization-i18n-engineer/scripts/check_locales.py "$W/loc"

echo "media helpers (ffmpeg, Playwright)"
if command -v ffmpeg >/dev/null; then
  ffmpeg -v error -y -f lavfi -i testsrc=duration=3:size=320x240:rate=24 -f lavfi -i sine=frequency=440:duration=3 -shortest -pix_fmt yuv420p "$W/in.mp4"
  VT=skills/video-editing-ffmpeg/scripts/vidtool.sh
  check "vidtool.sh info"       bash $VT info "$W/in.mp4"
  check "vidtool.sh trim"       bash $VT trim "$W/in.mp4" 0 1 "$W/trim.mp4"
  check "vidtool.sh vertical"   bash $VT vertical "$W/in.mp4" "$W/v.mp4"
  [ "$(ffprobe -v error -select_streams v:0 -show_entries stream=height -of csv=p=0 "$W/v.mp4" 2>/dev/null)" = "1920" ] && ok "vertical output is 1920 high" || bad "vertical output height"
  check "vidtool.sh compress"   bash $VT compress "$W/in.mp4" "$W/c.mp4"
  check "vidtool.sh normalize"  bash $VT normalize "$W/in.mp4" "$W/n.mp4"
  check "vidtool.sh gif"        bash $VT gif "$W/in.mp4" "$W/o.gif"
  check "vidtool.sh concat"     bash $VT concat "$W/cc.mp4" "$W/trim.mp4" "$W/trim.mp4"
else
  echo "  skip vidtool.sh (ffmpeg not installed)"
fi
if command -v node >/dev/null && node -e "require('playwright')" 2>/dev/null; then
  check "svg_to_png.cjs renders a PNG" bash -c "node skills/svg-graphics-designer/scripts/svg_to_png.cjs assets/logo.svg $W/logo.png 256 && [ -s $W/logo.png ]"
  if command -v ffmpeg >/dev/null; then
    check "render_video.cjs renders MP4" bash -c "node skills/motion-graphics-video-coder/scripts/render_video.cjs skills/motion-graphics-video-coder/templates/title-card.html $W/t.mp4 --fps 12 --duration 1 --width 640 --height 360 && [ -s $W/t.mp4 ]"
  fi
else
  echo "  skip Playwright helpers (node/playwright not installed)"
fi
rm -rf "${W:?}"

echo "one-line installer (root install.sh)"
TMP2="$(mktemp -d)"
check "install.sh --list"                    env NGS_SOURCE="$ROOT" bash install.sh --list
check "install.sh --copy --core copies all"  env NGS_SOURCE="$ROOT" HOME="$TMP2" bash install.sh --copy --core
[ "$(ls "$TMP2/.claude/skills" | wc -l)" -ge 43 ] && ok "43+ skill folders copied" || bad "copy-mode skill count"
expect_exit "install.sh rejects unknown flag" 1 bash install.sh --nope
rm -rf "${TMP2:?}"

echo "marketplace manifest"
check "every marketplace plugin source exists" python3 - <<'PY'
import json, os
m = json.load(open(".claude-plugin/marketplace.json"))
for p in m["plugins"]:
    d = p["source"]
    assert os.path.isdir(d), d
    assert os.path.isfile(os.path.join(d, ".claude-plugin/plugin.json")), d
    if d.startswith("./third-party/"):
        assert os.path.isfile(os.path.join(d, "LICENSE")), d
PY

echo
[ "$FAIL" = 0 ] && echo "ALL HELPER TESTS PASSED" || { echo "SOME TESTS FAILED"; exit 1; }
