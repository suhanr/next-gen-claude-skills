# SVG recipes

## Contents
- Icon template
- Gradient, shadow, pattern
- Geometry helpers
- Text on a path and masks
- Animation
- Optimization checklist

## Icon template
```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor"
     stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="Search">
  <circle cx="11" cy="11" r="7"/><path d="m21 21-5-5"/>
</svg>
```

## Gradient, shadow, pattern
```svg
<defs>
  <linearGradient id="grad" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FF9F7E"/><stop offset="1" stop-color="#E2512A"/>
  </linearGradient>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
    <feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000" flood-opacity=".25"/>
  </filter>
  <pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.2" fill="#fff" fill-opacity=".25"/>
  </pattern>
</defs>
<rect width="128" height="128" rx="30" fill="url(#grad)" filter="url(#shadow)"/>
```

## Geometry helpers
- Regular polygon points: `x = cx + r·cos(θ)`, `y = cy + r·sin(θ)`, θ = -90° + k·360°/n.
- 5-point star: alternate outer radius R and inner radius ≈ 0.38·R at 36° steps.
- Arc from (x1,y1) to (x2,y2): `M x1 y1 A rx ry 0 large-arc sweep x2 y2`.
- Circle progress ring: `stroke-dasharray = 2πr`, `stroke-dashoffset = 2πr·(1 - value)`, rotate -90°.
- Rounded squircle feel: `rx ≈ 22% to 26%` of the size for app icons.

## Text on a path and masks
```svg
<path id="curve" d="M20 120 Q 100 20 180 120" fill="none"/>
<text font-size="16"><textPath href="#curve" startOffset="50%" text-anchor="middle">Curved label</textPath></text>
<mask id="cut"><rect width="100" height="100" fill="#fff"/><circle cx="50" cy="50" r="20" fill="#000"/></mask>
<rect width="100" height="100" mask="url(#cut)"/>
```

## Animation
Prefer CSS in a `<style>` block inside the SVG, and respect reduced motion:
```svg
<style>
  .pulse{transform-origin:center;animation:p 2s ease-in-out infinite}
  @keyframes p{50%{transform:scale(1.08)}}
  @media (prefers-reduced-motion: reduce){.pulse{animation:none}}
</style>
```
For video, do not use CSS animation; render frames with the `motion-graphics-video-coder` skill.

## Optimization checklist
- [ ] `viewBox` present, no hard-coded giant width/height
- [ ] No editor metadata, comments, or hidden layers
- [ ] Coordinates rounded (1-2 decimals), redundant groups removed
- [ ] Unique IDs; no `&` unescaped
- [ ] Looks right at 16, 32, 128 and 512 px
- [ ] Works on light and dark backgrounds
- [ ] `svgo --multipass` (if installed) did not change the look (compare renders)
