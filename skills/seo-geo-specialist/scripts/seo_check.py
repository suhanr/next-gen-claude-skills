#!/usr/bin/env python3
"""On-page SEO + structured-data checker for a URL or a local HTML file.

    seo_check.py https://example.com/page
    seo_check.py docs/index.html --json

Checks title, meta description, canonical, lang, viewport, robots, headings,
Open Graph / Twitter cards, JSON-LD validity, image alt text, internal/external
links, and word count. Pure standard library. Exit 1 if any ERROR is found.
"""
from __future__ import annotations

import json
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self._in_title = False
        self._in_ld = False
        self._ld_buf = ""
        self.meta: dict[str, str] = {}
        self.links: list[dict] = []
        self.anchors: list[str] = []
        self.headings: list[tuple[str, str]] = []
        self._cur_h: str | None = None
        self._h_buf = ""
        self.images: list[dict] = []
        self.jsonld: list[str] = []
        self.lang = ""
        self.text: list[str] = []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = a.get("name") or a.get("property") or a.get("http-equiv")
            if key:
                self.meta[key.lower()] = a.get("content", "")
        elif tag == "link":
            self.links.append(a)
        elif tag == "a" and a.get("href"):
            self.anchors.append(a["href"])
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._cur_h, self._h_buf = tag, ""
        elif tag == "img":
            self.images.append(a)
        elif tag == "script":
            if a.get("type", "").lower() == "application/ld+json":
                self._in_ld, self._ld_buf = True, ""
            else:
                self._skip += 1
        elif tag == "style":
            self._skip += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == self._cur_h:
            self.headings.append((tag, self._h_buf.strip()))
            self._cur_h = None
        elif tag == "script":
            if self._in_ld:
                self.jsonld.append(self._ld_buf)
                self._in_ld = False
            elif self._skip:
                self._skip -= 1
        elif tag == "style" and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_ld:
            self._ld_buf += data
        if self._cur_h:
            self._h_buf += data
        if not self._skip and not self._in_ld:
            self.text.append(data)


def load(src: str) -> tuple[str, str]:
    if re.match(r"^https?://", src):
        req = urllib.request.Request(src, headers={"User-Agent": "seo-check/1.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.read().decode("utf-8", "replace"), src
    return Path(src).read_text(encoding="utf-8"), src


def analyze(html: str) -> list[tuple[str, str, str]]:
    """Return findings as (level, area, message). Levels: ERROR, WARN, OK."""
    p = Page()
    p.feed(html)
    out: list[tuple[str, str, str]] = []

    def add(level, area, msg):
        out.append((level, area, msg))

    t = p.title.strip()
    if not t:
        add("ERROR", "title", "missing <title>")
    elif len(t) > 60:
        add("WARN", "title", f"{len(t)} chars; may truncate in results (aim ~50-60)")
    elif len(t) < 20:
        add("WARN", "title", f"only {len(t)} chars; add the primary keyword and brand")
    else:
        add("OK", "title", f"{len(t)} chars")

    d = p.meta.get("description", "").strip()
    if not d:
        add("ERROR", "description", "missing meta description")
    elif len(d) > 160:
        add("WARN", "description", f"{len(d)} chars; will be truncated (aim 70-160)")
    elif len(d) < 70:
        add("WARN", "description", f"only {len(d)} chars; describe the page's value")
    else:
        add("OK", "description", f"{len(d)} chars")

    canon = [l for l in p.links if "canonical" in l.get("rel", "").lower().split()]
    add("OK" if len(canon) == 1 else "ERROR", "canonical",
        canon[0].get("href", "") if len(canon) == 1 else f"{len(canon)} canonical tags (need exactly 1)")
    add("OK" if p.lang else "WARN", "lang", p.lang or "<html lang> missing")
    add("OK" if "viewport" in p.meta else "ERROR", "viewport", "present" if "viewport" in p.meta else "missing (mobile-first indexing)")
    robots = p.meta.get("robots", "")
    if "noindex" in robots.lower():
        add("ERROR", "robots", f"page is noindex: {robots}")

    h1 = [h for h in p.headings if h[0] == "h1"]
    add("OK" if len(h1) == 1 else "ERROR" if not h1 else "WARN", "h1",
        h1[0][1][:70] if len(h1) == 1 else f"{len(h1)} <h1> elements (use exactly one)")
    levels = [int(h[0][1]) for h in p.headings]
    if any(b - a > 1 for a, b in zip(levels, levels[1:])):
        add("WARN", "headings", "heading levels skip (e.g. h2 -> h4)")

    for key in ("og:title", "og:description", "og:image", "og:url"):
        if key not in p.meta:
            add("WARN", "open-graph", f"missing {key}")
    if "twitter:card" not in p.meta:
        add("WARN", "twitter", "missing twitter:card")

    if not p.jsonld:
        add("WARN", "json-ld", "no structured data found")
    for i, raw in enumerate(p.jsonld, 1):
        try:
            data = json.loads(raw)
            items = data if isinstance(data, list) else data.get("@graph", [data])
            types = [str(x.get("@type")) for x in items if isinstance(x, dict)]
            add("OK", "json-ld", f"block {i} valid: {', '.join(types)}")
        except (json.JSONDecodeError, AttributeError) as e:
            add("ERROR", "json-ld", f"block {i} is invalid JSON: {e}")

    missing_alt = [i.get("src", "?") for i in p.images if "alt" not in i]
    if missing_alt:
        add("WARN", "images", f"{len(missing_alt)} image(s) without alt: {', '.join(missing_alt[:3])}")
    elif p.images:
        add("OK", "images", f"{len(p.images)} image(s) all have alt")

    words = len(re.findall(r"\w+", " ".join(p.text)))
    add("WARN" if words < 300 else "OK", "content", f"~{words} words visible")
    ext = sum(1 for h in p.anchors if h.startswith("http"))
    add("OK", "links", f"{len(p.anchors) - ext} internal/relative, {ext} external")
    return out


def main(argv: list[str]) -> int:
    as_json = "--json" in argv
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 2
    html, src = load(args[0])
    findings = analyze(html)
    errors = sum(1 for f in findings if f[0] == "ERROR")
    if as_json:
        print(json.dumps([{"level": l, "area": a, "message": m} for l, a, m in findings], indent=2))
    else:
        print(f"SEO check: {src}")
        for level, area, msg in findings:
            print(f"  [{level:>5}] {area:<12} {msg}")
        warns = sum(1 for f in findings if f[0] == "WARN")
        print(f"\n{errors} error(s), {warns} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
