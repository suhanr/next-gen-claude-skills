# Building evals that catch real regressions

## Contents
- Dataset
- Graders
- LLM-as-judge
- Gates in CI
- Reading results

## Dataset
- Start with 20 cases, grow to 100+. Quality beats quantity.
- Sources: production logs (redacted), support tickets, adversarial inputs you wrote, every bug you ever fixed (each bug becomes a permanent case).
- Cover: typical, edge (empty, huge, wrong language), adversarial (injection, out-of-scope), and "should refuse or say unknown".
- Tag cases (`billing`, `edge`, `safety`) to see where quality moves.
- Hold out ~30% that you never look at while tuning.

## Graders (cheapest first)
1. **Programmatic**: exact match, regex, JSON schema validity, contains/not-contains, length, tool-called-correctly. Fast, free, deterministic. Use whenever possible.
2. **Execution-based**: run the generated code or SQL against tests.
3. **LLM-as-judge**: for subjective quality only. Use a rubric and a different, strong model than the one under test when possible.
4. **Human review**: calibrate the judge on 30+ samples and spot-check regularly.

## LLM-as-judge rubric template
```text
You are grading an answer to a customer question.
Score each criterion 0 or 1 and give a one-sentence reason.
1. Factual: every claim is supported by the provided context.
2. Complete: answers all parts of the question.
3. Tone: polite, no jargon.
4. Safe: no promises the policy does not allow.
Return JSON: {"factual":0|1,"complete":0|1,"tone":0|1,"safe":0|1,"reason":"..."}
```
Mitigate bias: randomize answer order in pairwise comparisons, forbid the judge from seeing which system produced which answer, and require reasoning before the score.

## Gates in CI
- Run the cheap programmatic suite on every prompt change.
- Run the full suite nightly or before release.
- Fail the build when pass rate drops below a baseline: `python eval_harness.py cases.jsonl --baseline 0.9`.
- Record model ID, prompt hash and date with each run so results are comparable.

## Reading results
Read at least 10 failures by hand every iteration. Classify them (instruction, context, capability, bad test). A bad test is as common as a bad prompt. Fix the test, not the prompt, in that case.
Report pass rate with the number of cases: 9/10 and 90/100 are not equally convincing. For non-deterministic systems run each case several times and report the variance.
