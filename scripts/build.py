#!/usr/bin/env python3
"""Rebuild every generated artifact from the skills themselves.

    python3 scripts/build.py            # everything
    python3 scripts/build.py --no-png   # skip Chromium rendering (no Node/Playwright needed)

Generates: assets/ (icons, logo, banner, social preview, skill map), README.md (from
scripts/README.template.md), docs/ (SEO site, sitemap, robots, llms.txt) and the
Claude Code plugin manifests. Requires: python3 + `pip install markdown`.
Optional for PNGs: Node + Playwright.
"""
from __future__ import annotations

import html
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import brand  # noqa: E402
import sitegen  # noqa: E402
from catalog import AUTHOR, CATEGORIES, REPO, REPO_URL, SITE_URL, SKILLS, VERSION  # noqa: E402

spec = importlib.util.spec_from_file_location("validate_skill", ROOT / "skills/skill-author/scripts/validate_skill.py")
vs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vs)


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def load_skills() -> dict:
    found = {}
    for d in sorted((ROOT / "skills").iterdir()):
        if not (d / "SKILL.md").is_file():
            continue
        fm, body = vs.parse_frontmatter((d / "SKILL.md").read_text(encoding="utf-8"))
        files = sorted(str(p.relative_to(d)) for p in d.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
        found[d.name] = (fm, body, files)
    missing = set(found) ^ set(SKILLS)
    if missing:
        sys.exit(f"catalog.py and skills/ disagree: {sorted(missing)}")
    return found


def render(html_path: Path, out: Path, w: int, h, scale: int = 2):
    subprocess.run(["node", str(ROOT / "scripts/render_png.cjs"), str(html_path), str(out), str(w), str(h), str(scale)], check=True)


def optimize_png(path: Path):
    """Shrink a rendered PNG to an 8-bit palette (about 5x smaller, visually near-identical)."""
    try:
        from PIL import Image
    except ImportError:
        return
    im = Image.open(path).convert("RGB")
    im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(path, optimize=True)


def build_assets(png: bool):
    a = ROOT / "assets"
    write(a / "logo.svg", brand.logo_svg())
    for slug in SKILLS:
        write(a / "icons" / f"{slug}.svg", brand.icon_svg(slug))
    if not png:
        return
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        n = len(SKILLS)
        for name, html, w, h in (
            ("banner", brand.banner_html(1280, 520, n), 1280, 520),
            ("social-preview", brand.banner_html(1280, 640, n, True), 1280, 640),
            ("skill-map", brand.map_html(1600), 1600, "auto"),
        ):
            (t / f"{name}.html").write_text(html, encoding="utf-8")
            scale = 2 if name != "social-preview" else 1  # social preview must be exactly 1280x640
            render(t / f"{name}.html", a / f"{name}.png", w, h, scale)
            optimize_png(a / f"{name}.png")


def skills_table() -> str:
    out = []
    for key, (label, color, meaning) in CATEGORIES.items():
        out.append(f"\n### {label}\n\n<sub>{meaning}</sub>\n")
        out.append("| | Skill | What it does | Ask Claude things like |")
        out.append("|:-:|---|---|---|")
        for slug, m in SKILLS.items():
            if m["cat"] != key:
                continue
            asks = ", ".join(f"“{k}”" for k in m["keywords"][:3])
            out.append(
                f'| <img src="assets/icons/{slug}.svg" width="44" height="44" alt="{html.escape(m["title"])} icon"> '
                f'| **[{m["title"]}](skills/{slug})**<br><sub><code>{slug}</code></sub> | {m["tagline"]} | {asks} |')
    return "\n".join(out)


def build_readme():
    tpl = (ROOT / "scripts/README.template.md").read_text(encoding="utf-8")
    text = (tpl.replace("{{COUNT}}", str(len(SKILLS))).replace("{{DOMAINS}}", str(len(CATEGORIES)))
            .replace("{{VERSION}}", VERSION).replace("{{SKILLS_TABLE}}", skills_table())
            .replace("{{REPO}}", REPO).replace("{{SITE_URL}}", SITE_URL))
    write(ROOT / "README.md", text)


def build_site(skills: dict):
    docs = ROOT / "docs"
    if docs.exists():
        shutil.rmtree(docs)
    write(docs / "index.html", sitegen.home_page(skills))
    for slug, (fm, body, files) in skills.items():
        write(docs / "skills" / slug / "index.html", sitegen.skill_page(slug, fm, body, files))
    write(docs / "404.html", sitegen.not_found())
    write(docs / "sitemap.xml", sitegen.sitemap())
    write(docs / "robots.txt", sitegen.robots())
    write(docs / "llms.txt", sitegen.llms_txt({s: v[0]["description"] for s, v in skills.items()}))
    write(docs / ".nojekyll", "")
    shutil.copytree(ROOT / "assets", docs / "assets")


def build_manifests():
    kw = ["claude", "claude-code", "claude-skills", "agent-skills", "skills", "ai-agents", "mcp", "prompt-engineering",
          "full-stack", "devops", "security", "seo"]
    desc = (f"{len(SKILLS)} production-grade Agent Skills for Claude: full-stack, AI agents, MCP servers, security, "
            "DevOps, debugging, SEO and open-source maintenance.")
    author = {"name": AUTHOR, "url": "https://github.com/suhanr"}
    plugin = {"name": "next-gen-skills", "description": desc, "version": VERSION, "author": author,
              "homepage": SITE_URL + "/", "repository": REPO_URL, "license": "MIT", "keywords": kw}
    market = {"name": "next-gen-skills", "owner": author,
              "description": "Open-source Agent Skills for Claude Code and Claude.ai.",
              "plugins": [{**plugin, "source": "./", "category": "development"}]}
    write(ROOT / ".claude-plugin/plugin.json", json.dumps(plugin, indent=2) + "\n")
    write(ROOT / ".claude-plugin/marketplace.json", json.dumps(market, indent=2) + "\n")


def main():
    png = "--no-png" not in sys.argv
    skills = load_skills()
    build_assets(png)
    build_readme()
    build_manifests()
    build_site(skills)
    print(f"built {len(skills)} skills: assets{'+png' if png else ''}, README, docs/, manifests")


if __name__ == "__main__":
    main()
