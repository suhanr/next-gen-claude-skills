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
from catalog import AUTHOR, CATEGORIES, REPO, REPO_URL, SITE_URL, SKILLS, THIRD_PARTY, VERSION  # noqa: E402

spec = importlib.util.spec_from_file_location("validate_skill", ROOT / "skills/skill-author/scripts/validate_skill.py")
vs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vs)


def tp_facts() -> dict:
    """name -> dict(version, skills, description) read from each vendored plugin on disk."""
    out = {}
    for name in THIRD_PARTY:
        d = ROOT / "third-party" / name
        if not (d / ".claude-plugin/plugin.json").is_file() or not (d / "LICENSE").is_file():
            sys.exit(f"third-party/{name} is missing plugin.json or LICENSE")
        pj = json.loads((d / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        n_skills = len([p for p in d.rglob("SKILL.md") if "node_modules" not in p.parts])
        out[name] = dict(version=pj.get("version") or "n/a", skills=n_skills, description=pj.get("description", ""))
    unknown = {p.name for p in (ROOT / "third-party").iterdir() if p.is_dir()} - set(THIRD_PARTY)
    if unknown:
        sys.exit(f"third-party/ has folders missing from catalog.THIRD_PARTY: {sorted(unknown)}")
    return out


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
            ("banner", brand.banner_html(1280, 560, n, tp=len(THIRD_PARTY)), 1280, 560),
            ("social-preview", brand.banner_html(1280, 640, n, True, tp=len(THIRD_PARTY)), 1280, 640),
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


def third_party_table(facts: dict) -> str:
    groups: dict[str, list] = {}
    for name, m in THIRD_PARTY.items():
        groups.setdefault(m["group"], []).append(name)
    rows = ["| Plugin | What it adds | Skills | License | Author |", "|---|---|:-:|:-:|---|"]
    for g, names in groups.items():
        rows.append(f"| **{g}** | | | | |")
        for n in names:
            m, f = THIRD_PARTY[n], facts[n]
            link = m.get("upstream")
            title = f"[`{n}`]({link})" if link else f"`{n}`"
            mcp = " <sup>needs connectors</sup>" if m["mcp"] else ""
            rows.append(f"| {title}{mcp} | {m['blurb']} | {f['skills']} | {m['license']} | {m['author']} |")
    return "\n".join(rows)


def build_notices(facts: dict):
    lines = ["# Third-party notices", "",
             "The `third-party/` folder redistributes the open-source plugins below **unmodified**, each with its own `LICENSE` file, "
             "so that you can get a broad skill set from one repository. They are copyrighted by their respective authors, are **not** "
             f"written by or affiliated with {AUTHOR}, and are **not** covered by this repository's MIT license: each plugin stays under "
             "the license named here. To remove one, delete its folder and its entry in `.claude-plugin/marketplace.json`.", "",
             "| Plugin | Version | License | Author | Source |", "|---|---|---|---|---|"]
    for n, m in THIRD_PARTY.items():
        src = m.get("upstream") or m.get("source", "")
        lines.append(f"| `{n}` | {facts[n]['version']} | {m['license']} | {m['author']} | {src} |")
    lines += ["", "Plugins marked *needs connectors* in the README ship a `.mcp.json` that points at external MCP services "
              "(for example a CRM, data warehouse or e-signature provider). They install and their skills load without those "
              "services, but features that read or write external data work only after you connect and authorize the service yourself.", "",
              "## Deliberately not bundled", "",
              "- **AGPL-licensed plugins** (e.g. Postiz): bundling would impose AGPL on this whole repository.",
              "- **Plugins with no license file**, or whose license could not be verified: no permission to redistribute.",
              "- **Anthropic's document skills** (docx, pdf, pptx, xlsx): source-available, not open source. "
              "Get them from Anthropic's official skills repository instead.",
              "- **Private or organization-specific plugins.**", "",
              "## Trademarks", "",
              "\"Claude\" and \"Anthropic\" are trademarks of Anthropic, PBC. This project is community-made and is not affiliated with or endorsed by Anthropic.", ""]
    write(ROOT / "THIRD_PARTY_NOTICES.md", "\n".join(lines))


def build_readme(facts: dict):
    tpl = (ROOT / "scripts/README.template.md").read_text(encoding="utf-8")
    text = (tpl.replace("{{COUNT}}", str(len(SKILLS))).replace("{{DOMAINS}}", str(len(CATEGORIES)))
            .replace("{{VERSION}}", VERSION).replace("{{SKILLS_TABLE}}", skills_table())
            .replace("{{REPO}}", REPO).replace("{{SITE_URL}}", SITE_URL)
            .replace("{{TP_COUNT}}", str(len(THIRD_PARTY)))
            .replace("{{TP_SKILLS}}", str(sum(f["skills"] for f in facts.values())))
            .replace("{{TP_TABLE}}", third_party_table(facts)))
    write(ROOT / "README.md", text)


def build_site(skills: dict, facts: dict):
    docs = ROOT / "docs"
    if docs.exists():
        shutil.rmtree(docs)
    write(docs / "index.html", sitegen.home_page(skills, facts))
    for slug, (fm, body, files) in skills.items():
        write(docs / "skills" / slug / "index.html", sitegen.skill_page(slug, fm, body, files))
    write(docs / "404.html", sitegen.not_found())
    write(docs / "sitemap.xml", sitegen.sitemap())
    write(docs / "robots.txt", sitegen.robots())
    write(docs / "llms.txt", sitegen.llms_txt())
    write(docs / ".nojekyll", "")
    shutil.copytree(ROOT / "assets", docs / "assets")


def build_manifests(facts: dict):
    kw = ["claude", "claude-code", "claude-skills", "agent-skills", "skills", "ai-agents", "mcp", "prompt-engineering",
          "full-stack", "devops", "security", "seo", "research", "data", "video", "education", "business"]
    desc = (f"{len(SKILLS)} production-grade Agent Skills for Claude: engineering, AI agents, MCP, security, DevOps, research, data, "
            "education, business, video, motion graphics, design and web.")
    author = {"name": AUTHOR, "url": "https://github.com/suhanr"}
    plugin = {"name": "next-gen-skills", "description": desc, "version": VERSION, "author": author,
              "homepage": SITE_URL + "/", "repository": REPO_URL, "license": "MIT", "keywords": kw}
    entries = [{**plugin, "source": "./", "category": "development"}]
    for n, m in THIRD_PARTY.items():
        entries.append({"name": n, "source": f"./third-party/{n}", **({"version": facts[n]["version"]} if facts[n]["version"] != "n/a" else {}),
                        "description": m["blurb"] + f" (bundled, unmodified; {m['license']}, by {m['author']})",
                        "license": m["license"], "author": {"name": m["author"]}, "category": "productivity"})
    market = {"name": "next-gen-skills", "owner": author,
              "description": f"{len(SKILLS)} original Agent Skills plus {len(THIRD_PARTY)} bundled open-source plugins for Claude Code and Claude.ai.",
              "plugins": entries}
    write(ROOT / ".claude-plugin/plugin.json", json.dumps(plugin, indent=2) + "\n")
    write(ROOT / ".claude-plugin/marketplace.json", json.dumps(market, indent=2) + "\n")


def main():
    png = "--no-png" not in sys.argv
    skills = load_skills()
    facts = tp_facts()
    build_assets(png)
    build_readme(facts)
    build_notices(facts)
    build_manifests(facts)
    build_site(skills, facts)
    print(f"built {len(skills)} skills + {len(facts)} bundled plugins: assets{'+png' if png else ''}, README, docs/, manifests")


if __name__ == "__main__":
    main()
