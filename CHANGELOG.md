# Changelog

All notable changes are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [Semantic Versioning](https://semver.org/).

## [3.0.0] - 2026-12-17

### Added
- 17 new skills (43 total): `deep-research-analyst`, `academic-writing-scholar`, `curriculum-lesson-designer`, `learning-coach-tutor`, `business-strategy-analyst`, `startup-finance-modeler`, `pitch-proposal-writer`, `data-wrangling-profiler`, `data-visualization-designer`, `video-editing-ffmpeg`, `video-script-storyboard`, `motion-graphics-video-coder`, `svg-graphics-designer`, `brand-identity-designer`, `web-accessibility-auditor`, `landing-page-conversion-designer`, `localization-i18n-engineer`.
- Executed helpers: `vidtool.sh` (FFmpeg), `render_video.cjs` (HTML to MP4), `svg_to_png.cjs`, `palette.py`, `contrast.py`, `svg_chart.py`, `csv_profile.py`, `unit_economics.py`, `check_locales.py`, all covered by `scripts/test_helpers.sh`.
- Three new domains: Research & Education, Business & Finance, Video, Motion & Graphics.
- 20 bundled open-source plugins under `third-party/`, unmodified with their own licenses (MIT and Apache-2.0), listed in `THIRD_PARTY_NOTICES.md` and exposed as separate plugins in the marketplace.
- Root `install.sh`: one-line install through the `claude` CLI, with a plain-copy fallback (`--core`, `--copy`, `--project`, `--dry-run`, `--list`).

### Changed
- Banner, social preview, skill map, README, website and `llms.txt` regenerated for 43 skills and 9 domains.

## [2.0.0] - 2026-12-17

### Added
- 9 new skills: `skill-author`, `mcp-server-builder`, `coding-agent-configurator`, `prompt-context-engineer`, `api-design-engineer`, `systematic-debugger`, `legacy-modernization-engineer`, `seo-geo-specialist`, `open-source-maintainer`.
- Tested helpers: skill validator, MCP server templates (TypeScript and Python), Claude Code safety hook, prompt eval harness, SEO checker, refactoring hotspot finder, OpenAPI example.
- Claude Code plugin and marketplace manifests (`.claude-plugin/`).
- `scripts/install.sh` and `scripts/package.sh` for Claude Code, Claude.ai and API upload.
- Generated documentation website in `docs/` with one SEO-optimised page per skill, `sitemap.xml`, `robots.txt` and `llms.txt`.
- Brand assets: logo, 26 icons, banner, social preview image and skill map.
- CI that validates every skill and runs the helper tests.
- Contributor docs: CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, issue and PR templates.

### Changed
- **Breaking:** skill folders no longer have numeric prefixes (`01-next-gen-full-stack-engineer` → `next-gen-full-stack-engineer`) so folder names equal skill names.
- README rebuilt from a template with a generated catalog.

## [1.0.0]

### Added
- Initial 17 role-based skills and MIT license.
