---
name: skill-author
description: Designs, writes, tests, validates and packages high-quality Agent Skills (SKILL.md) for Claude and other coding agents, including trigger-ready descriptions, progressive disclosure, bundled scripts and evaluation prompts. Use when the user asks to create a skill, write or improve a SKILL.md, fix a skill that does not trigger, package skills as a plugin or zip, review skill quality, or decide between a skill, CLAUDE.md, subagent, hook or MCP server.
---

# Skill Author

Build skills that Claude actually discovers, loads at the right moment and follows correctly. A skill is onboarding material for a capable colleague who lacks your context. It is not a prompt dump.

## 1. Decide if a skill is the right tool

| Need | Use |
|---|---|
| Facts every session needs (build commands, conventions) | `CLAUDE.md` |
| A repeatable procedure or domain expertise loaded only when relevant | **Skill** |
| Isolated context, parallel work, restricted tools | Subagent |
| Something that must happen every time, deterministically | Hook |
| Access to an external system or live data | MCP server |

If the knowledge is needed in 100% of sessions, a skill adds a loading step for nothing. Put it in `CLAUDE.md`.

## 2. Anatomy

```text
skill-name/
├── SKILL.md            # required: frontmatter + instructions (target < 500 lines)
├── references/         # deep docs, loaded only when SKILL.md points to them
├── scripts/            # deterministic helpers Claude runs instead of rewriting
└── assets/             # templates and static files used in output
```

Frontmatter rules (enforced by `scripts/validate_skill.py`):
- `name`: lowercase letters, digits, hyphens. Max 64 chars. Must equal the folder name. Must not contain `claude` or `anthropic` (reserved by the platform).
- `description`: non-empty, max 1024 chars, no XML/HTML tags, written in third person.

## 3. Write the description first: it is the trigger

Claude sees only `name` + `description` of every installed skill until one is chosen. A weak description means the skill never fires.

Formula: **what it does** + **"Use when ..."** + the exact words users say.

```yaml
# Weak
description: Helps with databases.

# Strong
description: Designs relational schemas, writes and reviews migrations, tunes slow SQL with EXPLAIN plans. Use when the user mentions Postgres/MySQL schema design, migrations, indexes, slow queries, N+1, deadlocks or data modeling.
```

Checklist: concrete verbs, real tool and file names, the user's likely phrasing, and no marketing adjectives. If the skill under-triggers, add the missing user phrasing. If it over-triggers, add a boundary sentence ("Not for X; use Y").

## 4. Progressive disclosure

1. Metadata (always loaded): ~100 tokens. Keep it sharp.
2. `SKILL.md` body (loaded on trigger): the workflow, decision rules, output format.
3. `references/` and `scripts/` (loaded or executed on demand): link them from SKILL.md with one sentence on when to read each.

Rules: keep references **one level deep** (SKILL.md → file, never file → file). Add a table of contents to any reference over ~100 lines. Prefer a script over prose when the step is mechanical, because the script's code never has to enter context, only its output.

## 5. Write instructions that work

- **Match freedom to fragility.** Fragile or destructive steps get exact commands. Judgment calls get principles plus reasons.
- **Explain why**, not just "ALWAYS/NEVER". Models generalize from reasons.
- **One default, one escape hatch.** Do not list five libraries. Pick one and say when to deviate.
- **Concrete output templates** beat descriptions of output.
- **No time-sensitive claims** ("before August 2026 use ..."). Put legacy notes in a clearly marked section.
- **Use forward slashes** in paths and consistent terminology throughout.
- Do not restate what Claude already knows (what a REST API is). Spend tokens on your project's decisions and non-obvious traps.

## 6. Build and test loop (evaluation first)

1. Run 3 to 5 realistic prompts **without** the skill. Write down exactly where the result is wrong or slow. These gaps are the skill's job.
2. Write the minimal SKILL.md that closes those gaps.
3. Re-run the same prompts with the skill installed. Compare. Also run 2 prompts that should *not* trigger it.
4. Read the transcript, not only the output. Look for skipped steps, ignored references, repeated re-derivation, and files read in a surprising order.
5. Revise. Re-test with a smaller and a larger model if you can. Stop when changes no longer move results.

Keep the prompts in `references/evals.md` or `evals/` so regressions are catchable. See [references/evaluation.md](references/evaluation.md) for the template.

## 7. Validate and package

```bash
python3 scripts/validate_skill.py path/to/skill-or-skills-root
```

Packaging targets:
- **Claude Code (personal):** copy the folder to `~/.claude/skills/<name>/`.
- **Claude Code (project):** `.claude/skills/<name>/`, committed so the team shares it.
- **Plugin / marketplace:** put skills under `skills/` and add `.claude-plugin/plugin.json`. See [references/packaging.md](references/packaging.md).
- **Claude.ai / API upload:** zip the skill folder so the folder itself is at the zip root, then upload in Settings → Capabilities (or the Skills API).

## 8. Security review before sharing

Skills can run code and shape agent behavior. Read every bundled script. Reject network calls to unknown hosts, obfuscated code, and instructions that tell the agent to hide actions from the user. Never put secrets in a skill.

## Deliverables

A folder that passes the validator, a description tuned against real prompts, a short evals file, and a one-paragraph note on how to install it.

## Anti-patterns

- A 900-line SKILL.md that front-loads everything.
- Vague name (`helper`, `utils`) or description with no "Use when".
- References that link to other references.
- Instructions that duplicate `CLAUDE.md` or the model's defaults.
- Shipping without testing a prompt that *should not* trigger it.

Templates: [assets/SKILL.template.md](assets/SKILL.template.md).
