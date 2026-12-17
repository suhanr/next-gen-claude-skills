# SEO audit checklist

## Contents
- Crawl and index
- Site-level files
- Page-level
- Structured data
- Performance
- International
- Monitoring

## Crawl and index
- [ ] Key pages return `200`, not soft-404, not redirect chains (max one hop).
- [ ] `robots.txt` does not block important paths or assets. Contains `Sitemap:` line.
- [ ] No unintended `noindex` (meta robots or `X-Robots-Tag`).
- [ ] One canonical host and protocol: `http` → `https`, `www` ↔ apex redirect with `301`.
- [ ] Important pages are within ~3 clicks of the home page and linked in plain `<a href>`.
- [ ] Content is present in initial HTML (or SSR/prerender) for JS-heavy sites.
- [ ] Custom `404` page returns status 404.

## Site-level files
```text
# robots.txt
User-agent: *
Allow: /
Sitemap: https://example.com/sitemap.xml
```
```xml
<!-- sitemap.xml: canonical URLs only, absolute, accurate lastmod -->
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://example.com/</loc><lastmod>2026-01-15</lastmod></url>
</urlset>
```
- [ ] Sitemap contains only indexable `200` canonical URLs, under 50,000 URLs / 50 MB per file.
- [ ] Submitted in Google Search Console and Bing Webmaster Tools.

## Page-level
- [ ] Unique `<title>` (≈ 50-60 chars) and meta description (70-160).
- [ ] Exactly one `<h1>`; headings do not skip levels.
- [ ] `<html lang>` set; viewport meta present.
- [ ] Self-referencing `<link rel="canonical">`.
- [ ] Open Graph + Twitter card tags with a 1200×630 image.
- [ ] Images: descriptive `alt`, modern formats, explicit `width`/`height`, lazy-load below the fold.
- [ ] Internal links with descriptive anchors; no orphan pages.
- [ ] Outbound links to authoritative sources; `rel="nofollow"`/`sponsored`/`ugc` where appropriate.

## Structured data
- [ ] JSON-LD parses and matches visible content.
- [ ] Passes Rich Results Test (eligibility) and Schema Markup Validator (syntax).
- [ ] Core entities: `Organization` or `Person`, `WebSite`, and page-type specific schema.
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareSourceCode",
  "name": "Next-Gen Claude Skills",
  "codeRepository": "https://github.com/OWNER/REPO",
  "programmingLanguage": "Markdown",
  "license": "https://opensource.org/license/mit",
  "author": { "@type": "Person", "name": "Author Name" }
}
</script>
```

## Performance
- [ ] LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 on field data (CrUX/Search Console), not only lab tests.
- [ ] Compress and cache static assets, serve over HTTP/2+ with a CDN.
- [ ] No render-blocking third-party scripts above the fold.

## International
- [ ] `hreflang` pairs are reciprocal and include `x-default` when using localized pages.
- [ ] Localized content is translated for intent, not machine-copied.

## Monitoring
- [ ] Search Console property verified, sitemap submitted, coverage errors triaged weekly.
- [ ] Track impressions, clicks, CTR and average position per query/page, not single-keyword rank snapshots.
- [ ] Change log of SEO edits with dates to attribute results.
