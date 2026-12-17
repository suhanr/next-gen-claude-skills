# Storyboard and pacing guide

## Contents
- Storyboard table
- Pacing
- Formats and safe areas
- Easing cheat sheet
- Typography and color for video
- QA checklist

## Storyboard table
| # | Time | Visual | On-screen text | Motion | Sound / VO |
|---|---|---|---|---|---|
| 1 | 0.0-2.5 | Dark gradient, logo mark scales in | "Product name" | scale 0.9→1, ease-out | whoosh + soft hit |
| 2 | 2.5-6.0 | 3 feature cards stagger up | "Fast. Safe. Simple." | translateY 40→0, stagger 0.12 s | VO line 1 |
| 3 | 6.0-8.0 | CTA with URL | "Try it free: example.com" | fade + underline draw | music swell, end |

Write the VO first. Time each scene to the words, not the other way round (about 2.5 words per second for clear speech).

## Pacing
- Hook in the first 1 to 2 seconds for short-form. State the benefit immediately.
- One idea per scene; change something on screen at least every 2 to 3 seconds.
- Shorts/Reels/TikTok: 15 to 45 s. Product explainer: 45 to 90 s. Launch film: 60 to 120 s.
- Hold final CTA ≥ 2 s. Leave 0.5 s of silence or tail at the end.
- Reading speed: allow about 0.3 s per word, minimum 1.5 s per line of text.

## Formats and safe areas
| Format | Size | Notes |
|---|---|---|
| YouTube / web | 1920×1080 (16:9) | keep text within central 90% |
| Shorts / Reels / TikTok | 1080×1920 (9:16) | keep top 12% and bottom 20% clear of UI overlays |
| Square feed | 1080×1080 (1:1) | good for LinkedIn/Instagram feed |
| GIF | ≤ 480 px wide, ≤ 12 fps | short loops, small size |
Frame rate: 30 fps default, 60 for fast UI motion, 24 for cinematic feel.

## Easing cheat sheet
```js
const easeOutCubic  = x => 1 - Math.pow(1 - x, 3);        // entrances
const easeInCubic   = x => x * x * x;                     // exits
const easeInOutCubic= x => x < .5 ? 4*x*x*x : 1 - Math.pow(-2*x + 2, 3) / 2;
const easeOutBack   = x => 1 + 2.70158*Math.pow(x-1,3) + 1.70158*Math.pow(x-1,2); // slight overshoot
const lerp = (a, b, x) => a + (b - a) * x;
function mulberry32(a){return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
```

## Typography and color for video
- Min text size about 4% of frame height for body (about 44 px at 1080p), headlines 8 to 12%.
- High contrast (≥ 4.5:1), avoid thin weights on busy backgrounds, add a subtle scrim behind text on images.
- 2 fonts maximum. Bengali, Arabic and other complex scripts need a font that supports them and a renderer that shapes text correctly (Chromium does).
- Keep a palette of 1 brand color, 1 accent, 2 neutrals.

## QA checklist
- [ ] Duration, resolution, fps match the brief (`ffprobe`).
- [ ] Sampled frames at start, each scene change and end look right.
- [ ] No text clipped at the target aspect ratio.
- [ ] Audio levels sane (about -16 LUFS for web), no clipping.
- [ ] File size and codec suit the platform (H.264 + AAC, `+faststart`).
