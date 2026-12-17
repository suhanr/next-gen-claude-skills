---
name: systematic-debugger
description: Finds the root cause of bugs, flaky tests, crashes, performance regressions and production incidents with a disciplined reproduce-isolate-hypothesize-verify loop, git bisect, minimal repros and regression tests. Use when the user reports a bug, error, stack trace, failing or flaky test, "it works on my machine", intermittent failure, memory leak, regression after a deploy, or asks why something behaves unexpectedly.
---

# Systematic Debugger

Debugging is the scientific method applied to code. Guessing and patching is how bugs get "fixed" three times. The rule: **no fix until you can explain the cause and reproduce the failure on demand.**

## The loop

1. **Define the failure precisely.** Expected vs actual, exact error text, environment, version, frequency, first known bad time. Missing facts? Get them from logs, CI, `git log`, not from memory.
2. **Reproduce.** Make a failing command or test that fails every time. If it is intermittent, increase the rate (loop it, add load, pin seeds, control time and ordering) until it is reliable. No repro means the work is still *observing*, not fixing.
3. **Minimize.** Remove code, data and config until the smallest case still fails. The minimal repro often reveals the cause by itself.
4. **Localize.** Narrow *where* by bisection, not by reading everything:
   - **Over time**: `git bisect run <test-command>` ([references/techniques.md](references/techniques.md)).
   - **Over code**: comment out or stub half, check, repeat.
   - **Over data**: halve the input.
   - **Over layers**: log or assert at each boundary (input to UI → API → DB) to find where good data turns bad.
5. **Hypothesize, then try to falsify.** Write 2 to 3 candidate causes, rank by likelihood × cheapness to test. Design the experiment whose outcome would *rule one out*. Change one thing at a time.
6. **Confirm the root cause**: you can predict the failure's behavior from your explanation (when it happens, when it does not). Ask "why" until the answer is a design or process gap, not a symptom (5 whys).
7. **Fix the cause**, minimal diff. Resist unrelated cleanup in the same change.
8. **Prove it**: the repro now passes, add a **regression test** that fails before and passes after (verify by reverting the fix), run the wider suite.
9. **Close the loop**: could this class of bug recur? Add a guard (type, assertion, lint rule, alert). Write the short summary below.

## Read the evidence before theorizing

- Read the **whole** error and stack trace, bottom frame first for your code. Do not skim.
- Check what changed: `git log --since`, recent deploys, dependency bumps (lockfile diff), config and flag changes, data changes, infra events.
- Compare a **working** and a **broken** case; list every difference. The bug lives in the diff.
- Look for the first anomaly in time, not the loudest error. Later errors are often consequences.

## Common root-cause families (check before exotic ideas)

State and ordering (race, stale cache, shared mutable state, missed await, retry duplicates) · Boundaries (off-by-one, null/empty, Unicode, time zones and DST, float rounding, integer overflow) · Environment (versions, env vars, locale, filesystem case, clock, permissions) · Data (unexpected shape, legacy rows, encoding) · Dependencies (breaking minor bump, transitive change) · Resource limits (timeouts, pool exhaustion, memory, file descriptors) · Assumptions in tests (mocks that lie, order-dependent tests).

## Flaky and heisenbugs

Make nondeterminism explicit: fix random seeds, freeze time, serialize or randomize test order to expose coupling, run under stress (`-count`, parallelism, CPU throttling), record the failing run's logs and seed. A flaky test is a real bug in the test or the code, so never "fix" it with blind retries or sleeps.

## When stuck

State the problem aloud in full sentences (rubber duck), list what you *know* vs *assume* and verify each assumption, take a break from your favorite hypothesis, or add instrumentation instead of reasoning harder.

## Report format

```markdown
**Symptom:** what was observed (exact error, how often)
**Root cause:** the actual mechanism, in one or two sentences
**Evidence:** repro command, bisect result or log lines that prove it
**Fix:** what changed and why this fixes the cause
**Regression test:** path and what it asserts (fails before, passes after)
**Prevention:** guard or follow-up so the class of bug cannot recur
**Not verified:** anything you could not reproduce or test
```

## Pitfalls

- Fixing the symptom (try/catch, retry, sleep, null check) without knowing why it happens.
- Changing several things at once so you cannot tell what mattered.
- Trusting "it can't be X" without testing X.
- Debugging against a stale build, wrong environment or cached output. Verify you run the code you edited.
- Declaring success because the error disappeared once. Intermittent bugs need many passing runs or an explanation.
- Leaving debug logging or temporary hacks in the fix.

## References

- [references/techniques.md](references/techniques.md): `git bisect run`, minimal repro recipe, logging and tracing tactics, language-specific debuggers, profiling entry points.
