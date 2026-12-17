---
name: svg-graphics-designer
description: Designs and hand-codes SVG graphics (logos, icons, icon sets, illustrations, diagrams, badges, banners, social images, favicons) with clean geometry, accessible markup and optimized output, and renders them to PNG to visually verify. Use when the user asks Claude to create or fix an SVG, design a logo or icon, make an illustration or infographic, build a diagram or banner in code, optimize or export SVG to PNG/favicon, or produce vector graphics without Illustrator or Figma.
---

# SVG Graphics Designer

SVG is code, so Claude can design graphics precisely, parametrically and reproducibly. The loop is **draw → render → look → refine**. Never ship SVG you have not rendered and viewed.

## Workflow

1. **Brief**: purpose, size, where it appears (favicon, README, slide, print), style (flat, line, duotone, gradient), brand colors, light/dark background needs.
2. **Choose a grid and style rules first**: for icons use a 24×24 or 48×48 grid, consistent stroke width (1.5 to 2), round caps/joins, 2 px padding. For illustrations pick a palette of 4 to 6 colors and a light direction.
3. **Build with primitives** (`rect`, `circle`, `ellipse`, `line`, `polyline`, `path`) before hand-writing complex paths. Use `<g>`, `<defs>`, `<symbol>` and `<use>` for reuse and `viewBox` for scaling.
4. **Render and look**: `node scripts/svg_to_png.cjs art.svg art.png 1024`, view the PNG, then check at small size (32 px, 16 px) because many icons fail there.
5. **Refine**: alignment, optical balance, consistent stroke, enough contrast, no stray points.
6. **Optimize and export**: remove editor metadata, round coordinates to 1 to 2 decimals, merge paths where safe (`svgo` if available, otherwise by hand), then export PNG sizes needed.
7. **Deliver** SVG source, PNG exports, usage snippet and the palette.

## Technical rules

- Always set `viewBox`; omit fixed `width/height` for responsive use or set both to match the viewBox ratio.
- Use `currentColor` for single-color icons so CSS controls the color: `stroke="currentColor"`.
- Strokes: `stroke-linecap="round" stroke-linejoin="round"`, `fill="none"` for line icons. Convert text to paths for logos that must not depend on fonts; keep real `<text>` for accessible diagrams.
- Gradients/filters live in `<defs>` with **unique IDs per file**. Duplicate IDs across inline SVGs on one HTML page break rendering.
- Escape `&`, `<` in labels and `aria-label` (`&amp;`), or the XML is invalid and the image will not load.
- Accessibility: `role="img"` plus `<title>` and `<desc>` (or `aria-label`) for meaningful graphics; `aria-hidden="true"` for decoration.
- Path commands cheat sheet: `M` move, `L` line, `H/V` horizontal/vertical, `C` cubic Bézier, `Q` quadratic, `A` arc, `Z` close; lowercase = relative.
- Dark mode: avoid pure black/white backgrounds baked into logos. Provide a transparent version and test on both.

## Logos

Start with a concept sentence ("a layered stack with a spark = skills that build on each other"), sketch 3 variants as simple shapes, pick one, then refine. A logo must work in one color, at 16 px, and on light and dark backgrounds. Provide: full lockup, icon-only mark, one-color version. See `brand-identity-designer` for the system around it.

## Favicons and app icons

Provide `favicon.svg` (modern browsers), `favicon-32.png`, `apple-touch-icon.png` (180×180), and 192/512 PNGs for web manifests. Keep a single bold shape with generous padding.

## Diagrams and infographics

Align to a grid, use consistent node sizes, limit to ~5 colors with a legend, route connectors orthogonally, label directly, and keep text ≥ 12 px at final size. For data charts use the `data-visualization-designer` skill.

## Output to give the user

SVG file(s), rendered PNG preview(s), the palette (hex values), the usage snippet, and a note on what you checked (small-size legibility, both backgrounds, valid XML).

## Pitfalls

- Delivering SVG you never rendered. Coordinates that look right in your head are often off.
- Copying a trademarked logo or style. Create original marks.
- Paths with hundreds of points from auto-trace. Prefer clean geometry.
- Fonts that are not available on the viewer's machine (convert to paths for logos).
- Unescaped ampersands in `aria-label` or `<title>`, which invalidate the XML.

## References

- [references/recipes.md](references/recipes.md): ready-to-adapt snippets (gradients, shadows, patterns, icon grid, arc and star math, animation).
- [scripts/svg_to_png.cjs](scripts/svg_to_png.cjs): render any SVG to PNG with Chromium (tested).
