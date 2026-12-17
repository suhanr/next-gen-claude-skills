# Evaluating a skill

## Contents
- Test set
- Scoring
- Failure patterns and fixes

## Test set
Create `evals/cases.md` with at least:
- 3 **should trigger** prompts, phrased the way real users talk (typos and vague wording included).
- 2 **should not trigger** prompts that are adjacent (same domain, different task).
- 1 **hard** prompt that needs the references or scripts.

```markdown
### Case 1: should trigger
Prompt: "our checkout API sometimes double-charges, how should retries work"
Expect: skill loads; answer proposes idempotency keys; cites references/idempotency.md
Fail if: generic retry advice with no idempotency design
```

## Scoring
For each case record: triggered (y/n), followed workflow (y/n), output matches the template (y/n), time or tokens used. Compare with the no-skill baseline. A skill that does not beat the baseline on at least the hard case should be shortened or deleted.

## Failure patterns and fixes
| Symptom | Likely cause | Fix |
|---|---|---|
| Never triggers | Description lacks user phrasing | Add real phrases and tool names |
| Triggers on wrong tasks | Description too broad | Add a "Not for ..." boundary |
| Loads but ignores steps | Steps buried or vague | Move to a numbered workflow near the top |
| Reads every reference | SKILL.md does not say when to read each | Add "read X when Y" |
| Rewrites the same helper code each run | Logic lives in prose | Move it to `scripts/` |
| Works on a large model only | Too much implicit reasoning | Make the decision rule explicit |
