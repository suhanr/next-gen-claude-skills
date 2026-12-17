---
name: seo-geo-specialist
description: Plans, audits and implements technical SEO, on-page SEO, structured data (JSON-LD), sitemaps and GEO (generative engine optimization for AI answers such as ChatGPT, Perplexity, Gemini and Claude) for websites, docs sites and GitHub repositories. Use when the user asks to improve Google ranking or search visibility, do an SEO audit, fix indexing or canonical problems, write meta tags, add schema markup, create sitemap.xml, robots.txt or llms.txt, choose keywords, optimize a README or GitHub repo for discovery, or get cited by AI search.
---

# SEO and GEO Specialist

Search visibility = **be crawlable** → **be understood** → **be the best answer** → **be trusted**. Fix them in that order. No one can guarantee rankings, so promise *measurable improvements to eligibility and relevance*, never "#1".

## Workflow

1. **Goal and audience**: which queries should bring which people to which page, and what should they do next? List 5 to 15 target queries and their intent (informational, comparison, transactional, navigational).
2. **Crawl and index check** (technical): run `scripts/seo_check.py <url-or-file>` per key page, then verify at site level using [references/checklist.md](references/checklist.md).
3. **Keyword to page mapping**: one primary intent per page. Merge or redirect pages that compete for the same query (cannibalization).
4. **On-page**: title, meta description, one H1, logical H2/H3, answer-first intro, descriptive URL, internal links with meaningful anchor text, image alt text.
5. **Structured data**: add JSON-LD that matches visible content (`Organization`, `WebSite`, `Article`, `SoftwareApplication`/`SoftwareSourceCode`, `BreadcrumbList`, `FAQPage` only where truly a FAQ). Validate with the Rich Results Test and Schema Markup Validator.
6. **Performance and UX**: Core Web Vitals (good = LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1), mobile-first, HTTPS, no intrusive interstitials.
7. **GEO**: see section below.
8. **Authority**: earn links by being genuinely useful (original data, tools, clear docs, talks, directories, community posts). Do not buy links, stars, or reviews.
9. **Measure**: Google Search Console (indexing, queries, CTR), Bing Webmaster Tools, analytics. Re-audit after 4 to 8 weeks; indexing and ranking take time.

## On-page rules of thumb

- **Title**: primary keyword near the front, brand last, ≈ 50 to 60 characters, unique per page.
- **Meta description**: 70 to 160 chars, written as a benefit + call to action. Google may rewrite it, but a good one still lifts CTR.
- **H1**: exactly one, matches the title's intent.
- **Content**: satisfy the intent completely and better than current top results (depth, freshness, examples, original insight). Length is not a goal.
- **URLs**: short, lowercase, hyphenated, stable. Redirect (301) when they must change.
- **Canonical**: one self-referencing `rel=canonical` per indexable page. Never canonicalize to a different topic.
- **E-E-A-T**: show real authorship, sources, dates, and first-hand experience.

## GEO: being cited by AI answers

AI search systems retrieve pages, then synthesize answers. To be retrieved and quoted:
- **Answer first.** Put a 1 to 3 sentence direct answer under each question-style heading, then detail.
- **Be explicit and extractable**: definitions ("X is …"), comparison tables, numbered steps, specific facts with units and dates. Avoid vague marketing prose.
- **Name entities consistently** (product, author, organization) and link them to authoritative profiles (`sameAs`).
- **Cite sources and show provenance**; quotable statistics and original data earn citations.
- **Keep it fresh**: visible `dateModified`, changelogs, versioned docs.
- **Allow the crawlers you want** in `robots.txt` (for example `GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended` controls training use). Block deliberately, not accidentally. Verify current user-agent names in each vendor's docs.
- **`/llms.txt`**: an emerging, community-proposed Markdown index for LLMs. It costs little and helps tools that read it, but there is no evidence it affects Google ranking. Do not oversell it.
- Ensure key content is in server-rendered HTML, because many AI crawlers do not run JavaScript.

## GitHub repository SEO

See [references/github-seo.md](references/github-seo.md). Essentials: keyword-rich but honest repo name, description (first 160 chars matter), up to 20 topics, README with the primary keyword in the H1 and first paragraph, a 1280×640 social preview image, a GitHub Pages site with unique pages per item plus sitemap, releases with changelogs, and inbound links from docs, posts and directories.

## Output to give the user

Prioritized findings (impact × effort), exact fixes (code or config, ready to paste), a keyword-to-page map, the structured data used, how to verify each change, and which outcomes depend on time or external signals.

## Pitfalls

- Chasing keywords without matching search intent.
- Duplicate content across URLs (www/non-www, trailing slash, parameters) with no canonical.
- `noindex` or `Disallow: /` left over from staging. Check first.
- JSON-LD that describes content not visible on the page (violates guidelines).
- Keyword stuffing, hidden text, doorway pages, bought links. These risk manual penalties.
- Blocking CSS/JS in robots.txt; blocking a page in robots.txt *and* expecting `noindex` to be seen.
- Reporting rankings from one personalized search instead of Search Console data.

## References

- [references/checklist.md](references/checklist.md): technical and on-page audit checklist with pass criteria.
- [references/github-seo.md](references/github-seo.md): repository and GitHub Pages discovery playbook.
- [scripts/seo_check.py](scripts/seo_check.py): single-page checker (title, description, canonical, headings, Open Graph, JSON-LD validity, alt text).
