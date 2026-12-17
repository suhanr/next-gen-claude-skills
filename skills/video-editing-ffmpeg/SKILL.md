---
name: video-editing-ffmpeg
description: Edits, converts and optimizes video and audio from the command line with ffmpeg, including trimming, joining, resizing, vertical 9:16 reformatting, compression, loudness normalization, subtitles, GIFs, thumbnails, screen recordings and platform-ready exports. Use when the user asks to cut or merge clips, convert formats, shrink a video, make a Shorts/Reels/TikTok version, add subtitles or captions, extract or replace audio, make a GIF, fix audio levels, batch process videos, or edit video without a GUI.
---

# Video Editing with ffmpeg

Do reliable, repeatable edits with ffmpeg. Inspect first, pick the right tool for the edit, re-encode only when necessary, and verify the result by probing it.

## Workflow

1. **Inspect**: `scripts/vidtool.sh info input.mp4` (duration, codecs, size, fps, audio). Note the target platform and size limits.
2. **Choose lossless vs re-encode.**
   - *Lossless cut/copy* (`-c copy`) is instant but can only cut at keyframes. Use for rough trims.
   - *Re-encode* (`libx264`) for frame-accurate cuts, filters, resizing, or format changes.
3. **Run the recipe** (all tested, see below) or compose a filter graph.
4. **Verify**: probe the output (duration, resolution, streams), and extract a frame or two to look at (`vidtool.sh thumb`). Never assume success from exit code alone for complex graphs.
5. **Deliver** with the exact command used so the edit is reproducible.

## Tested recipes: `scripts/vidtool.sh`

| Task | Command |
|---|---|
| Inspect | `vidtool.sh info in.mp4` |
| Frame-accurate trim | `vidtool.sh trim in.mp4 00:00:05 00:00:12 out.mp4` |
| Vertical 9:16 with blurred fill | `vidtool.sh vertical in.mp4 out.mp4` |
| Resize keeping aspect | `vidtool.sh resize in.mp4 1280 out.mp4` |
| Compress for web | `vidtool.sh compress in.mp4 out.mp4 26` |
| Normalize loudness (-16 LUFS) | `vidtool.sh normalize in.mp4 out.mp4` |
| GIF | `vidtool.sh gif in.mp4 out.gif 12 480` |
| Thumbnail | `vidtool.sh thumb in.mp4 out.jpg 00:00:03` |
| Join clips (any sizes) | `vidtool.sh concat out.mp4 a.mp4 b.mp4 c.mp4` |
| Burn subtitles | `vidtool.sh subs in.mp4 subs.srt out.mp4` |
| Extract audio | `vidtool.sh audio in.mp4 out.mp3` |
| Replace audio | `vidtool.sh mux video.mp4 audio.mp3 out.mp4` |

More recipes (speed changes, crop, overlays, screen recording, chapters, batch loops, hardware encoding) are in [references/cookbook.md](references/cookbook.md).

## Platform export defaults

| Target | Container / codec | Notes |
|---|---|---|
| Web, YouTube, most social | MP4, H.264 (`yuv420p`) + AAC | add `-movflags +faststart`, CRF 18-23 |
| Shorts, Reels, TikTok | 1080×1920, ≤ 60 fps, H.264 + AAC | keep captions inside safe area |
| Email/Slack size limits | CRF 28-30, 720p | `compress` then check size |
| Archive/master | ProRes or CRF 14-16, keep original resolution | keep originals untouched |
| WhatsApp/old devices | H.264 baseline/main, 720p, AAC | `-profile:v main` |
Always set `-pix_fmt yuv420p` for broad playback compatibility.

## Quality and speed knobs

- `-crf`: lower is better quality and larger files (18 near-visually-lossless, 23 default, 28 small).
- `-preset`: `ultrafast`…`veryslow`; slower = smaller file at same quality.
- Put `-ss` **before** `-i` for fast seeking, **after** `-i` for frame-accurate seeking with filters (the `trim` recipe re-encodes so it is accurate).
- Hardware encoders (`h264_nvenc`, `h264_videotoolbox`, `h264_vaapi`) are faster but larger at the same quality. Check availability with `ffmpeg -encoders`.

## Captions and transcripts

ffmpeg burns subtitles but does not transcribe. For transcripts, use a speech-to-text tool (for example Whisper-based tools) to produce `.srt`, review it, then burn or ship as a sidecar. Style burned-in captions with `force_style` (font, size, outline) and keep them within safe areas for vertical video.

## Output to give the user

The output file(s), the exact ffmpeg command or `vidtool.sh` call, a probe of the result (duration, resolution, size), and what you could not verify (for example subjective sync).

## Pitfalls

- Using `-c copy` with filters or non-keyframe cuts: drifting audio or frozen start.
- Forgetting `-pix_fmt yuv420p`: video plays black or fails on some devices.
- Odd dimensions break H.264: use `scale=W:-2`.
- Mixed frame rates/sizes in concat: normalize first (the recipe does).
- Overwriting the original. Always write to a new file.
- Escaping subtitle paths in filter graphs on Windows and with colons (handled in the recipe).
- Copyright: edit only footage you have rights to.

## References

- [references/cookbook.md](references/cookbook.md): additional recipes and flags.
- [scripts/vidtool.sh](scripts/vidtool.sh): the tested helper (all 12 subcommands executed on real media before publishing).
