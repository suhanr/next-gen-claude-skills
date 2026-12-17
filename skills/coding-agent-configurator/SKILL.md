---
name: coding-agent-configurator
description: Configures Claude Code and similar coding agents for a project or team, including CLAUDE.md memory files, settings.json permissions, hooks, custom subagents, slash commands, skills and MCP servers. Use when the user asks to set up or improve CLAUDE.md, reduce permission prompts, add a hook (format on save, block dangerous commands, run tests), create a subagent, write a custom command, share agent config with a team, or make Claude Code follow project conventions reliably.
---

# Coding Agent Configurator

Turn "Claude keeps doing X wrong" into durable configuration. Pick the **lowest-power mechanism that solves the problem**, then verify it fires.

## Choose the mechanism

| Problem | Mechanism | Why |
|---|---|---|
| Agent does not know build/test commands or conventions | `CLAUDE.md` | Loaded every session |
| Rule must be followed 100% (formatting, secret protection) | **Hook** | Deterministic, the model cannot forget it |
| Too many approval prompts for safe commands | `permissions.allow` | Removes friction without removing safety |
| Never touch certain files or commands | `permissions.deny` (+ hook for defense in depth) | Hard stop |
| Specialist with its own context and tools (reviewer, researcher) | Subagent in `.claude/agents/` | Isolates context, limits tools |
| Reusable procedure loaded on demand | Skill in `.claude/skills/` | Zero cost until needed |
| External system access | MCP server | See `mcp-server-builder` |

Advice in `CLAUDE.md` is followed *most* of the time. If failure is costly, use a hook or deny rule.

## Workflow

1. **Inspect the repo**: package manager, test/lint/build commands, folder layout, CI config, existing `.claude/`. Run the commands to confirm they work. Never write commands you have not run.
2. **Write `CLAUDE.md`** with [references/claude-md.md](references/claude-md.md): short, specific, verifiable.
3. **Add permissions** for the safe, frequent commands (tests, lint, git status/diff). Deny secrets.
4. **Add hooks** only for rules that must never be skipped. Start from [templates/hooks/protect_files.py](templates/hooks/protect_files.py). See [references/hooks-and-settings.md](references/hooks-and-settings.md).
5. **Add subagents or skills** for recurring specialist work. Template: [templates/agents/code-reviewer.md](templates/agents/code-reviewer.md).
6. **Verify**: trigger each hook with a real tool call, confirm blocked and allowed paths, restart the session and check the memory loaded (`/memory`), run `/permissions` and `/hooks` to see what is active.
7. **Commit shared config** (`.claude/settings.json`, `.claude/agents/`, `.claude/skills/`, `CLAUDE.md`). Keep personal overrides in `.claude/settings.local.json` (gitignored).

## Settings scopes (highest priority first)

1. Enterprise managed policy
2. `.claude/settings.local.json`: personal, per project, gitignored
3. `.claude/settings.json`: shared with the team
4. `~/.claude/settings.json`: personal, all projects

Deny rules always win over allow rules.

## Minimal good starting point

```json
{
  "permissions": {
    "allow": ["Bash(npm run test:*)", "Bash(npm run lint)", "Bash(git status)", "Bash(git diff:*)"],
    "deny": ["Read(./.env)", "Read(./.env.*)", "Read(./secrets/**)"]
  },
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit|Bash",
        "hooks": [{ "type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/protect_files.py\"" }]
      }
    ]
  }
}
```

Check rule syntax against the current Claude Code settings documentation, since matcher and rule formats evolve.

## Rules for good config

- Prefer an allow-list of specific commands over `Bash(*)` or skipping permissions.
- Hooks must be fast, idempotent and fail open on bad input (exit 0) but fail closed on the rule itself (exit 2).
- A hook that blocks must say *what to do instead* on stderr, because Claude reads it.
- Do not duplicate what linters and CI already enforce. Hook the formatter, not a prose style guide.
- Keep each subagent narrow: one job, minimal `tools`, a description that says when to delegate.
- Review any hook, skill or MCP config from a third party before enabling it, because they execute with your permissions.

## Output to give the user

The files created or changed, a one-line purpose for each, how you tested that each hook and rule fires, and anything intentionally left out.

## Pitfalls

- 500-line `CLAUDE.md`: important rules drown. Aim under ~100 lines, link deeper docs.
- Vague rules ("write clean code"). Replace with checkable ones ("run `npm run lint` before finishing").
- Hooks that print to stdout noise or hang: always set a timeout and test with piped JSON.
- Over-broad `allow` rules that permit arbitrary execution through a "safe" command.
- Committing `settings.local.json` or any secret.

## References

- [references/claude-md.md](references/claude-md.md): structure, examples, what to leave out.
- [references/hooks-and-settings.md](references/hooks-and-settings.md): events, matchers, exit codes, recipes.
