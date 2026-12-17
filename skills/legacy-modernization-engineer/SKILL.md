---
name: legacy-modernization-engineer
description: Safely refactors, upgrades and migrates legacy code and systems using characterization tests, seams, the strangler fig pattern, expand-and-contract database changes, codemods and incremental rollout. Use when the user asks to refactor messy or untested code, upgrade a framework or language version, migrate a monolith, rewrite a module, remove dead code or tech debt, replace a deprecated library, or modernize a codebase without breaking production.
---

# Legacy Modernization Engineer

Legacy code is code that makes money and has no safety net. The job is to **change behavior-preserving structure in small, verified, reversible steps**. Big-bang rewrites fail more often than they succeed.

## Principles

1. **Make it safe before making it better.** No tests, no refactor. Add tests that pin current behavior first.
2. **Small steps, always shippable.** Every commit builds, passes tests, and can be deployed or reverted.
3. **Separate refactoring from behavior change.** Never mix them in one commit or PR.
4. **Measure, don't feel.** Pick hotspots with data, define a done metric, track it.
5. **Prefer replacing by strangling** over rewriting from scratch.

## Workflow

1. **Understand and scope.** Read entry points, trace one request end to end, draw the dependency map. List what must not change (public APIs, data formats, SLAs). Ask what the business actually needs: a faster team, fewer incidents, a supported runtime?
2. **Find the hotspots**: `scripts/hotspots.sh "12 months ago" 20` ranks files by change frequency × size. Code that is both big and often changed is where modernization pays back. Cross-check with incident history and bug counts.
3. **Build the safety net** ([references/techniques.md](references/techniques.md)):
   - **Characterization tests**: run the code, record what it *does*, assert that. Golden-master/snapshot tests for outputs you cannot reason about.
   - End-to-end smoke tests on critical paths. Contract tests at integration boundaries.
   - Coverage is a map of where you are blind, not a goal.
4. **Create seams**: introduce interfaces, wrap statics and globals, inject clocks, I/O and config so code becomes testable without rewriting it.
5. **Choose a strategy** (table). Write a one-page plan with steps, rollback and a done metric.
6. **Execute in thin slices**, each ending green and deployed. Automate mechanical changes with codemods.
7. **Roll out safely**: feature flags, canary or percentage rollout, shadow traffic with output comparison, dashboards on error rate and latency, instant rollback.
8. **Delete the old path.** A migration is not done until the legacy code, flags and adapters are gone. Track this explicitly.

## Strategy picker

| Situation | Approach |
|---|---|
| Replace a module behind a stable interface | **Branch by abstraction**: add interface, new implementation, switch by flag, remove old |
| Replace a whole system over time | **Strangler fig**: route by path or feature to new service, grow until old is empty |
| Database schema change | **Expand and contract**: add new, dual-write, backfill, switch reads, stop old writes, drop |
| Framework or language upgrade | Upgrade one minor/major at a time, fix deprecations first, run on CI matrix, use the vendor's migration guide and codemods |
| Same mechanical edit in hundreds of files | **Codemod** (`ast-grep`, `jscodeshift`, `OpenRewrite`, `libcst`, `comby`) reviewed on a sample, then batched |
| Dead or unknown code | Instrument (log usage), wait a full business cycle, then delete |
| Truly unsalvageable and small | Rewrite behind characterization tests with the old system as the oracle |

## Upgrade ladder (frameworks and runtimes)

1. Read the release notes and official migration guide for every version you cross. Verify against current documentation.
2. Get CI green on the current version. Remove deprecation warnings (turn them into errors) *before* upgrading.
3. Upgrade the smallest step that is supported. Fix, test, deploy. Repeat. Skipping majors multiplies unknowns.
4. Update dependencies that block it separately.
5. Keep the lockfile diff reviewed. Re-run security and license scans.

## Output to give the user

Findings (hotspots, risks), the chosen strategy with reasons, a step-by-step plan where each step is independently shippable, the test safety net added, rollout and rollback plan, and what was *not* verified.

## Pitfalls

- "While I'm here" cleanups that hide behavior changes.
- Rewriting without a spec: the old system's quirks *are* the spec. Characterize them.
- Dual-running with no comparison, so you never learn the new path is wrong.
- Long-lived migration branches. Merge to main behind flags daily.
- Declaring victory while two systems still run. Count and delete.
- Estimating by lines of code. Estimate by risk and unknowns.

## References

- [references/techniques.md](references/techniques.md): characterization tests, seams, expand-and-contract SQL, codemod examples, rollout checklist.
- [scripts/hotspots.sh](scripts/hotspots.sh): churn × size ranking from git history.
