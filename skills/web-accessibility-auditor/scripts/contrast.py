#!/usr/bin/env python3
"""WCAG 2.x contrast checker.

    contrast.py "#777777" "#ffffff"          # one pair
    contrast.py --suggest "#777777" "#ffffff" # darken/lighten foreground until AA (4.5) passes

Prints the ratio and pass/fail for normal text (AA 4.5, AAA 7), large text (AA 3, AAA 4.5)
and UI components/graphics (3). Accepts #rgb, #rrggbb. Exit 1 if AA normal text fails.
"""
import sys


def parse(h: str):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"bad color: {h}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lum(rgb):
    def ch(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def to_hex(rgb):
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(c))) for c in rgb)


def suggest(fg, bg, target=4.5):
    """Move fg toward black or white (whichever gives more contrast) until it meets target."""
    toward = (0, 0, 0) if ratio((0, 0, 0), bg) >= ratio((255, 255, 255), bg) else (255, 255, 255)
    for i in range(0, 101):
        t = i / 100
        c = tuple(f + (g - f) * t for f, g in zip(fg, toward))
        if ratio(c, bg) >= target:
            return to_hex(c)
    return to_hex(toward)


def main(argv):
    do_suggest = "--suggest" in argv
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 2:
        print(__doc__)
        return 2
    fg, bg = parse(args[0]), parse(args[1])
    r = ratio(fg, bg)
    ok = lambda v, t: "PASS" if v >= t else "FAIL"
    print(f"contrast {r:.2f}:1  ({args[0]} on {args[1]})")
    print(f"  normal text  AA  (4.5): {ok(r, 4.5)}   AAA (7.0): {ok(r, 7)}")
    print(f"  large text   AA  (3.0): {ok(r, 3)}   AAA (4.5): {ok(r, 4.5)}")
    print(f"  UI / graphics    (3.0): {ok(r, 3)}")
    if do_suggest and r < 4.5:
        print(f"  suggestion: use {suggest(fg, bg)} for AA normal text")
    return 0 if r >= 4.5 else 1


if __name__ == "__main__":
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # behave when piped to head
    sys.exit(main(sys.argv[1:]))
