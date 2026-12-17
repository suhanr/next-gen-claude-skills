"""Static, SEO-optimised documentation site generator (no JS framework, system fonts, <30 KB CSS+JS)."""
from __future__ import annotations

import html
import json
import re
from datetime import date

import markdown

from catalog import AUTHOR, AUTHOR_URL, CATEGORIES, REPO, REPO_URL, SITE_URL, SKILLS, THIRD_PARTY, VERSION

e = html.escape

CSS = """
:root{--bg:#0f0e0c;--bg2:#171512;--card:#1b1916;--line:rgba(255,255,255,.1);--fg:#f4efe6;--mut:#aaa196;--coral:#f2775a;--max:1120px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.65 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;-webkit-font-smoothing:antialiased}
a{color:#ffb199;text-decoration:none}a:hover{text-decoration:underline}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:#fff;color:#000;padding:8px 12px;border-radius:8px;z-index:9}
:focus-visible{outline:3px solid #ffb199;outline-offset:3px;border-radius:6px}
.wrap{max-width:var(--max);margin:0 auto;padding:0 24px}
header.nav{position:sticky;top:0;z-index:5;background:rgba(15,14,12,.82);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.nav .wrap{display:flex;align-items:center;gap:22px;height:64px}
.brand{display:flex;align-items:center;gap:10px;font-weight:800;color:var(--fg);letter-spacing:-.02em}.brand img{width:30px;height:30px}
.nav nav{margin-left:auto;display:flex;gap:20px;align-items:center;font-size:15px}.nav nav a{color:#d8d1c5}
.btn{display:inline-flex;align-items:center;gap:8px;padding:11px 18px;border-radius:12px;font-weight:700;border:1px solid var(--line);color:var(--fg);background:rgba(255,255,255,.05);cursor:pointer;font-size:15px}
.btn:hover{text-decoration:none;background:rgba(255,255,255,.09)}
.btn.primary{background:linear-gradient(135deg,#ff9f7e,#e2512a);color:#1a0f0a;border:0}
.hero{position:relative;padding:84px 0 56px;overflow:hidden}
.hero:before{content:"";position:absolute;inset:-20% -10% auto;height:520px;background:radial-gradient(600px 300px at 15% 20%,rgba(242,119,90,.35),transparent 70%),radial-gradient(520px 300px at 85% 10%,rgba(167,139,250,.25),transparent 70%);pointer-events:none}
.hero .wrap{position:relative}
.eyebrow{font-size:13px;letter-spacing:.18em;text-transform:uppercase;color:var(--coral);font-weight:800}
h1{font-size:clamp(38px,6.2vw,72px);line-height:1.02;letter-spacing:-.035em;margin:14px 0 18px;font-weight:800}
h1 em{font-style:normal;background:linear-gradient(90deg,#ff9f7e,#f2775a 45%,#c4a8ff);-webkit-background-clip:text;background-clip:text;color:transparent}
.lede{font-size:clamp(18px,2.2vw,22px);color:#d3ccc0;max-width:760px}
.cta{display:flex;gap:12px;flex-wrap:wrap;margin:28px 0 8px}
.install{display:flex;align-items:center;gap:12px;background:#12100e;border:1px solid var(--line);border-radius:14px;padding:12px 14px;max-width:820px;margin-top:22px;font-family:JetBrains Mono,ui-monospace,SFMono-Regular,Menlo,monospace;font-size:14.5px;overflow:auto}
.install code{flex:1;white-space:normal;word-break:break-all;color:#ffd9cc;background:none!important;padding:0!important;line-height:1.5}
.art{position:absolute;right:24px;top:30px;display:grid;grid-template-columns:repeat(4,76px);gap:14px;transform:rotate(6deg);opacity:.95}
.art img{width:76px;height:76px;filter:drop-shadow(0 12px 22px rgba(0,0,0,.5));animation:fl 6s ease-in-out infinite}
.art img:nth-child(even){animation-delay:-3s}@keyframes fl{50%{transform:translateY(-8px)}}
@media(max-width:1399px){.art{display:none}}.install button{flex:none}
.stats{display:flex;gap:34px;flex-wrap:wrap;margin-top:38px}.stats b{display:block;font-size:30px;letter-spacing:-.02em}.stats span{color:var(--mut);font-size:14px}
section.block{padding:56px 0;border-top:1px solid var(--line)}
h2{font-size:clamp(26px,3.6vw,38px);letter-spacing:-.025em;margin:0 0 10px;line-height:1.15}
.sub{color:var(--mut);max-width:720px;margin:0 0 28px}
.map{width:100%;height:auto;border-radius:18px;border:1px solid var(--line)}
.filters{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 20px;align-items:center}
.pill{padding:7px 14px;border-radius:99px;border:1px solid var(--line);background:transparent;color:#ddd5c9;font-size:14px;font-weight:600;cursor:pointer}
.pill[aria-pressed=true]{background:var(--fg);color:#111;border-color:var(--fg)}
.search{margin-left:auto;background:#12100e;border:1px solid var(--line);border-radius:12px;color:var(--fg);padding:9px 14px;min-width:220px;font:inherit;font-size:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:16px}
.card{display:flex;gap:14px;padding:18px;border-radius:18px;background:var(--card);border:1px solid var(--line);color:var(--fg);transition:transform .15s,border-color .15s}
.card:hover{text-decoration:none;transform:translateY(-2px);border-color:var(--c,#fff)}
.card img{width:52px;height:52px;flex:none}.card h3{margin:0 0 4px;font-size:17px;letter-spacing:-.01em;line-height:1.25}
.card p{margin:0;color:var(--mut);font-size:14.5px;line-height:1.5}.card small{display:block;margin-top:8px;color:var(--c);font-weight:700;font-size:12px;letter-spacing:.06em;text-transform:uppercase}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;counter-reset:s}
.step{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}.step:before{counter-increment:s;content:counter(s);display:grid;place-items:center;width:34px;height:34px;border-radius:10px;background:var(--coral);color:#1a0f0a;font-weight:800;margin-bottom:12px}
.step h3{margin:0 0 6px}.step p{margin:0;color:var(--mut)}
pre{background:#12100e;border:1px solid var(--line);border-radius:14px;padding:16px;overflow:auto;font:13.5px/1.55 JetBrains Mono,ui-monospace,Menlo,monospace}
code{font-family:JetBrains Mono,ui-monospace,Menlo,monospace;font-size:.92em}:not(pre)>code{background:rgba(255,255,255,.08);padding:2px 6px;border-radius:6px}
details{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 20px;margin-bottom:10px}summary{cursor:pointer;font-weight:700}details p{color:#cfc8bc;margin:10px 0 0}
footer{padding:40px 0;border-top:1px solid var(--line);color:var(--mut);font-size:14px}footer .wrap{display:flex;gap:24px;flex-wrap:wrap;justify-content:space-between}
.crumbs{font-size:14px;color:var(--mut);padding:26px 0 0}.crumbs a{color:var(--mut)}
.skillhead{display:flex;gap:22px;align-items:center;padding:20px 0 6px}.skillhead img{width:84px;height:84px;flex:none}
.tag{display:inline-block;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:4px 10px;border-radius:99px;border:1px solid var(--c);color:var(--c)}
.cols{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:40px;padding:28px 0 56px}
.doc h2{margin-top:34px;padding-top:6px;font-size:26px}.doc h3{margin-top:24px}.doc table{border-collapse:collapse;width:100%;display:block;overflow:auto}
.doc th,.doc td{border:1px solid var(--line);padding:8px 12px;text-align:left;vertical-align:top;font-size:14.5px}.doc th{background:#1b1916}
.doc blockquote{margin:16px 0;padding:6px 18px;border-left:4px solid var(--c);color:#d7d0c4}
aside .box{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px;margin-bottom:16px;position:sticky;top:84px}
aside h2{font-size:16px;margin:0 0 10px}aside ul{margin:0;padding-left:18px;color:#d7d0c4;font-size:14.5px}
.kw{display:flex;gap:8px;flex-wrap:wrap}.kw span{font-size:13px;padding:4px 10px;border-radius:99px;background:rgba(255,255,255,.07);color:#ddd5c9}
@media(max-width:600px){.install{flex-wrap:wrap}.install code{white-space:normal;word-break:break-all}}
@media(max-width:860px){.cols{grid-template-columns:1fr}aside .box{position:static}.nav nav a.hide{display:none}.search{margin-left:0;width:100%}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

JS = """
const g=document.getElementById('grid');
if(g){const cards=[...g.children],pills=[...document.querySelectorAll('.pill')],q=document.getElementById('q');let cat='all';
function apply(){const t=q.value.trim().toLowerCase();cards.forEach(c=>{const ok=(cat==='all'||c.dataset.cat===cat)&&(!t||c.dataset.text.includes(t));c.hidden=!ok});}
pills.forEach(p=>p.addEventListener('click',()=>{cat=p.dataset.cat;pills.forEach(x=>x.setAttribute('aria-pressed',x===p));apply()}));q.addEventListener('input',apply);}
document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(b.dataset.copy);const o=b.textContent;b.textContent='Copied!';setTimeout(()=>b.textContent=o,1400)}catch(_){}}));
"""

RAW = f"https://raw.githubusercontent.com/{REPO}/main/install.sh"
INSTALL_CMD = f"curl -fsSL {RAW} | bash"
PLUGIN_CMDS = f"/plugin marketplace add {REPO}\n/plugin install next-gen-skills@next-gen-skills"


def page(*, title, desc, path, body, jsonld, depth, og_image="assets/social-preview.png", extra_head=""):
    rel = "../" * depth
    canonical = f"{SITE_URL}/{path}"
    ld = json.dumps(jsonld, ensure_ascii=False, separators=(",", ":"))
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta name="theme-color" content="#0f0e0c"><meta name="color-scheme" content="dark">
<meta name="author" content="{AUTHOR}">
<link rel="icon" href="{rel}assets/logo.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:site_name" content="Next-Gen Claude Skills">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{SITE_URL}/{og_image}">
<meta property="og:image:width" content="1280"><meta property="og:image:height" content="640">
<meta property="og:image:alt" content="Next-Gen Claude Skills: {len(SKILLS)} production-grade Agent Skills for Claude">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE_URL}/{og_image}">
{extra_head}<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap">
<a class="brand" href="{rel or './'}"><img src="{rel}assets/logo.svg" alt="" width="30" height="30">Next-Gen Claude Skills</a>
<nav aria-label="Primary"><a class="hide" href="{rel}#skills">Skills</a><a class="hide" href="{rel}#bundled">Bundled</a><a class="hide" href="{rel}#install">Install</a><a class="hide" href="{rel}#faq">FAQ</a>
<a class="btn" href="{REPO_URL}" rel="noopener">GitHub</a></nav></div></header>
<main id="main">{body}</main>
<footer><div class="wrap"><div>© {date.today().year} <a href="{AUTHOR_URL}" rel="author">{AUTHOR}</a> · MIT licensed · v{VERSION}</div>
<div><a href="{REPO_URL}">Repository</a> · <a href="{REPO_URL}/blob/main/CONTRIBUTING.md">Contribute</a> · <a href="{SITE_URL}/llms.txt">llms.txt</a> · <a href="{SITE_URL}/sitemap.xml">Sitemap</a></div></div></footer>
<script>{JS}</script></body></html>"""


def _color(slug):
    return CATEGORIES[SKILLS[slug]["cat"]][1]


def render_body(slug: str, body_md: str) -> str:
    body_md = re.sub(r"\A\s*# .*\n", "", body_md.lstrip(), count=1)
    out = markdown.markdown(body_md, extensions=["fenced_code", "tables", "sane_lists"])

    def fix(m):
        url = m.group(2)
        if re.match(r"^(https?:|mailto:|#)", url):
            return m.group(0)
        return f'{m.group(1)}{REPO_URL}/blob/main/skills/{slug}/{url}"'

    return re.sub(r'(href=")([^"]+)"', fix, out)


def skill_page(slug, fm, body_md, files):
    m = SKILLS[slug]
    color = _color(slug)
    cat_label = CATEGORIES[m["cat"]][0]
    title = f'{m["title"]} Claude Skill | Next-Gen Skills'
    if len(title) > 62:
        title = f'{m["short"]} Claude Skill | Next-Gen Skills'
    desc = f'{m["tagline"]} Free, open-source Claude skill: install in one command for Claude Code and Claude.ai.'
    if len(desc) > 160:
        desc = f'{m["tagline"]} Free, open-source skill for Claude Code and Claude.ai.'
    url = f"{SITE_URL}/skills/{slug}/"
    related = [s for s in SKILLS if s != slug and SKILLS[s]["cat"] == m["cat"]][:5] or list(SKILLS)[:4]
    rel_html = "".join(f'<li><a href="../{s}/">{e(SKILLS[s]["title"])}</a></li>' for s in related)
    files_html = "".join(f'<li><a href="{REPO_URL}/blob/main/skills/{slug}/{f}">{e(f)}</a></li>' for f in files)
    kws = "".join(f"<span>{e(k)}</span>" for k in m["keywords"])
    body = f"""<div class="wrap" style="--c:{color}">
<nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Home</a> › <a href="../../#skills">Skills</a> › {e(m["title"])}</nav>
<div class="skillhead"><img src="../../assets/icons/{slug}.svg" alt="{e(m["title"])} icon" width="84" height="84">
<div><span class="tag">{e(cat_label)}</span><h1 style="font-size:clamp(30px,4.4vw,48px);margin:8px 0 4px">{e(m["title"])} <em>Claude Skill</em></h1>
<p class="lede" style="margin:0">{e(m["tagline"])}</p></div></div>
<div class="cols"><article class="doc">
<h2 style="margin-top:20px">What this skill does</h2><p>{e(fm["description"])}</p>
<h2 id="install">Install</h2>
<p><strong>One line (all {len(SKILLS)} skills + bundled plugins):</strong></p>
<pre><code>{INSTALL_CMD}</code></pre>
<p><strong>Or inside Claude Code (all {len(SKILLS)} original skills):</strong></p>
<pre><code>/plugin marketplace add {REPO}
/plugin install next-gen-skills@next-gen-skills</code></pre>
<p><strong>Only this skill:</strong></p>
<pre><code>git clone --depth 1 {REPO_URL}.git
cd next-gen-claude-skills &amp;&amp; ./scripts/install.sh {slug}</code></pre>
<p>Then ask Claude naturally, for example: <em>“{e(m["keywords"][0])}”</em>. Claude loads the skill automatically when the request matches.</p>
<h2 id="instructions">Full skill instructions</h2>{render_body(slug, body_md)}
</article>
<aside><div class="box"><h2>Typical triggers</h2><div class="kw">{kws}</div></div>
<div class="box"><h2>Files in this skill</h2><ul>{files_html}</ul></div>
<div class="box"><h2>Related skills</h2><ul>{rel_html}</ul></div>
<div class="box"><a class="btn primary" href="{REPO_URL}/tree/main/skills/{slug}">View on GitHub</a></div></aside></div></div>"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "SoftwareSourceCode", "@id": url + "#code", "name": f'{m["title"]} Claude Skill', "description": fm["description"],
         "url": url, "codeRepository": f"{REPO_URL}/tree/main/skills/{slug}", "programmingLanguage": "Markdown",
         "license": "https://opensource.org/license/mit", "keywords": ", ".join(m["keywords"] + ["Claude", "Agent Skills", "SKILL.md"]),
         "author": {"@type": "Person", "name": AUTHOR, "url": AUTHOR_URL}, "isPartOf": {"@id": SITE_URL + "/#repo"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL + "/"},
            {"@type": "ListItem", "position": 2, "name": "Skills", "item": SITE_URL + "/#skills"},
            {"@type": "ListItem", "position": 3, "name": m["title"], "item": url}]}]}
    return page(title=title, desc=desc, path=f"skills/{slug}/", body=body, jsonld=ld, depth=2)


FAQ = [
    ("What are Claude Skills?",
     "A Claude Skill is a folder with a SKILL.md file (plus optional scripts and reference docs) that teaches Claude a repeatable way of working. Claude reads only each skill's short description up front and loads the full instructions when your request matches, so skills add expertise without bloating every conversation."),
    ("How do I install these skills in Claude Code?",
     f"Run one line: {INSTALL_CMD}. It adds the plugin marketplace and installs everything through the claude CLI, or falls back to copying skill folders into ~/.claude/skills. Prefer to stay inside Claude Code? Run /plugin marketplace add {REPO} and then /plugin install next-gen-skills@next-gen-skills. Add --core after bash -s -- to skip the bundled third-party plugins."),
    ("What are the bundled open-source plugins?",
     f"Besides the {len(SKILLS)} original skills, the repository redistributes {len(THIRD_PARTY)} permissively licensed (MIT or Apache-2.0) plugins unmodified under third-party/, with their own license files and a THIRD_PARTY_NOTICES.md. They are written by their respective authors, not by this project, and some need external connectors. Plugins with AGPL or no license are deliberately excluded."),
    ("Do they work in Claude.ai and the Claude API?",
     "Yes. Every skill follows the Agent Skills format and passes a validator that enforces the platform's name and description limits. Run ./scripts/package.sh to build one zip per skill, then upload it in Claude.ai settings or through the Skills API. Availability depends on your Claude plan, so check Anthropic's documentation."),
    ("Are the skills free to use commercially?",
     "Yes. The original skills are MIT licensed: use, modify and redistribute them in personal and commercial projects. Bundled third-party plugins keep their own MIT or Apache-2.0 licenses, listed in THIRD_PARTY_NOTICES.md."),
    ("Can I install just one skill?",
     "Yes. Skills are independent folders. Run ./scripts/install.sh <skill-name>, or copy a single folder from the skills directory."),
    ("How is a skill different from CLAUDE.md or a prompt?",
     "CLAUDE.md is loaded in every session, which is ideal for project facts. A skill is loaded only when relevant, which is ideal for deep procedures and domain expertise. A prompt is a one-off. Skills can also bundle scripts that Claude runs instead of re-writing code."),
    ("How do I add or improve a skill?",
     "Read CONTRIBUTING.md, copy the template from the skill-author skill, run python3 skills/skill-author/scripts/validate_skill.py skills, and open a pull request. CI runs the same validator."),
]


def home_page(skill_meta, facts):
    cards = []
    for slug, m in SKILLS.items():
        color = _color(slug)
        text = " ".join([m["title"], m["tagline"], *m["keywords"], slug]).lower()
        cards.append(
            f'<a class="card" href="skills/{slug}/" data-cat="{m["cat"]}" data-text="{e(text)}" style="--c:{color}">'
            f'<img src="assets/icons/{slug}.svg" alt="" width="52" height="52" loading="lazy">'
            f'<div><h3>{e(m["title"])}</h3><p>{e(m["tagline"])}</p><small>{e(CATEGORIES[m["cat"]][0])}</small></div></a>')
    pills = '<button class="pill" data-cat="all" aria-pressed="true">All</button>' + "".join(
        f'<button class="pill" data-cat="{k}" aria-pressed="false">{v[0]}</button>' for k, v in CATEGORIES.items())
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    n = len(SKILLS)
    tp_n, tp_skills = len(THIRD_PARTY), sum(f["skills"] for f in facts.values())
    tp_cards = "".join(
        f'<div class="card" style="--c:#aaa196;cursor:default"><div><h3>{e(nm)}</h3><p>{e(m["blurb"])}</p>'
        f'<small>{e(m["license"])} · {e(m["author"])} · {facts[nm]["skills"]} skill{"s" if facts[nm]["skills"] != 1 else ""}'
        f'{" · needs connectors" if m["mcp"] else ""}</small></div></div>' for nm, m in THIRD_PARTY.items())
    art = "".join(f'<img src="assets/icons/{s}.svg" alt="" width="76" height="76">' for s in list(SKILLS)[1::2][:12])
    body = f"""<section class="hero"><div class="wrap"><div class="art" aria-hidden="true">{art}</div>
<div class="eyebrow">Agent Skills for Claude Code &amp; Claude.ai</div>
<h1>Next-Gen <em>Claude Skills</em></h1>
<p class="lede">{n} free, production-grade skills across engineering, research, data, education, business, video, motion graphics and web, plus {tp_n} bundled open-source plugins. One command installs it all.</p>
<div class="cta"><a class="btn primary" href="#install">Install in one line</a><a class="btn" href="#skills">Browse {n} skills</a><a class="btn" href="{REPO_URL}" rel="noopener">★ Star on GitHub</a></div>
<div class="install" id="install"><code>{INSTALL_CMD}</code><button class="btn" data-copy="{INSTALL_CMD}">Copy</button></div>
<div class="stats"><div><b>{n}</b><span>original skills</span></div><div><b>{tp_skills}</b><span>bundled skills</span></div><div><b>{len(CATEGORIES)}</b><span>domains</span></div><div><b>MIT</b><span>original license</span></div><div><b>CI</b><span>validated on every push</span></div></div>
</div></section>
<section class="block"><div class="wrap"><h2>One map, from idea to production and beyond</h2><p class="sub">Use a single role for a focused task or chain several: build the product, research the market, write the pitch, cut the launch video.</p>
<img class="map" src="assets/skill-map.png" width="1600" height="899" alt="Map of all {n} Claude skills grouped into nine domains including engineering, AI, research, business and video" loading="lazy"></div></section>
<section class="block" id="skills"><div class="wrap"><h2>All {n} Claude skills</h2><p class="sub">Each skill has its own page with the full instructions, trigger phrases and install steps.</p>
<div class="filters" role="group" aria-label="Filter skills">{pills}<input id="q" class="search" type="search" placeholder="Search skills…" aria-label="Search skills"></div>
<div class="grid" id="grid">{"".join(cards)}</div></div></section>
<section class="block"><div class="wrap"><h2>How it works</h2><p class="sub">Skills use progressive disclosure, so you only pay for what you use.</p>
<div class="steps"><div class="step"><h3>Install once</h3><p>Add the plugin marketplace or copy the folders you want into <code>~/.claude/skills</code>.</p></div>
<div class="step"><h3>Ask naturally</h3><p>Say “design an OpenAPI spec” or “why is this test flaky?”. Claude matches your request to a skill description.</p></div>
<div class="step"><h3>Claude follows the playbook</h3><p>The full workflow, checklists and bundled scripts load only when needed, then Claude verifies the result.</p></div></div></div></section>
<section class="block"><div class="wrap"><h2>Verified helpers, not just prose</h2><p class="sub">Where a script beats instructions, the skill ships one, and it was actually run.</p>
<div class="steps"><div class="step"><h3>MCP server templates</h3><p>TypeScript and Python servers smoke-tested with real SDK clients.</p></div>
<div class="step"><h3>SEO checker</h3><p><code>seo_check.py</code> audits titles, canonicals, Open Graph and JSON-LD on any page.</p></div>
<div class="step"><h3>Skill validator</h3><p><code>validate_skill.py</code> enforces platform limits and runs in CI for every skill.</p></div>
<div class="step"><h3>Hooks and eval harness</h3><p>A tested Claude Code safety hook, a prompt eval harness and a hotspot finder for refactors.</p></div></div></div></section>
<section class="block" id="bundled"><div class="wrap"><h2>Plus {tp_n} bundled open-source plugins ({tp_skills} more skills)</h2>
<p class="sub">Permissively licensed (MIT or Apache-2.0) plugins redistributed unmodified from their authors, with licenses and notices kept. Not written by this project; see <a href="{REPO_URL}/blob/main/THIRD_PARTY_NOTICES.md">THIRD_PARTY_NOTICES.md</a>.</p>
<div class="grid">{tp_cards}</div></div></section>
<section class="block" id="faq"><div class="wrap"><h2>Frequently asked questions</h2><p class="sub">Everything you need to know before installing.</p>{faq_html}</div></section>"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": SITE_URL + "/#website", "url": SITE_URL + "/", "name": "Next-Gen Claude Skills",
         "description": f"{n} free, open-source Claude skills across engineering, research, data, business, video and web.", "inLanguage": "en",
         "publisher": {"@type": "Person", "name": AUTHOR, "url": AUTHOR_URL}},
        {"@type": "SoftwareSourceCode", "@id": SITE_URL + "/#repo", "name": "Next-Gen Claude Skills", "codeRepository": REPO_URL,
         "programmingLanguage": "Markdown", "license": "https://opensource.org/license/mit", "version": VERSION,
         "description": f"{n} production-grade Agent Skills (SKILL.md) for Claude Code and Claude.ai.",
         "keywords": "Claude Skills, Claude Code, Agent Skills, SKILL.md, MCP, AI agents, prompt engineering",
         "author": {"@type": "Person", "name": AUTHOR, "url": AUTHOR_URL}},
        {"@type": "ItemList", "name": "Claude skills", "numberOfItems": n, "itemListElement": [
            {"@type": "ListItem", "position": i, "name": m["title"], "url": f"{SITE_URL}/skills/{s}/"}
            for i, (s, m) in enumerate(SKILLS.items(), 1)]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    return page(title=f"Claude Skills: {n} Free Agent Skills for Claude Code",
                desc=f"Free, open-source collection of {n} Claude Skills plus {tp_n} bundled plugins: engineering, research, data, business, video and web. One-line install.",
                path="", body=body, jsonld=ld, depth=0)


def not_found():
    body = '<div class="wrap" style="padding:120px 0"><h1>Page not found</h1><p class="lede">That page does not exist. Browse all skills instead.</p><p><a class="btn primary" href="/next-gen-claude-skills/#skills">All skills</a></p></div>'
    return page(title="Page not found | Next-Gen Claude Skills", desc="This page could not be found. Browse all Claude skills.",
                path="404.html", body=body, jsonld={"@context": "https://schema.org", "@type": "WebPage", "name": "404"}, depth=0,
                extra_head='<meta name="robots" content="noindex">')


def _lastmod() -> str:
    import subprocess
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs"], capture_output=True, text=True, check=True).stdout.strip()
        return out or date.today().isoformat()
    except Exception:
        return date.today().isoformat()


def sitemap():
    today = _lastmod()
    urls = [f"{SITE_URL}/"] + [f"{SITE_URL}/skills/{s}/" for s in SKILLS]
    rows = "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{rows}</urlset>\n'


def robots():
    return f"""User-agent: *
Allow: /

# AI search and assistants are welcome to read and cite this project.
User-agent: GPTBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /

Sitemap: {SITE_URL}/sitemap.xml
"""


def llms_txt():
    lines = ["# Next-Gen Claude Skills", "",
             f"> {len(SKILLS)} free, MIT-licensed Agent Skills (SKILL.md) for Claude Code, Claude.ai and the Claude API: "
             "engineering, AI agents, MCP servers, security, DevOps, research, data, education, business, video editing, motion graphics, design and web.", "",
             f"One-line install: `{INSTALL_CMD}`. Or in Claude Code: `/plugin marketplace add {REPO}` then `/plugin install next-gen-skills@next-gen-skills`.", ""]
    for key, (label, _, meaning) in CATEGORIES.items():
        lines += [f"## {label}", ""]
        for slug, m in SKILLS.items():
            if m["cat"] == key:
                lines.append(f"- [{m['title']}]({SITE_URL}/skills/{slug}/): {m['tagline']}")
        lines.append("")
    lines += [f"## Bundled open-source plugins ({len(THIRD_PARTY)}, unmodified, own licenses)", ""]
    for nm, m in THIRD_PARTY.items():
        lines.append(f"- {nm} ({m['license']}, {m['author']}): {m['blurb']}")
    lines += ["", "## Project", "",
              f"- [Repository]({REPO_URL}): source, issues and releases",
              f"- [Contributing]({REPO_URL}/blob/main/CONTRIBUTING.md): how to add or improve a skill",
              f"- [License]({REPO_URL}/blob/main/LICENSE): MIT", ""]
    return "\n".join(lines)
