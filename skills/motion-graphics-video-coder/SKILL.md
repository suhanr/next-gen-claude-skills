---
name: motion-graphics-video-coder
description: Creates motion graphics, animated explainers, title cards, logo stings, social clips, data-viz animations and product videos as code with HTML/CSS/SVG/Canvas, rendered deterministically to MP4 with Playwright and ffmpeg (or Remotion, GSAP, three.js). Use when the user asks Claude to make an animated video, motion graphic, kinetic typography, intro/outro, lower third, animated chart, launch video or video from a script without After Effects, or to render an HTML animation to MP4 or GIF.
---

# Motion Graphics Video Coder

Make video the way a programmer would: a scene is a **pure function of time**, `renderFrame(t)`. A renderer steps `t` frame by frame, screenshots each frame and pipes them to ffmpeg. Result: frame-exact, repeatable, versionable video with no timeline software.

## Why this approach

- Deterministic: same code, same pixels. Easy to tweak one number and re-render.
- Uses skills Claude is strong at (HTML, CSS, SVG, canvas) and any web font, gradient, filter or chart library.
- Scales: parameterize text, colors and data to batch-produce variants.

## Workflow

1. **Brief**: purpose, audience, platform (16:9 YouTube, 9:16 Shorts/Reels, 1:1 feed), duration, brand colors and fonts, voice-over or music. Default 1920×1080 at 30 fps; 9:16 is 1080×1920.
2. **Storyboard** before code: a table of scenes with start time, duration, on-screen text, motion and sound ([references/storyboard.md](references/storyboard.md)). Keep to one idea per scene, 2 to 4 seconds each.
3. **Build the scene** from [templates/title-card.html](templates/title-card.html). Rules below.
4. **Preview** by calling `renderFrame(t)` for a few key times and screenshotting them. Check text fit, safe margins (keep important content inside the central 90%) and contrast.
5. **Render**:
   ```bash
   node scripts/render_video.cjs scene.html out.mp4 --fps 30 --duration 8 --width 1920 --height 1080
   ```
   Test at 1280×720 first (about 4× faster), then render final quality (`--crf 16`).
6. **Add sound** (see below), export variants (vertical, GIF) with the `video-editing-ffmpeg` skill, and verify with `ffprobe` (duration, size, frame count) and by viewing sampled frames.

## Scene rules (this is what makes it work)

- `window.renderFrame(t)` must be **synchronous and pure**. Everything visible derives from `t`.
- **Forbidden:** CSS transitions/animations, `setTimeout`, `requestAnimationFrame` loops, `Date.now()`, unseeded `Math.random()`. The renderer owns time.
- Build helpers once: `clamp`, `ease` (easeOutCubic/easeInOut), `seg(t, start, dur)` → 0..1 progress, `lerp`, and a seeded PRNG (mulberry32) for particles.
- **Stagger** with offsets (`seg(t, 0.2 + i * 0.08, 0.6)`), animate **transform and opacity** (not layout), and give every element an entrance and an exit.
- Use **ease-out for entrances, ease-in for exits**, never linear for UI motion. Typical durations: 0.3 to 0.8 s per element; hold key text ≥ 1.5 s so it can be read.
- Load fonts and images before frame 0: set `window.__ready = document.fonts.ready.then(...)` for assets. Prefer system or locally bundled fonts for repeatability.
- Layout in `vw`/`vh` or a fixed 1920×1080 design size scaled with CSS so one scene works at any resolution.
- Colors from the brand palette; check contrast (the `web-accessibility-auditor` skill has a checker).

## Sound and music

Silent video is fine for social, but sound lifts perceived quality. Use only audio you have rights to (your own, CC0, or properly licensed). Mix and attach with ffmpeg:

```bash
ffmpeg -y -i out.mp4 -i music.mp3 -filter_complex "[1:a]volume=0.25,afade=t=out:st=7:d=1[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -shortest final.mp4
```

Sync hits to visual events by computing event times in the same scene code and exporting them as a cue list.

## Alternative engines (choose by need)

| Need | Use |
|---|---|
| Simple scenes, no build step, full control | This HTML + `render_video.cjs` approach |
| React components, reusable compositions, audio tracks, cloud rendering | Remotion (check its license terms for commercial use) |
| Rich timelines and easing | GSAP driven by `renderFrame(t)` via `timeline.time(t)` |
| 3D | three.js, advance the scene by `t` inside `renderFrame` |
| Data charts | D3/SVG, compute all positions from `t` |
Verify the current docs and licensing of any engine before building on it.

## Output to give the user

The scene HTML, the exact render command, the MP4 (and GIF or vertical cut if asked), a table of scene timings, and what you verified (duration, resolution, frame count, sampled frames viewed). State if audio was not added or checked.

## Pitfalls

- Using CSS animations: they run on wall-clock time, so frames are wrong or identical.
- Text overflowing at another aspect ratio. Test each target size.
- Rendering at 4K first. Iterate small, render big once.
- Heavy blur or huge shadows: slow frames. Pre-render or simplify.
- Unlicensed music or fonts in a public video.
- Fonts not loaded at frame 0 causing a flash of fallback font.

## References

- [references/storyboard.md](references/storyboard.md): storyboard table, pacing guide, formats and safe areas, easing cheat sheet.
- [scripts/render_video.cjs](scripts/render_video.cjs): the renderer, tested (120 frames at 30 fps encoded to a valid H.264 MP4).
