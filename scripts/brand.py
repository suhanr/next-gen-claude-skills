"""Brand assets: logo, per-skill icon tiles, and HTML sources for PNG graphics."""
from __future__ import annotations

from html import escape

from catalog import CATEGORIES, GLYPHS, SKILLS

INK = "#0F0E0C"
CREAM = "#F4EFE6"
MUTED = "#A8A096"
CORAL = "#F2775A"


def icon_svg(slug: str, size: int = 96) -> str:
    meta = SKILLS[slug]
    color = CATEGORIES[meta["cat"]][1]
    glyph = GLYPHS[meta["icon"]]
    gid = f"g-{slug}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 96 96" role="img" '
        f'aria-label="{escape(meta["title"])} icon">'
        f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{color}" stop-opacity=".30"/><stop offset="1" stop-color="{color}" stop-opacity=".08"/>'
        f'</linearGradient></defs>'
        f'<rect x="1.5" y="1.5" width="93" height="93" rx="24" fill="#1A1815"/>'
        f'<rect x="1.5" y="1.5" width="93" height="93" rx="24" fill="url(#{gid})" stroke="{color}" stroke-opacity=".55" stroke-width="2"/>'
        f'<g transform="translate(24 24) scale(2)" fill="none" stroke="{color}" stroke-width="1.7" '
        f'stroke-linecap="round" stroke-linejoin="round">{glyph}</g></svg>'
    )


def logo_svg(size: int = 128) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 128 128" role="img" '
        f'aria-label="Next-Gen Claude Skills logo">'
        '<defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF9F7E"/>'
        '<stop offset="1" stop-color="#E2512A"/></linearGradient></defs>'
        '<rect width="128" height="128" rx="30" fill="url(#lg)"/>'
        '<g transform="translate(22 28) scale(3.4)" fill="none" stroke="#1A0F0A" stroke-width="1.9" '
        f'stroke-linecap="round" stroke-linejoin="round">{GLYPHS["layers"]}</g>'
        '<path d="M103 14l3.2 8.8 8.8 3.2-8.8 3.2L103 38l-3.2-8.8L91 26l8.8-3.2z" fill="#FFF3E6"/></svg>'
    )


BASE_CSS = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{height:100%}}
body{{position:relative;background:{INK};color:{CREAM};font-family:Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow:hidden}}
.bg{{position:absolute;inset:0;background:
 radial-gradient(900px 420px at 8% -10%,rgba(242,119,90,.38),transparent 60%),
 radial-gradient(760px 420px at 100% 10%,rgba(167,139,250,.28),transparent 60%),
 radial-gradient(700px 360px at 60% 120%,rgba(91,192,235,.18),transparent 60%),{INK}}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),
 linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:40px 40px;
 -webkit-mask-image:linear-gradient(180deg,#000 0%,transparent 85%)}}
.wrap{{position:relative;height:100%}}
"""


def _tile(slug: str, size: int) -> str:
    return f'<div class="t" style="width:{size}px;height:{size}px">{icon_svg(slug, size)}</div>'


def banner_html(width: int, height: int, count: int, social: bool = False) -> str:
    slugs = list(SKILLS)
    per_row = 13
    tile = 62 if not social else 70
    gap = 14
    rows = [slugs[i:i + per_row] for i in range(0, len(slugs), per_row)]
    wall = "".join(
        f'<div class="row">{"".join(_tile(s, tile) for s in r)}</div>' for r in rows
    )
    title_size = 86 if not social else 100
    pad = 76
    chips = "".join(
        f'<span class="chip"><i style="background:{c[1]}"></i>{c[0]}</span>' for c in CATEGORIES.values()
    )
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.wrap{{padding:{pad - 20 if not social else 64}px {pad}px 0}}
.top{{display:flex;align-items:center;gap:32px}}
.logo svg{{width:{116 if not social else 132}px;height:{116 if not social else 132}px;filter:drop-shadow(0 18px 40px rgba(242,119,90,.45))}}
.eyebrow{{font-size:15px;letter-spacing:.2em;text-transform:uppercase;color:{CORAL};font-weight:700;margin-bottom:10px}}
h1{{font-size:{title_size}px;line-height:1;font-weight:800;letter-spacing:-.035em}}
h1 span{{background:linear-gradient(90deg,#FF9F7E,#F2775A 45%,#C4A8FF);-webkit-background-clip:text;color:transparent}}
.sub{{margin-top:{22 if not social else 30}px;font-size:{25 if not social else 29}px;line-height:1.35;color:#CFC8BC;max-width:1020px;font-weight:500}}
.sub b{{color:{CREAM};font-weight:700}}
.chips{{display:flex;gap:10px;margin-top:{22 if not social else 28}px;flex-wrap:wrap}}
.chip{{display:inline-flex;align-items:center;gap:9px;font-size:15px;font-weight:600;color:#D8D1C5;padding:8px 15px;border-radius:99px;
 background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1)}}
.chip i{{width:9px;height:9px;border-radius:50%;display:block}}
.wall{{position:absolute;left:{pad}px;right:{pad}px;bottom:{34 if not social else 46}px;display:flex;flex-direction:column;gap:{gap}px}}
.row{{display:flex;gap:{gap}px;justify-content:flex-start}}
.t{{filter:drop-shadow(0 8px 18px rgba(0,0,0,.45))}}
.foot{{position:absolute;right:{pad}px;top:{40 if not social else 52}px;font-size:15px;color:{MUTED};font-weight:600;
 padding:9px 16px;border:1px solid rgba(255,255,255,.12);border-radius:99px;background:rgba(255,255,255,.04)}}
</style></head><body style="width:{width}px;height:{height}px">
<div class="bg"></div><div class="grid"></div>
<div class="wrap">
 <div class="foot">MIT · Open source · {count} skills</div>
 <div class="top"><div class="logo">{logo_svg()}</div>
  <div><div class="eyebrow">Agent Skills for Claude Code &amp; Claude.ai</div>
  <h1>Next-Gen <span>Claude Skills</span></h1></div></div>
 <p class="sub"><b>{count} production-grade skills</b> that turn Claude into a full engineering team: from idea and architecture to code, security, deployment and growth.</p>
 <div class="chips">{chips}</div>
 <div class="wall">{wall}</div>
</div></body></html>"""


def map_html(width: int = 1600) -> str:
    cols = []
    for key, (label, color, meaning) in CATEGORIES.items():
        cards = "".join(
            f'<div class="card"><div class="ic">{icon_svg(slug, 52)}</div>'
            f'<div><div class="n">{m["short"]}</div>' + (f'<div class="s">{m["title"]}</div>' if m["title"] != m["short"] else '') + '</div></div>'
            for slug, m in SKILLS.items() if m["cat"] == key
        )
        cols.append(
            f'<section><header style="border-color:{color}"><h3 style="color:{color}">{label}</h3>'
            f'<p>{meaning}</p></header>{cards}</section>'
        )
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}
body{{overflow:visible}}
.wrap{{padding:56px 56px 52px;height:auto}}
.head{{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:34px}}
h2{{font-size:46px;font-weight:800;letter-spacing:-.03em}}
h2 span{{color:{CORAL}}}
.head p{{font-size:20px;color:#BDB6AA;max-width:560px;text-align:right}}
.cols{{display:grid;grid-template-columns:repeat(6,1fr);gap:18px;align-items:start}}
section header{{border-top:4px solid;padding:14px 4px 16px}}
section h3{{font-size:20px;font-weight:800;letter-spacing:-.01em}}
section header p{{font-size:13.5px;color:#A8A096;margin-top:4px;line-height:1.35;min-height:36px}}
.card{{display:flex;gap:12px;align-items:center;padding:11px;margin-bottom:10px;border-radius:16px;
 background:rgba(255,255,255,.045);border:1px solid rgba(255,255,255,.08)}}
.ic{{flex:none;width:52px;height:52px}}
.n{{font-size:16.5px;font-weight:700;line-height:1.15}}
.s{{font-size:12px;color:#968E83;margin-top:3px;line-height:1.25}}
</style></head><body style="width:{width}px">
<div class="bg"></div><div class="grid"></div>
<div class="wrap">
 <div class="head"><h2>The <span>{len(SKILLS)}-skill</span> map</h2>
 <p>Pick one role for a focused task, or chain several to take a product from idea to production.</p></div>
 <div class="cols">{"".join(cols)}</div>
</div></body></html>"""
