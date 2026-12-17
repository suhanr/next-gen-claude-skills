# Cleaning playbook

## Contents
- Decision table
- SQL equivalents
- Data-quality report template
- Reconciliation checks

## Decision table
| Issue | Default action | Record |
|---|---|---|
| Leading/trailing spaces | Trim | count changed |
| Placeholder text (`N/A`, `-`, `unknown`) | Convert to null | count per value |
| Sentinel numbers (`-1`, `9999`) | Null + flag after confirming with owner | rule + count |
| Duplicate rows (identical) | Drop extras | count |
| Duplicate keys (different values) | Do not auto-drop: investigate, choose rule (latest by timestamp) | rule + examples |
| Mixed types in a column | Parse with explicit rules; failures to a reject file | reject count |
| Out-of-range (negative age, future birth date) | Flag; null if clearly invalid | count |
| Inconsistent categories (`US`, `U.S.`, `usa`) | Map via a table in version control | mapping file |
| Dates in several formats | Parse each format explicitly; ambiguous → ask | formats seen |
| Encoding errors (mojibake) | Re-read with the right encoding | encoding used |
| Outliers | Keep unless proven errors; report sensitivity with/without | decision + reason |

## SQL equivalents
```sql
-- duplicates by key
SELECT id, COUNT(*) c FROM t GROUP BY id HAVING COUNT(*) > 1;
-- keep latest per key
SELECT * FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY id ORDER BY updated_at DESC) rn FROM t) x WHERE rn = 1;
-- standardize + null placeholders
SELECT NULLIF(NULLIF(TRIM(country), ''), 'N/A') AS country FROM t;
-- find non-matching join keys
SELECT a.* FROM a LEFT JOIN b ON a.id = b.id WHERE b.id IS NULL;
-- null rate per column
SELECT AVG((col IS NULL)::int) FROM t;
```

## Data-quality report template
```markdown
# Data quality report: <dataset>, <date>
**Source / owner / period:** …  **Grain:** one row = …
| Check | Result | Action |
|---|---|---|
| Rows in → out | 12,430 → 12,391 | removed 39 exact duplicates |
| Null rate: revenue | 2.1% | left null; excluded from sums |
| Sentinel 9999 in revenue | 14 rows | set to null (confirmed with finance) |
**Assumptions:** … **Open questions:** …
**Reproduce:** `python clean.py raw.csv clean.csv`
```

## Reconciliation checks
- Row counts in vs out, with every removal explained.
- Totals of key measures before vs after cleaning (should differ only by documented rules).
- Spot-check 10 random rows against the source system.
- Re-run the script from scratch on the raw file and confirm identical output.
