---
name: brand-identity-designer
description: Builds brand identity systems including naming, positioning, logo direction, color palettes with accessible contrast, typography pairings, imagery style, voice, social media graphic templates and a concise brand guidelines document. Use when the user asks for branding, a brand kit or style guide, color palette or font pairing, logo concepts, social media post or banner design, a visual identity refresh, or consistent design across a website, deck and social channels.
---

# Brand Identity Designer

A brand is a **promise plus a consistent look, sound and behavior**. Start from strategy, then derive visuals, then document the rules so anyone can apply them correctly.

## Workflow

1. **Strategy (30 minutes of thinking saves days of redesign)**: audience, the problem you solve, 3 differentiators, 3 personality adjectives, 2 competitors to differ from, one-sentence positioning ("For [audience] who [need], [brand] is the [category] that [benefit] because [proof].").
2. **Name and tagline** (if needed): generate 20, filter by pronounceability, spelling, domain/handle availability, trademark conflicts (search official registries; this is not legal advice), meaning in key languages.
3. **Logo direction**: 3 concepts as an idea + simple geometric sketch. Build the chosen one with the `svg-graphics-designer` skill: lockup, icon mark, one-color, reversed.
4. **Color**: one primary, one accent, 2 to 3 neutrals, semantic colors (success, warning, error). Generate scales with `scripts/palette.py`, verify text/background pairs reach WCAG AA (4.5:1) with the contrast checker in the `web-accessibility-auditor` skill.
5. **Typography**: one display or heading family and one text family (or a single superfamily). Check language coverage (for example Bengali, Arabic, CJK), license, and web performance (subset, `font-display: swap`).
6. **Imagery and graphic language**: photography, illustration, icon style, patterns, shapes, corner radius, shadows, motion principles.
7. **Voice**: how the brand sounds (3 do / don't pairs), word list, sample headline, button labels, error message.
8. **Templates**: social posts (sizes below), OG image, slide master, email signature, favicon, README hero.
9. **Guidelines document** ([references/guidelines-template.md](references/guidelines-template.md)): the rules, with correct and incorrect examples.

## Palette tool

```bash
python3 scripts/palette.py "#F2775A"          # 50-950 scale with contrast vs white/black
python3 scripts/palette.py "#F2775A" --css    # CSS custom properties
```
Use the contrast column to pick text colors: a step needs ≥ 4.5:1 against its text color for normal text.

## Social image sizes (verify current platform specs)

| Use | Size |
|---|---|
| Open Graph / link preview | 1200×630 (GitHub repo social preview: 1280×640) |
| Instagram feed | 1080×1350 (4:5) or 1080×1080 |
| Stories / Reels / TikTok / Shorts | 1080×1920 |
| X / Twitter post image | 1600×900 |
| LinkedIn post | 1200×627 |
| YouTube thumbnail | 1280×720 |
Keep key content in the central safe area, text ≥ 4% of height, and the logo small but present.

## Design principles to apply

- **Consistency beats cleverness**: same grid, spacing scale (4/8 px), radii and type scale everywhere.
- **Hierarchy**: one focal point per layout; size, weight, color and space create order.
- **Restraint**: limit to 2 fonts, 1 accent, generous whitespace.
- **Accessibility is brand quality**: contrast, readable sizes, don't rely on color alone.
- **Originality**: do not imitate another brand's mark, name or trade dress.

## Output to give the user

Positioning statement, palette (hex, scale, contrast notes), type pairing with sources and licenses, logo files or SVG, 3 to 5 sample templates, voice guide, and a one-page guidelines document. Be explicit about what is a proposal versus verified (for example trademark and domain checks need real searches).

## Pitfalls

- Starting with a logo before positioning.
- Palettes that fail contrast on buttons and body text.
- Fonts without the needed language support or commercial license.
- Too many colors and fonts. Constrain.
- Brand guidelines nobody can follow: show examples and templates, not only rules.

## References

- [references/guidelines-template.md](references/guidelines-template.md): a ready brand guidelines outline.
- [scripts/palette.py](scripts/palette.py): tint/shade generator with contrast (tested).
