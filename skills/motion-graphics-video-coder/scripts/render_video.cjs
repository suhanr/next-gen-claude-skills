#!/usr/bin/env node
// Deterministic HTML -> MP4 renderer for code-made motion graphics.
//
//   node render_video.cjs <page.html> <out.mp4> [--fps 30] [--duration 5] [--width 1920] [--height 1080] [--scale 1] [--crf 18]
//
// Contract: the page must define `window.renderFrame(t)` that draws the scene at time `t`
// (seconds) synchronously and deterministically. No CSS animations, no setTimeout, no
// Date.now(), no Math.random() without a seed: the renderer owns time, so output is
// frame-exact and repeatable. Optionally the page can define `window.__ready` (a Promise) to
// wait for fonts/images before the first frame.
//
// Requires: Node, `npm i playwright` (or a global playwright), ffmpeg on PATH.
const { spawn } = require("child_process");
const path = require("path");

function arg(name, def) {
  const i = process.argv.indexOf("--" + name);
  return i > -1 ? Number(process.argv[i + 1]) : def;
}

async function main() {
  const [, , input, output] = process.argv;
  if (!input || !output || input.startsWith("--")) {
    console.error("usage: render_video.cjs <page.html> <out.mp4> [--fps N] [--duration S] [--width W] [--height H] [--scale K] [--crf N]");
    process.exit(2);
  }
  const fps = arg("fps", 30), duration = arg("duration", 5);
  const width = arg("width", 1920), height = arg("height", 1080);
  const scale = arg("scale", 1), crf = arg("crf", 18);
  const frames = Math.round(fps * duration);

  const { chromium } = require("playwright");
  const browser = await chromium.launch({ args: ["--force-color-profile=srgb"] });
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: scale });
  await page.goto("file://" + path.resolve(input));
  await page.evaluate(() => (document.fonts ? document.fonts.ready : null));
  await page.evaluate(() => window.__ready || null);
  const ok = await page.evaluate(() => typeof window.renderFrame === "function");
  if (!ok) throw new Error("page must define window.renderFrame(t)");

  const ff = spawn("ffmpeg", [
    "-hide_banner", "-loglevel", "error", "-y",
    "-f", "image2pipe", "-framerate", String(fps), "-c:v", "mjpeg", "-i", "pipe:0",
    "-vf", `scale=${width}:${height}:flags=lanczos,format=yuv420p`,
    "-c:v", "libx264", "-preset", "medium", "-crf", String(crf), "-movflags", "+faststart", output,
  ], { stdio: ["pipe", "inherit", "inherit"] });
  const done = new Promise((res, rej) => { ff.on("close", c => (c === 0 ? res() : rej(new Error("ffmpeg exited " + c)))); });

  for (let i = 0; i < frames; i++) {
    const t = i / fps;
    await page.evaluate(t => window.renderFrame(t), t);
    const buf = await page.screenshot({ type: "jpeg", quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once("drain", r));
    if (i % fps === 0) process.stderr.write(`\rframe ${i + 1}/${frames}`);
  }
  ff.stdin.end();
  await done;
  await browser.close();
  process.stderr.write(`\rrendered ${frames} frames -> ${output}\n`);
}
main().catch(e => { console.error(e.message); process.exit(1); });
