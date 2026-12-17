# Writing a CLAUDE.md that works

## Contents
- Principles
- Template
- Imports and hierarchy
- What to leave out
- Review checklist

## Principles
- It is loaded into every session, so every line must earn its tokens.
- Specific and verifiable beats aspirational. "Run `pnpm test` before declaring done" beats "test your code".
- Say *why* for non-obvious rules. The model then applies the intent to new cases.
- Describe the project as it is, not how you wish it were.

## Template

```markdown
# <Project name>

<One sentence: what this is and who uses it.>

## Commands
- Install: `pnpm install`
- Dev: `pnpm dev` (http://localhost:3000)
- Test all: `pnpm test` · single file: `pnpm test path/to/file.test.ts`
- Lint + typecheck: `pnpm lint && pnpm typecheck`
- Build: `pnpm build`

## Architecture
- `src/api/`: HTTP handlers, no business logic
- `src/domain/`: pure business rules, no I/O (unit tested)
- `src/infra/`: DB, queues, third-party clients

## Conventions
- TypeScript strict. No `any` without a comment explaining why.
- New endpoints need an integration test in `tests/api/`.
- DB changes go through a migration in `migrations/`, never edit schema by hand.

## Gotchas
- `orders.total` is stored in cents. Format only at the UI boundary.
- CI fails on warnings. Run `pnpm lint` locally first.

## Definition of done
Tests pass, lint and typecheck clean, docs updated if behavior changed.
```

## Imports and hierarchy
- Files load from `~/.claude/CLAUDE.md` (personal), the project root, and parent directories. Nested `CLAUDE.md` files in subfolders load when Claude works there.
- Import other files with `@path/to/file.md` to keep the main file short (for example `@docs/architecture.md`).
- Run `/init` to draft one from the codebase, then edit it by hand. Treat generated output as a first draft.

## What to leave out
- Anything a linter or formatter enforces automatically.
- Long tutorials and API docs (link or import them).
- Secrets, tokens, internal URLs you would not paste in a ticket.
- Rules the model follows by default ("use meaningful names").

## Review checklist
- [ ] Every command was executed and works.
- [ ] A new teammate could build and test using only this file.
- [ ] No rule contradicts another or CI.
- [ ] Under ~100 lines, or split with imports.
