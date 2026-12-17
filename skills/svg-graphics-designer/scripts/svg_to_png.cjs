#!/usr/bin/env node
// Render an SVG (or HTML) file to PNG with Chromium so you can *look* at your work.
//   node svg_to_png.cjs <in.svg> <out.png> [width=1024] [--transparent]
// Requires Node + playwright. Height follows the SVG's aspect ratio.
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");
(async () => {
  const [, , input, output, w = "1024"] = process.argv;
  if (!input || !output) { console.error("usage: svg_to_png.cjs <in.svg> <out.png> [width] [--transparent]"); process.exit(2); }
  const transparent = process.argv.includes("--transparent");
  const svg = fs.readFileSync(input, "utf8");
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: +w, height: +w }, deviceScaleFactor: 1 });
  const html = `<!doctype html><meta charset="utf-8"><style>html,body{margin:0;background:${transparent ? "transparent" : "#fff"}}
  svg{display:block;width:${+w}px;height:auto}</style>${svg.replace(/<\?xml[^>]*>/, "")}`;
  await page.setContent(html);
  const box = await page.evaluate(() => { const r = document.querySelector("svg").getBoundingClientRect(); return { w: Math.ceil(r.width), h: Math.ceil(r.height) }; });
  await page.setViewportSize({ width: box.w, height: box.h });
  await page.screenshot({ path: output, omitBackground: transparent, clip: { x: 0, y: 0, width: box.w, height: box.h } });
  await browser.close();
  console.log(`wrote ${path.resolve(output)} (${box.w}x${box.h})`);
})().catch(e => { console.error(e.message); process.exit(1); });
