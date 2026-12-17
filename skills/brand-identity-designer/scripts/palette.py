#!/usr/bin/env python3
"""Generate a 50-950 tint/shade scale from a brand color, with WCAG contrast info.

    palette.py "#F2775A"            # table
    palette.py "#F2775A" --css      # CSS custom properties
    palette.py "#F2775A" --json

Scale is built in HSL by fixing hue, easing saturation, and stepping lightness.
"""
import colorsys
import json
import sys

STEPS = {50: 0.97, 100: 0.93, 200: 0.85, 300: 0.74, 400: 0.62, 500: 0.52, 600: 0.43, 700: 0.35, 800: 0.26, 900: 0.18, 950: 0.11}


def parse(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def hexs(r, g, b):
    return "#%02x%02x%02x" % tuple(round(c * 255) for c in (r, g, b))


def lum(r, g, b):
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = lum(*a), lum(*b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def scale(base_hex):
    h, l, s = colorsys.rgb_to_hls(*parse(base_hex))
    out = {}
    for step, light in STEPS.items():
        sat = s * (0.65 + 0.35 * (1 - abs(light - 0.5) * 2)) if s else 0
        r, g, b = colorsys.hls_to_rgb(h, light, min(1, sat))
        out[step] = (r, g, b)
    return out


def main(argv):
    if not argv or argv[0].startswith("--"):
        print(__doc__)
        return 2
    sc = scale(argv[0])
    white, black = (1, 1, 1), (0, 0, 0)
    if "--json" in argv:
        print(json.dumps({str(k): hexs(*v) for k, v in sc.items()}, indent=2))
    elif "--css" in argv:
        print(":root {")
        for k, v in sc.items():
            print(f"  --brand-{k}: {hexs(*v)};")
        print("}")
    else:
        print(f"{'step':>5}  {'hex':<8} {'vs white':>9} {'vs black':>9}  best text")
        for k, v in sc.items():
            cw, cb = contrast(v, white), contrast(v, black)
            print(f"{k:>5}  {hexs(*v):<8} {cw:>8.2f}:1 {cb:>8.2f}:1  {'white' if cw >= cb else 'black'} ({max(cw, cb):.1f}:1)")
    return 0


if __name__ == "__main__":
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # behave when piped to head
    sys.exit(main(sys.argv[1:]))
