---
name: data-wrangling-profiler
description: Profiles, cleans, reshapes and validates messy tabular data (CSV, Excel, JSON, database exports) with pandas, SQL or plain Python, producing a data-quality report, a reproducible cleaning script and documented assumptions. Use when the user asks to clean or explore a dataset, find missing values, duplicates or outliers, merge or reshape tables, fix dates and encodings, validate data quality, or prepare data for analysis, a dashboard or a model.
---

# Data Wrangling and Profiling

Most analysis problems are data problems. **Profile before you trust, clean reproducibly, and document every decision** so results can be re-run and audited. Never silently drop or alter data.

## Workflow

1. **Understand the data's meaning**: source, owner, grain (one row = what?), time period, key columns, units, known quirks. Ask for a data dictionary or write one.
2. **Profile**: `python3 scripts/csv_profile.py data.csv` shows rows, types, missing %, uniques, ranges, duplicates, outliers, whitespace, placeholder and sentinel values (`N/A`, `-`, `9999`). Read every flag.
3. **Decide the rules** for each issue and write them down ([references/cleaning-playbook.md](references/cleaning-playbook.md)): fix, flag, or exclude, with the reason.
4. **Clean in code, never by hand**: keep the raw file untouched, write a script that reads raw and writes clean, and log counts (rows in, rows removed by rule, rows out).
5. **Validate**: assertions for keys unique, no nulls where required, values in range, referential integrity, row-count reconciliation against the source.
6. **Report**: a short data-quality summary (what was wrong, what you did, what remains uncertain) and the cleaned dataset plus the script.

## Quick profile

```bash
python3 scripts/csv_profile.py data.csv            # human readable
python3 scripts/csv_profile.py data.csv --json     # machine readable
python3 scripts/csv_profile.py data.tsv --delimiter $'\t'
```
Standard library only, so it runs anywhere. Example finding: `revenue [int] missing 2 (28.6%) ... 1 outliers (IQR rule), suspicious sentinel value (9999)`.

## Cleaning checklist

- **Types**: parse dates with an explicit format and timezone; numbers with thousands separators and currency symbols; booleans (`yes/no/Y/N`).
- **Missing**: distinguish truly missing, not applicable and zero. Impute only with a stated method; keep an `is_imputed` flag.
- **Duplicates**: define the key; decide keep-first/last/merge; report counts.
- **Text**: trim whitespace, normalize case and Unicode (NFKC), standardize categories with a mapping table, handle encoding (UTF-8 with BOM, Windows-1252).
- **Outliers**: investigate, don't auto-delete. Errors vs real extremes need a domain call.
- **Units and currency**: normalize and record the conversion rate and date.
- **Joins**: check key uniqueness on both sides first; compare row counts before and after; watch fan-out and silent drops (anti-join to find non-matches).
- **Reshaping**: wide ↔ long (`melt`/`pivot`), one observation per row, one variable per column (tidy data).
- **Privacy**: remove or hash personal data you do not need; never paste real PII into prompts or public places.

## pandas starter

```python
import pandas as pd
raw = pd.read_csv("raw.csv", dtype=str, keep_default_na=False)       # read everything as text first
df = raw.copy()
df.columns = df.columns.str.strip().str.lower().str.replace(r"\W+", "_", regex=True)
df = df.apply(lambda s: s.str.strip())
df = df.replace({"": pd.NA, "N/A": pd.NA, "n/a": pd.NA, "-": pd.NA})
df["revenue"] = pd.to_numeric(df["revenue"].str.replace(",", ""), errors="coerce")
df["signup"] = pd.to_datetime(df["signup"], format="%Y-%m-%d", errors="coerce")
before = len(df); df = df.drop_duplicates(subset=["id"], keep="first")
print(f"dropped {before - len(df)} duplicate ids")
assert df["id"].is_unique and df["revenue"].dropna().ge(0).all()
df.to_csv("clean.csv", index=False)
```
For large data prefer SQL, DuckDB or Polars over loading everything into pandas.

## Output to give the user

Clean data file, the script, a data-quality summary (counts per rule), assumptions and open questions, and a data dictionary. State exactly what was checked and what could not be verified.

## Pitfalls

- Cleaning in Excel by hand with no record.
- Coercing errors to NaN and never counting them.
- Dropping rows that matter (for example all rows with any null).
- Joining on non-unique keys and inflating totals.
- Ambiguous dates (`03/04/2024`): confirm day-first or month-first.
- Silently converting IDs to numbers (losing leading zeros).
- Treating sentinels (`-1`, `9999`) as real values.

## References

- [references/cleaning-playbook.md](references/cleaning-playbook.md): decision table per issue, SQL equivalents, data-quality report template.
- [scripts/csv_profile.py](scripts/csv_profile.py): dependency-free profiler (tested).
