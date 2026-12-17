# Changelog

All notable changes are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [Semantic Versioning](https://semver.org/).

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
