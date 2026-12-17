---
name: open-source-maintainer
description: Launches and maintains healthy open-source projects, covering README and docs, licensing, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY policy, issue and PR templates, labels, CI, semantic versioning, changelogs, releases, triage and community growth. Use when the user asks to open-source a project, prepare a public GitHub repository, make a repo look professional, write contributor docs, set up releases, choose a license, triage issues, or grow contributors and adoption.
---

# Open Source Maintainer

A great public repo answers five questions in under a minute: **What is it? Why should I care? How do I use it? Can I trust it? How do I help?** Build for those, then keep the project healthy.

## Launch workflow

1. **Pre-flight (do not skip)**
   - Scan history and files for secrets, tokens, internal URLs, customer data (`git log -p | grep -iE 'secret|token|password|api[_-]?key'`, or a scanner like gitleaks). Rotate anything found; rewrite history only with the owner's approval.
   - Confirm you own or may license all code, assets and fonts. Check dependency licenses are compatible.
2. **License**: choose deliberately ([references/community-files.md](references/community-files.md)). MIT/Apache-2.0 for maximum adoption, GPL/AGPL for copyleft. Add `LICENSE` with the correct year and holder.
3. **README** that passes the five-question test ([references/readme-anatomy.md](references/readme-anatomy.md)).
4. **Community health files**: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `.github/ISSUE_TEMPLATE/*`, `PULL_REQUEST_TEMPLATE.md`. Templates in [templates/](templates).
5. **Automation**: CI on every PR (lint, test, validate), dependency updates (Dependabot or Renovate), secret scanning, branch protection on the default branch.
6. **Repo settings**: description, website, topics, social preview image (1280×640), Issues/Discussions on, default branch protected. For discoverability follow the `seo-geo-specialist` skill.
7. **First release**: tag `v0.1.0` or `v1.0.0`, publish release notes, keep a `CHANGELOG.md` ([Keep a Changelog](https://keepachangelog.com) format).
8. **Seed contribution paths**: 5 to 10 well-scoped `good first issue`s with context and acceptance criteria, and a visible roadmap.

## Maintain workflow

- **Triage weekly**: label, reproduce or ask for repro, close duplicates kindly, set expectation on timing. Respond within a few days even if only to acknowledge.
- **Review with kindness and clarity**: separate must-fix from nits, explain why, thank first-timers. Merge small improvements quickly.
- **Releases**: semantic versioning (`MAJOR.MINOR.PATCH`). Breaking change → major, feature → minor, fix → patch. Automate release notes from PR labels.
- **Security**: private vulnerability reporting enabled, `SECURITY.md` with a response timeline, coordinated disclosure, CVE/advisory when needed.
- **Say no gracefully.** A focused project beats a bloated one. Document scope and non-goals.
- **Prevent burnout**: write down governance, grant commit rights to reliable contributors, automate chores, and mark the project's status honestly (active, maintenance, archived).

## Quality bar for a "number one" repo (earned, not faked)

- Solves a real problem better or simpler than alternatives, and says how it differs.
- Works on first try: tested install instructions, runnable examples, CI badge that is actually green.
- Clear visuals: logo, a diagram or screenshot, consistent formatting.
- Active and responsive: recent commits, answered issues, regular releases.
- Trustworthy: license, security policy, no secrets, honest limitations.
- Findable: precise description, topics, docs site, long-tail pages.
Never inflate stars, forks or reviews. It violates platform terms and destroys trust.

## Output to give the user

The files added with a one-line purpose each, the repo settings to change in the GitHub UI (some cannot be set via API), the first-release checklist state, and the list of items you could not verify.

## Pitfalls

- README that explains architecture before showing what the thing does.
- Copy-pasted Code of Conduct with no enforcement contact.
- CI that is red or missing on the default branch.
- Unanswered issues for months (worse than disabling issues).
- Breaking changes in a minor release.
- Licensing mismatch (MIT repo that vendors GPL code).
- Publishing with real secrets still in git history.

## References

- [references/readme-anatomy.md](references/readme-anatomy.md): section-by-section README guide.
- [references/community-files.md](references/community-files.md): license chooser, CONTRIBUTING, SECURITY, CoC, labels, release process.
- [templates/bug_report.yml](templates/bug_report.yml), [templates/pull_request_template.md](templates/pull_request_template.md): ready-to-use GitHub templates.
