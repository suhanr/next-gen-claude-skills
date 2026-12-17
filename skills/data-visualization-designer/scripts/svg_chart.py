#!/usr/bin/env python3
"""Dependency-free SVG charts from CSV: clean defaults, direct labels, accessible title/desc.

    svg_chart.py bar  data.csv out.svg --x category --y value [--title "Revenue by region"] [--horizontal] [--sort]
    svg_chart.py line data.csv out.svg --x month --y revenue [--y2 costs] [--title "..."]

CSV needs a header row. Numeric columns only for y. Zero-based axes for bars (never truncate).
"""
import argparse
import csv
import html
import sys

W, H = 880, 480
M = dict(l=72, r=40, t=72, b=64)
INK, MUTED, GRID = "#1f2328", "#6b7280", "#e5e7eb"
PAL = ["#2563eb", "#f2775a"]


def nice_max(v):
    if v <= 0:
        return 1
    import math
    e = 10 ** math.floor(math.log10(v))
    for m in (1, 2, 2.5, 5, 10):
        if v <= m * e:
            return m * e
    return 10 * e


def fmt(v):
    if abs(v) >= 1e6:
        return f"{v / 1e6:.1f}M"
    if abs(v) >= 1e3:
        return f"{v / 1e3:.1f}k".replace(".0k", "k")
    return f"{v:g}"


def read(path, xcol, ycols):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    xs = [r[xcol] for r in rows]
    ys = [[float(r[c]) for r in rows] for c in ycols]
    return xs, ys


def frame(title, desc, body, ycols, ymax, x0, y0, x1, y1):
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d" font-family="Inter,system-ui,sans-serif">',
           f'<title id="t">{html.escape(title)}</title><desc id="d">{html.escape(desc)}</desc>',
           f'<rect width="{W}" height="{H}" fill="#fff"/>',
           f'<text x="{M["l"]}" y="40" font-size="22" font-weight="700" fill="{INK}">{html.escape(title)}</text>']
    for i in range(0, 6):
        v = ymax * i / 5
        y = y1 - (y1 - y0) * i / 5
        out.append(f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
        out.append(f'<text x="{x0 - 10}" y="{y + 4:.1f}" font-size="12" text-anchor="end" fill="{MUTED}">{fmt(v)}</text>')
    return out + body + ["</svg>"]


def bar(xs, ys, ycols, title, horizontal=False, sort=False):
    vals = ys[0]
    pairs = list(zip(xs, vals))
    if sort:
        pairs.sort(key=lambda p: p[1], reverse=not horizontal)
    xs, vals = [p[0] for p in pairs], [p[1] for p in pairs]
    ymax = nice_max(max(vals))
    x0, x1, y0, y1 = M["l"], W - M["r"], M["t"], H - M["b"]
    n = len(vals)
    slot = (x1 - x0) / n
    bw = slot * 0.62
    body = []
    for i, (x, v) in enumerate(zip(xs, vals)):
        h = (y1 - y0) * v / ymax
        bx = x0 + slot * i + (slot - bw) / 2
        body.append(f'<rect x="{bx:.1f}" y="{y1 - h:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="3" fill="{PAL[0]}"/>')
        body.append(f'<text x="{bx + bw / 2:.1f}" y="{y1 - h - 8:.1f}" font-size="12" font-weight="600" text-anchor="middle" fill="{INK}">{fmt(v)}</text>')
        body.append(f'<text x="{bx + bw / 2:.1f}" y="{y1 + 22}" font-size="12" text-anchor="middle" fill="{MUTED}">{html.escape(x[:14])}</text>')
    desc = f"Bar chart of {ycols[0]} for {n} categories. Highest: {xs[vals.index(max(vals))]} at {fmt(max(vals))}."
    return frame(title, desc, body, ycols, ymax, x0, y0, x1, y1)


def line(xs, ys, ycols, title):
    ymax = nice_max(max(max(s) for s in ys))
    x0, x1, y0, y1 = M["l"], W - M["r"], M["t"], H - M["b"]
    n = len(xs)
    px = lambda i: x0 + (x1 - x0) * (i / max(1, n - 1))
    py = lambda v: y1 - (y1 - y0) * v / ymax
    body = []
    for si, s in enumerate(ys):
        pts = " ".join(f"{px(i):.1f},{py(v):.1f}" for i, v in enumerate(s))
        body.append(f'<polyline points="{pts}" fill="none" stroke="{PAL[si % 2]}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
        lx, ly = px(n - 1), py(s[-1])
        body.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="4.5" fill="{PAL[si % 2]}"/>')
        body.append(f'<text x="{lx - 8:.1f}" y="{ly - 12:.1f}" font-size="13" font-weight="700" text-anchor="end" fill="{PAL[si % 2]}">{html.escape(ycols[si])} {fmt(s[-1])}</text>')
    step = max(1, n // 8)
    for i in range(0, n, step):
        body.append(f'<text x="{px(i):.1f}" y="{y1 + 22}" font-size="12" text-anchor="middle" fill="{MUTED}">{html.escape(xs[i][:10])}</text>')
    desc = f"Line chart of {', '.join(ycols)} over {n} points. Last values: " + ", ".join(f"{c} {fmt(s[-1])}" for c, s in zip(ycols, ys)) + "."
    return frame(title, desc, body, ycols, ymax, x0, y0, x1, y1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["bar", "line"])
    ap.add_argument("csv")
    ap.add_argument("out")
    ap.add_argument("--x", required=True)
    ap.add_argument("--y", required=True)
    ap.add_argument("--y2")
    ap.add_argument("--title", default="")
    ap.add_argument("--horizontal", action="store_true")
    ap.add_argument("--sort", action="store_true")
    a = ap.parse_args()
    ycols = [a.y] + ([a.y2] if a.y2 else [])
    xs, ys = read(a.csv, a.x, ycols)
    title = a.title or f"{a.y} by {a.x}"
    svg = bar(xs, ys, ycols, title, a.horizontal, a.sort) if a.kind == "bar" else line(xs, ys, ycols, title)
    open(a.out, "w", encoding="utf-8").write("\n".join(svg))
    print(f"wrote {a.out} ({a.kind}, {len(xs)} points)")


if __name__ == "__main__":
    sys.exit(main())
