#!/usr/bin/env python3
"""Validate Agent Skills (SKILL.md) against the platform rules.

Usage:
    validate_skill.py PATH [PATH ...]        # skill folders, or folders containing skills
    validate_skill.py --json PATH            # machine-readable catalog output

Checks: frontmatter present, name format/length/reserved words/folder match,
description present/length/no tags, body length, broken relative links.
Exit code 1 if any error is found. Pure standard library.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TAG_RE = re.compile(r"</?[A-Za-z][^>]*>")
LINK_RE = re.compile(r"\[[^\]]*\]\(((?!https?://|mailto:|#)[^)\s]+)\)")
RESERVED = ("claude", "anthropic")
MAX_NAME, MAX_DESC, MAX_BODY_LINES = 64, 1024, 500


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Return (frontmatter dict, body). Supports `key: value` and folded/literal blocks."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return {}, text
    data: dict[str, str] = {}
    key = None
    block: list[str] = []
    style = None

    def flush():
        nonlocal key, block, style
        if key is not None and style is not None:
            joiner = " " if style == ">" else "\n"
            data[key] = joiner.join(s.strip() for s in block).strip()
        key, block, style = None, [], None

    for raw in lines[1:end]:
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", raw)
        if m and not raw.startswith((" ", "\t")):
            flush()
            k, v = m.group(1), m.group(2).strip()
            if v in (">", "|", ">-", "|-"):
                key, style = k, v[0]
            else:
                if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                    v = v[1:-1]
                data[k] = v
        elif style is not None:
            block.append(raw)
    flush()
    return data, "\n".join(lines[end + 1:])


def find_skills(paths: list[Path]) -> list[Path]:
    found: list[Path] = []
    for p in paths:
        if (p / "SKILL.md").is_file():
            found.append(p)
        elif p.is_dir():
            found.extend(sorted(d for d in p.iterdir() if (d / "SKILL.md").is_file()))
    return found


def check(skill_dir: Path) -> tuple[list[str], list[str], dict]:
    errors: list[str] = []
    warnings: list[str] = []
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text)
    if not fm:
        errors.append("missing or malformed YAML frontmatter")
        return errors, warnings, fm

    name = fm.get("name", "")
    desc = fm.get("description", "")
    if not name:
        errors.append("frontmatter: `name` is missing")
    else:
        if len(name) > MAX_NAME:
            errors.append(f"name is {len(name)} chars (max {MAX_NAME})")
        if not NAME_RE.match(name):
            errors.append("name must be lowercase letters, digits and single hyphens")
        for word in RESERVED:
            if word in name:
                errors.append(f"name contains reserved word '{word}'")
        if name != skill_dir.name:
            errors.append(f"name '{name}' does not match folder '{skill_dir.name}'")
    if not desc:
        errors.append("frontmatter: `description` is missing or empty")
    else:
        if len(desc) > MAX_DESC:
            errors.append(f"description is {len(desc)} chars (max {MAX_DESC})")
        if TAG_RE.search(desc):
            errors.append("description must not contain XML/HTML tags")
        if "use when" not in desc.lower():
            warnings.append("description has no 'Use when ...' trigger clause")
        if len(desc) < 80:
            warnings.append("description is very short; add concrete trigger phrases")

    n = len(body.splitlines())
    if n > MAX_BODY_LINES:
        warnings.append(f"SKILL.md body is {n} lines (recommended < {MAX_BODY_LINES}); move detail to references/")

    for target in sorted(set(LINK_RE.findall(body))):
        rel = target.split("#")[0]
        if rel and not (skill_dir / rel).exists():
            errors.append(f"broken relative link: {target}")
    return errors, warnings, fm


def main(argv: list[str]) -> int:
    as_json = "--json" in argv
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    skills = find_skills([Path(a).resolve() for a in args])
    if not skills:
        print("No skills found.", file=sys.stderr)
        return 2
    failed = 0
    catalog = []
    for s in skills:
        errs, warns, fm = check(s)
        catalog.append({"dir": s.name, "name": fm.get("name"), "description": fm.get("description"),
                        "errors": errs, "warnings": warns})
        if as_json:
            failed += bool(errs)
            continue
        status = "FAIL" if errs else "ok"
        failed += bool(errs)
        print(f"[{status:>4}] {s.name}")
        for e in errs:
            print(f"        error:   {e}")
        for w in warns:
            print(f"        warning: {w}")
    if as_json:
        print(json.dumps(catalog, indent=2, ensure_ascii=False))
    else:
        print(f"\n{len(skills)} skill(s) checked, {failed} failed.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
