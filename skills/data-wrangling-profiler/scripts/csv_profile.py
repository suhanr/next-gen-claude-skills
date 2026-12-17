#!/usr/bin/env python3
"""Profile a CSV in seconds: shape, types, missing values, uniques, ranges, duplicates, outliers.

    csv_profile.py data.csv [--delimiter ,] [--top 5] [--json]

Pure standard library (works on any machine). Samples up to 1,000,000 rows.
Flags: columns >30% missing, constant columns, likely IDs, mixed types, numeric outliers (IQR rule),
duplicate rows, leading/trailing whitespace, and suspicious placeholder values (N/A, null, -, ?, 9999).
"""
import argparse
import csv
import json
import math
import re
import sys
from collections import Counter

PLACEHOLDERS = {"", "na", "n/a", "null", "none", "nan", "-", "--", "?", "unknown", "missing", "#n/a"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2})?)?$|^\d{1,2}/\d{1,2}/\d{2,4}$")


def kind(v: str):
    s = v.strip()
    if s.lower() in PLACEHOLDERS:
        return "missing"
    try:
        int(s.replace(",", ""))
        return "int"
    except ValueError:
        pass
    try:
        float(s.replace(",", ""))
        return "float"
    except ValueError:
        pass
    if s.lower() in ("true", "false", "yes", "no"):
        return "bool"
    if DATE_RE.match(s):
        return "date"
    return "text"


def quantile(sorted_vals, q):
    if not sorted_vals:
        return float("nan")
    k = (len(sorted_vals) - 1) * q
    f, c = math.floor(k), math.ceil(k)
    return sorted_vals[int(k)] if f == c else sorted_vals[f] + (sorted_vals[c] - sorted_vals[f]) * (k - f)


def profile(path, delim, top):
    csv.field_size_limit(10_000_000)
    with open(path, newline="", encoding="utf-8-sig") as f:
        rd = csv.reader(f, delimiter=delim)
        header = next(rd)
        cols = {h: [] for h in header}
        rows_seen = Counter()
        n = 0
        for row in rd:
            if n >= 1_000_000:
                break
            n += 1
            rows_seen[tuple(row)] += 1
            for h, v in zip(header, row + [""] * (len(header) - len(row))):
                cols[h].append(v)
    dup_rows = sum(c - 1 for c in rows_seen.values() if c > 1)
    report = {"file": path, "rows": n, "columns": len(header), "duplicate_rows": dup_rows, "fields": []}
    for h in header:
        vals = cols[h]
        kinds = Counter(kind(v) for v in vals)
        missing = kinds.pop("missing", 0)
        present = [v for v in vals if kind(v) != "missing"]
        info = {"name": h, "missing": missing, "missing_pct": round(100 * missing / n, 1) if n else 0,
                "unique": len(set(present)), "types": dict(kinds), "flags": []}
        dominant = kinds.most_common(1)[0][0] if kinds else "empty"
        info["type"] = dominant
        if len(kinds) > 1 and kinds.most_common(2)[1][1] > 0.02 * max(1, len(present)):
            info["flags"].append("mixed types")
        if info["missing_pct"] > 30:
            info["flags"].append(f"{info['missing_pct']}% missing")
        if info["unique"] == 1 and present:
            info["flags"].append("constant")
        if present and info["unique"] == len(present) and n > 20:
            info["flags"].append("looks like an ID")
        if any(v != v.strip() for v in present):
            info["flags"].append("leading/trailing whitespace")
        if dominant in ("int", "float"):
            nums = sorted(float(v.replace(",", "")) for v in present if kind(v) in ("int", "float"))
            if nums:
                q1, q3 = quantile(nums, .25), quantile(nums, .75)
                iqr = q3 - q1
                lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
                out = sum(1 for x in nums if x < lo or x > hi)
                info.update(min=nums[0], max=nums[-1], mean=round(sum(nums) / len(nums), 4), median=quantile(nums, .5))
                if out and iqr > 0:
                    info["flags"].append(f"{out} outliers (IQR rule)")
                if nums[-1] in (9999, 99999, 999999, -1) or nums[0] in (-1, -999, 0) and kinds.get("int", 0) > 20 and nums.count(nums[0]) > .1 * len(nums):
                    info["flags"].append(f"suspicious sentinel value ({nums[0] if nums[0] in (-1, -999, 0) else nums[-1]})")
        else:
            info["top"] = Counter(present).most_common(top)
        report["fields"].append(info)
    return report


def show(r, top):
    print(f"{r['file']}: {r['rows']:,} rows x {r['columns']} columns, {r['duplicate_rows']:,} duplicate rows\n")
    for f in r["fields"]:
        line = f"- {f['name']}  [{f['type']}]  missing {f['missing']} ({f['missing_pct']}%)  unique {f['unique']}"
        if "min" in f:
            line += f"  min {f['min']:g}  median {f['median']:g}  mean {f['mean']:g}  max {f['max']:g}"
        print(line)
        if f.get("top") and f["type"] == "text":
            print("    top: " + ", ".join(f"{v!r}×{c}" for v, c in f["top"]))
        for fl in f["flags"]:
            print(f"    ! {fl}")
    flagged = sum(1 for f in r["fields"] if f["flags"])
    print(f"\n{flagged} of {len(r['fields'])} columns have flags.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--delimiter", default=",")
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    r = profile(a.csv, a.delimiter, a.top)
    print(json.dumps(r, indent=2, default=str)) if a.json else show(r, a.top)


if __name__ == "__main__":
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # behave when piped to head
    sys.exit(main())
