// Render an HTML file to PNG with Playwright (Chromium).
// Usage: node render_png.cjs <in.html> <out.png> <width> <height> [scale=2]
const { chromium } = require("playwright");
const path = require("path");
(async () => {
  const [, , input, output, w, h, scale = "2"] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage({
    viewport: { width: +w, height: h === "auto" ? 800 : +h },
    deviceScaleFactor: +scale,
  });
  await page.goto("file://" + path.resolve(input));
  await page.evaluate(() => document.fonts && document.fonts.ready);
  const height = h === "auto"
    ? await page.evaluate(() => Math.ceil(document.querySelector(".wrap").getBoundingClientRect().height))
    : +h;
  if (h === "auto") await page.setViewportSize({ width: +w, height });
  await page.screenshot({ path: output, clip: { x: 0, y: 0, width: +w, height } });
  await browser.close();
})();
