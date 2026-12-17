# Community and release files

## Contents
- License chooser
- CONTRIBUTING.md essentials
- SECURITY.md essentials
- Code of Conduct
- Labels
- Release process
- Branch protection

## License chooser
| Goal | License |
|---|---|
| Maximum adoption, simple, permissive | **MIT** |
| Permissive with explicit patent grant | **Apache-2.0** |
| Keep derivatives open (libraries and apps) | GPL-3.0 |
| Keep derivatives open even over a network | AGPL-3.0 |
| Weak copyleft for libraries | MPL-2.0 or LGPL |
| Public domain dedication | CC0 / Unlicense (not ideal for software in all jurisdictions) |
Content and docs can use CC-BY-4.0. Use SPDX identifiers (for example `MIT`) in package metadata. This is not legal advice; for commercial or dual-licensing questions consult a lawyer.

## CONTRIBUTING.md essentials
How to set up the dev environment, run tests and lint, branch and commit conventions, how to propose a change (issue first for big ones), PR checklist, review expectations and timing, how to add the thing the project accepts (for example a new skill), and where to ask questions.

## SECURITY.md essentials
Supported versions, how to report privately (GitHub private vulnerability reporting or an email), what to include, expected response time (for example acknowledge in 3 days), disclosure policy. Never ask reporters to open public issues for vulnerabilities.

## Code of Conduct
Adopt Contributor Covenant 2.1 as-is and set a real enforcement contact. Enforce consistently.

## Labels
`bug`, `enhancement`, `documentation`, `good first issue`, `help wanted`, `question`, `needs-repro`, `breaking-change`, `security`, plus area labels. Use them to auto-generate release notes.

## Release process
1. Update `CHANGELOG.md` (Added, Changed, Fixed, Removed, Security).
2. Bump the version everywhere it lives (package metadata, plugin manifests).
3. Tag: `git tag -a v1.2.0 -m "v1.2.0" && git push origin v1.2.0`.
4. Create the GitHub Release with notes and attach artifacts.
5. Announce where users are (release page, discussions, social).

## Branch protection (default branch)
Require PRs, at least one review, passing status checks, up-to-date branches; disallow force-push and deletion.
