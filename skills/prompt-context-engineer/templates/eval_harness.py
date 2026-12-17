#!/usr/bin/env python3
"""Tiny, dependency-free eval harness for prompts and agents.

Define cases in JSONL, plug in `run_fn(input) -> str` (call your model there),
choose graders, get a pass-rate report and a non-zero exit code on regression.

    python eval_harness.py cases.jsonl --baseline 0.85

Each JSONL line:
    {"id": "refund-1", "input": "...", "expect_contains": ["refund"],
     "expect_not_contains": ["I cannot"], "expect_regex": "\\d{4}", "tags": ["billing"]}
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict


def run_fn(user_input: str) -> str:
    """Replace with your real model/agent call. Keep it deterministic where you can
    (low temperature) and return the final text."""
    return f"echo: {user_input}"  # stub so the harness runs out of the box


def grade(case: dict, output: str) -> list[str]:
    """Return a list of failure reasons (empty list = pass)."""
    fails = []
    for needle in case.get("expect_contains", []):
        if needle.lower() not in output.lower():
            fails.append(f"missing: {needle!r}")
    for needle in case.get("expect_not_contains", []):
        if needle.lower() in output.lower():
            fails.append(f"forbidden: {needle!r}")
    pattern = case.get("expect_regex")
    if pattern and not re.search(pattern, output):
        fails.append(f"regex no match: {pattern!r}")
    if "max_chars" in case and len(output) > case["max_chars"]:
        fails.append(f"too long: {len(output)} > {case['max_chars']}")
    return fails


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cases")
    ap.add_argument("--baseline", type=float, default=None, help="fail if pass rate drops below this")
    args = ap.parse_args()

    cases = [json.loads(line) for line in open(args.cases, encoding="utf-8") if line.strip()]
    by_tag = defaultdict(lambda: [0, 0])
    passed = 0
    for case in cases:
        output = run_fn(case["input"])
        fails = grade(case, output)
        ok = not fails
        passed += ok
        for tag in case.get("tags", ["untagged"]):
            by_tag[tag][0] += ok
            by_tag[tag][1] += 1
        print(f"[{'PASS' if ok else 'FAIL'}] {case.get('id', '?')}" + ("" if ok else f"  {'; '.join(fails)}"))

    rate = passed / len(cases) if cases else 0.0
    print(f"\npass rate: {passed}/{len(cases)} = {rate:.0%}")
    for tag, (p, n) in sorted(by_tag.items()):
        print(f"  {tag}: {p}/{n}")
    if args.baseline is not None and rate < args.baseline:
        print(f"REGRESSION: {rate:.0%} < baseline {args.baseline:.0%}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
