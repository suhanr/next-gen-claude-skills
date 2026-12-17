# Contributing

Thank you for helping make these skills better. Good contributions are small, focused and tested.

## Ways to help

- **Fix or sharpen a skill**: wrong advice, outdated API, vague trigger description.
- **Add a skill**: a distinct professional role or workflow that Claude benefits from.
- **Report a trigger problem**: include the exact prompt, what loaded, and what you expected.
- **Improve docs, translations, icons**.

## Setup

```bash
git clone https://github.com/suhanr/next-gen-claude-skills.git
cd next-gen-claude-skills
python3 skills/skill-author/scripts/validate_skill.py skills   # must pass
bash scripts/test_helpers.sh                                    # helper scripts tests
```

## Adding a skill

1. Read the [`skill-author`](skills/skill-author/SKILL.md) skill. It is the style guide.
2. Create `skills/<name>/SKILL.md`. The folder name **must equal** `name` in the frontmatter.
   - `name`: lowercase letters, digits, hyphens; max 64; must not contain `claude` or `anthropic`.
   - `description`: max 1024 chars; say what it does **and** "Use when ..." with the words users actually say.
3. Keep `SKILL.md` under ~500 lines. Move depth into `references/` (one level deep).
4. If you add a script or template, **run it** and mention how you verified it. Never commit code you have not executed.
5. Register display data in `scripts/catalog.py` (title, category, icon, tagline, keywords).
6. Rebuild generated files and review the diff:
   ```bash
   pip install markdown pillow
   python3 scripts/build.py          # needs Node + Playwright for PNGs; use --no-png otherwise
   ```
7. Open a pull request using the template.

## Quality bar

- Specific and verifiable beats generic. No filler like "write clean code".
- Version-sensitive facts say how to verify them against official docs.
- No secrets, personal data, or unlicensed content.
- Do not duplicate another skill; link to it instead.
- Never fabricate results, benchmarks or testimonials.

## Commit and PR style

Conventional-ish messages (`feat:`, `fix:`, `docs:`, `chore:`). One logical change per PR. Update `CHANGELOG.md` under *Unreleased*.

## Generated files

`README.md` and everything in `docs/` are generated. Edit `scripts/README.template.md`, `scripts/catalog.py`, `scripts/sitegen.py` or the skills themselves, then rebuild.

## Code of conduct

By participating you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
