#!/usr/bin/env python3
"""Compare translation JSON files against a source locale.

    check_locales.py locales/ [--source en] [--json]

Expects locales/<code>.json (flat or nested). Reports, per locale: missing keys, extra keys,
untranslated values (identical to source), and placeholder mismatches ({name}, {{name}}, %s, %d, {0}).
Also checks ICU plural blocks have an `other` branch. Exit 1 if any problem is found.
"""
import json
import re
import sys
from pathlib import Path

PH = re.compile(r"\{\{\s*\w+\s*\}\}|\{\s*\w+\s*(?:,[^}]*)?\}|%[sdif]|%\d\$[sdif]")


def flatten(d, prefix=""):
    out = {}
    for k, v in d.items():
        key = f"{prefix}{k}"
        if isinstance(v, dict):
            out.update(flatten(v, key + "."))
        else:
            out[key] = str(v)
    return out


def placeholders(s):
    return sorted(re.sub(r"\s+", "", m) for m in PH.findall(s) if not m.startswith("{") or "," not in m) + \
        sorted(re.sub(r"\s+", "", m.split(",")[0]) + "}" for m in PH.findall(s) if m.startswith("{") and "," in m)


def check_plurals(key, s):
    probs = []
    if re.search(r"\{\s*\w+\s*,\s*plural\s*,", s) and not re.search(r"\bother\s*\{", s):
        probs.append(f"{key}: ICU plural has no 'other' branch")
    return probs


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    src = "en"
    if "--source" in argv:
        src = argv[argv.index("--source") + 1]
        args = [a for a in args if a != src]
    folder = Path(args[0])
    files = {p.stem: flatten(json.loads(p.read_text(encoding="utf-8"))) for p in sorted(folder.glob("*.json"))}
    if src not in files:
        print(f"source locale '{src}' not found in {folder}", file=sys.stderr)
        return 2
    base = files[src]
    report = {}
    bad = False
    for code, data in files.items():
        if code == src:
            continue
        probs = {"missing": sorted(set(base) - set(data)), "extra": sorted(set(data) - set(base)),
                 "untranslated": sorted(k for k in set(base) & set(data) if data[k] == base[k] and len(base[k]) > 3),
                 "placeholder_mismatch": sorted(k for k in set(base) & set(data) if placeholders(base[k]) != placeholders(data[k])),
                 "plural": [p for k, v in data.items() for p in check_plurals(k, v)]}
        report[code] = probs
        bad |= any(probs[k] for k in ("missing", "extra", "placeholder_mismatch", "plural"))
    if "--json" in argv:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"source: {src} ({len(base)} keys)")
        for code, p in report.items():
            total = sum(len(v) for v in p.values())
            print(f"\n[{code}] {'OK' if not total else str(total) + ' issue(s)'}")
            for k, items in p.items():
                for it in items:
                    print(f"  {k}: {it}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
