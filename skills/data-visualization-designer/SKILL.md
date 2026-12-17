---
name: data-visualization-designer
description: Designs clear, honest, accessible charts, dashboards, infographics and data stories, choosing the right chart type, color, labeling and layout, and generates clean SVG charts from CSV with a bundled script. Use when the user asks to visualize data, pick a chart type, build or critique a dashboard, make a chart for a report or slide, fix a misleading or cluttered graph, create an infographic, or present analysis results visually.
---

# Data Visualization Designer

A chart exists to make **one point** quickly and truthfully. Start from the question and the audience, pick the simplest encoding, label directly, and remove everything that does not help the reader.

## Workflow

1. **Question first**: what decision or insight should the viewer take away? Write it as a sentence ("Churn doubled after the March pricing change.").
2. **Know the data**: grain (one row = what?), measures vs dimensions, time range, missing values, units. Profile it first (`data-wrangling-profiler` skill).
3. **Pick the chart** from the table below.
4. **Design**: title that states the finding, direct labels, a restrained palette, zero baseline for bars, consistent units, source and date note.
5. **Generate**: use the bundled script for clean SVG, or Python/JS libraries (matplotlib, Plotly, Vega-Lite, D3, Observable Plot, Recharts) when interactivity is needed.
6. **Check**: render and view it; test at final size and in grayscale; run the accessibility checks below.
7. **Tell the story**: annotate the key point on the chart; one chart per message in slides.

## Chart chooser

| You want to show | Use | Avoid |
|---|---|---|
| Compare categories | Horizontal/vertical **bar** (sorted) | Pie with many slices, 3D |
| Change over time | **Line** (or bars for few periods) | Dual y-axes that imply false correlation |
| Part-to-whole (few parts) | Stacked bar, 100% stacked bar, or a single labeled donut with ≤ 4 slices | Pie with > 5 slices |
| Distribution | Histogram, box plot, violin, ECDF | Bars of means only |
| Relationship | **Scatter** (add trend line, label outliers) | Connecting unrelated points with lines |
| Ranking | Sorted bar, dot plot, slope chart for before/after | Unsorted bars |
| Geography | Choropleth for rates (normalized), symbol map for counts | Choropleth of raw counts (maps population) |
| Single KPI | Big number + sparkline + context (target, prior period) | Gauge dials |
| Flow | Sankey (sparingly) | Spaghetti diagrams |
| Many series | Small multiples (same scales) | 10-line spaghetti charts |

## Rules that keep charts honest

- **Bars start at zero.** Lines may use a non-zero baseline if clearly labeled.
- Same scale across small multiples when comparing.
- Don't hide uncertainty: show intervals or sample sizes when they matter.
- Normalize before you compare (per capita, per 1,000 users, percent change).
- Order by value (not alphabet) unless the order has meaning (time, scale).
- Don't truncate, invert or stretch axes to dramatize.
- Label units, time period and source. Dates in an unambiguous format.

## Color

- Use **one highlight color** plus muted grays: color should carry meaning, not decoration.
- Categorical: ≤ 6 hues, distinct in lightness; sequential for ordered data; diverging only with a meaningful midpoint.
- Don't rely on red vs green alone (about 8% of men have color vision deficiency); add labels, shapes or lightness differences.
- Text and key marks need ≥ 3:1 contrast with the background (use the `web-accessibility-auditor` contrast checker).

## Accessible charts

Give each chart a text title and a short description of the takeaway (`<title>` and `<desc>` in SVG, or `alt` text), provide the data as a table or CSV, don't encode meaning in color only, and make interactive charts keyboard accessible.

## Dashboards

One screen, one purpose. Top-left holds the most important KPI. Group related charts, keep consistent filters, show freshness ("updated 09:00 UTC"), and define each metric in a tooltip or glossary. Fewer, better charts beat dense walls.

## Bundled generator

```bash
python3 scripts/svg_chart.py line data.csv out.svg --x month --y revenue --y2 costs --title "Revenue vs costs (k USD)"
python3 scripts/svg_chart.py bar  data.csv out.svg --x region --y sales --title "Sales by region" --sort
```
Outputs a standalone, accessible SVG (title + description, direct end labels, zero-based bars). View it by rendering to PNG (`svg-graphics-designer` has the renderer). Tested on sample CSV files.

## Output to give the user

The chart file(s), a one-line takeaway, the data transformations applied, and caveats (sample size, missing data, definitions). Mention what you verified visually.

## Pitfalls

- Starting from a chart type instead of the question.
- Pie/donut for many categories; 3D effects; gradients on bars.
- Dual axes, truncated bar axes, cherry-picked time windows.
- Legends far from data (use direct labels).
- Rainbow palettes for ordered data.
- Showing everything instead of the one thing that matters.
