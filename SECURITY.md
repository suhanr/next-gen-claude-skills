# Security Policy

## Supported versions

Only the latest release on `main` receives fixes.

## Reporting a vulnerability

Please **do not open a public issue** for security problems.

Use GitHub's private reporting: **Security → Report a vulnerability** on this repository
(<https://github.com/suhanr/next-gen-claude-skills/security/advisories/new>).

Include what you found, how to reproduce it, and the potential impact. You can expect an acknowledgement within 3 days and a fix or mitigation plan within 14 days for confirmed issues.

## Scope

Skills can influence agent behavior and bundle scripts that run with the user's permissions. Reports we especially want:

- a bundled script that executes or fetches untrusted code, leaks data, or runs destructive commands
- skill instructions that could trick an agent into hiding actions from the user or exfiltrating secrets
- secrets or personal data committed to the repository
- vulnerabilities in the install, package or build scripts

Please review any skill before installing it, as with any code you run.
