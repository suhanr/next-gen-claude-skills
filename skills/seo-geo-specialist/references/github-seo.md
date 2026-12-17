# GitHub repository and Pages SEO

## Contents
- What Google and GitHub search see
- Repository settings
- README that ranks and converts
- GitHub Pages site
- Off-site signals
- Honest expectations

## What Google and GitHub search see
Google indexes public repos (README, file pages, issues, releases) and GitHub Pages sites. GitHub's own search weighs repo name, description, topics and README. The repo page title is `owner/repo: description`, so the **description is your title tag**.

## Repository settings
- **Name**: descriptive and memorable. Keywords help (`claude-skills`), but do not stuff.
- **Description** (max 350 chars, first ~160 matter): `<what> for <audience>: <top benefit>. <count> <thing>s, MIT.`
- **Website**: link to the Pages site or docs.
- **Topics** (up to 20, lowercase, hyphenated): mix broad and specific, for example `claude`, `claude-code`, `claude-skills`, `agent-skills`, `ai-agents`, `anthropic`, `llm`, `prompt-engineering`, `developer-tools`.
- **Social preview**: upload a 1280×640 PNG/JPG (Settings → General → Social preview). It is the image shown when the repo link is shared. The API cannot set it, so do this in the UI.
- Enable Issues and Discussions; add `CONTRIBUTING`, `CODE_OF_CONDUCT`, `SECURITY`, issue and PR templates so the Community Standards checklist is green.
- Create tagged **releases** with notes. They are indexable pages and signal activity.

## README that ranks and converts
1. H1 with primary keyword and a clear value statement, plus a one-sentence subtitle.
2. Badges (license, CI, version, stars) and a hero image with alt text.
3. Install in 10 seconds: one copy-paste command.
4. A table or list of every item with a descriptive link. Each item name is a long-tail keyword.
5. "Why", "How it works", "Examples", FAQ (answer-first, natural questions people search).
6. Contribution and license sections, author, and links to the docs site.
Write for humans first. Natural keyword use in headings and the first paragraph is enough.

## GitHub Pages site
- One unique page per item (title, description, canonical, JSON-LD, install snippet, related items). This is where long-tail queries land.
- `sitemap.xml`, `robots.txt` with `Sitemap:`, `llms.txt`, a 404 page.
- Canonical URLs must match the Pages URL exactly (`https://<user>.github.io/<repo>/`).
- Submit the sitemap in Search Console (verify with an HTML tag or DNS).

## Off-site signals
Links from relevant docs, blog posts, "awesome" lists, directories, Hacker News/Reddit/dev communities (when genuinely useful and following their rules), conference talks, and integrations. Cross-link from your profile README and personal site. Do not buy or trade stars, followers, or links: it violates GitHub's terms and Google's spam policies.

## Honest expectations
New pages typically take days to weeks to be indexed and longer to rank. Competitive head terms ("claude skills") depend on authority you build over time. Aim first for long-tail queries (specific skill names and tasks), where a focused page can win quickly, and track progress in Search Console.
