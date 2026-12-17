# Modernization techniques

## Contents
- Characterization test recipe
- Seams for hard-to-test code
- Expand and contract (database)
- Codemod examples
- Shadow traffic
- Rollout checklist

## Characterization test recipe
1. Pick a unit of behavior (function, endpoint, batch job).
2. Call it with realistic inputs, including odd ones from production logs.
3. Write an assertion you *expect to fail* with a placeholder value. Run it.
4. Replace the placeholder with the actual output. The test now documents reality, even if reality is a bug.
5. Mark known-wrong behavior with a comment (`BUG-123: should be X, keep until fixed deliberately`).
For large outputs use golden files or snapshots, normalizing timestamps, IDs and ordering first.

## Seams for hard-to-test code
- **Extract and override**: pull the awkward call (DB, HTTP, clock, randomness) into a small method or function you can replace in tests.
- **Parameterize constructor / function**: pass dependencies in, default to the old behavior.
- **Wrap the legacy module** in an adapter with the interface you *wish* it had. New code depends on the adapter only.
- **Sprout method/class**: write new logic as a new tested unit and call it from the legacy code with a one-line change.

## Expand and contract (database)
Rename `users.fullname` to `users.display_name` with zero downtime:
```sql
-- 1. EXPAND: add the new column (nullable), deploy code that dual-writes
ALTER TABLE users ADD COLUMN display_name text;
-- 2. BACKFILL in batches
UPDATE users SET display_name = fullname WHERE display_name IS NULL AND id BETWEEN :a AND :b;
-- 3. SWITCH reads to the new column behind a flag, monitor
-- 4. CONTRACT: stop writing the old column, deploy, then
ALTER TABLE users DROP COLUMN fullname;
```
Never combine steps in one deploy. Each step must be compatible with both the previous and next application version. Add indexes concurrently where supported.

## Codemod examples
`ast-grep` rule to replace a deprecated call:
```yaml
id: replace-old-fetch
language: typescript
rule:
  pattern: legacyFetch($URL, $OPTS)
fix: httpClient.get($URL, $OPTS)
```
```bash
ast-grep scan --rule replace-old-fetch.yml src/          # preview
ast-grep scan --rule replace-old-fetch.yml src/ --update-all
```
Always: run on a few files, review the diff, run tests, then batch. Keep the codemod in the repo so branches can re-run it.

## Shadow traffic
Send a copy of production requests to the new implementation, discard its response, and diff it against the old result. Log mismatches with the request id, triage categories (expected difference, bug in new, bug in old), and promote only when the mismatch rate meets the agreed threshold. Never let the shadow path write to production state.

## Rollout checklist
- [ ] Feature flag with a kill switch independent of deploys
- [ ] Canary 1% → 10% → 50% → 100% with go/no-go metrics (errors, latency, business KPI)
- [ ] Dashboards and alerts created *before* rollout
- [ ] Rollback tested, data compatibility confirmed both ways
- [ ] Owner on call during each stage
- [ ] Old code, flag and adapters scheduled for deletion with a date
