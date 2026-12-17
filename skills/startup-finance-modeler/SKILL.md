---
name: startup-finance-modeler
description: Builds transparent startup and small-business financial models: unit economics (CAC, LTV, payback), pricing, revenue forecasts, burn and runway, fundraising scenarios, budgets and break-even analysis, with a tested calculator and clearly stated assumptions. Use when the user asks for a financial model, unit economics, SaaS metrics, pricing analysis, runway or burn calculation, break-even, budget, cash flow forecast, or investor-ready numbers.
---

# Startup Finance Modeler

A good model is **simple, transparent and honest about uncertainty**. Every number traces to an assumption, assumptions are visible in one place, and scenarios (base, upside, downside) show what must be true for the plan to work.

## Workflow

1. **Define the decision** the model supports (raise or not, hire or not, price change, channel investment).
2. **List drivers, not outputs**: price, conversion, churn, CAC, headcount cost, gross margin. Revenue is an output.
3. **Collect real data first** (actuals beat benchmarks). Mark each assumption as *actual*, *benchmark* or *guess*.
4. **Compute unit economics** with the bundled calculator ([scripts/unit_economics.py](scripts/unit_economics.py)).
5. **Build the forecast** monthly for 12 to 36 months: cohorts or simple growth, costs by category, cash balance.
6. **Run scenarios and sensitivities**: which two or three assumptions move the answer most?
7. **Sanity-check** against reality (growth rates, margins, hiring pace) and benchmarks for the stage.
8. **Present**: one summary page, the assumptions table, charts, and the risks.

## Unit economics calculator

```bash
python3 scripts/unit_economics.py --arpa 50 --gross-margin 0.8 --monthly-churn 0.03 \
  --cac 400 --cash 500000 --monthly-burn 40000 --net-new-arr 300000
```
Output (verified by hand): lifetime 33.3 months, LTV 1,333.33, LTV:CAC 3.33, payback 10.0 months, runway 12.5 months, burn multiple 1.6. Formulas are printed in `--help`.

## Core formulas

| Metric | Formula |
|---|---|
| Gross margin | (Revenue − COGS) / Revenue |
| Customer lifetime (months) | 1 / monthly churn |
| LTV | ARPA × gross margin × lifetime |
| CAC | Sales + marketing spend / new customers |
| CAC payback (months) | CAC / (ARPA × gross margin) |
| Net revenue retention | (Start MRR + expansion − contraction − churn) / Start MRR |
| Burn (net) | Cash out − cash in per month |
| Runway (months) | Cash / net monthly burn |
| Burn multiple | Net burn / net new ARR |
| Break-even units | Fixed costs / (price − variable cost per unit) |
| Rule of 40 | Growth % + profit margin % |
Benchmarks (LTV:CAC ≥ 3, payback < 12 months, burn multiple < 1.5) are rules of thumb that vary by segment and stage. Treat them as questions, not verdicts.

## Modeling rules

- One **assumptions sheet**; no hard-coded numbers in formulas.
- Separate **inputs / calculations / outputs**. Color convention: inputs blue, formulas black.
- Monthly granularity; cash timing (annual prepay, payment terms) matters for runway.
- Include taxes, payment fees, refunds, FX, hiring ramp, and benefits.
- Don't extrapolate a 3-month trend for 3 years. Use caps and decay for growth.
- Make the model **auditable**: checks that balance, totals reconcile, and no circular references unless intended.
- Prefer ranges over false precision. Show the downside case first.

## Pricing analysis

Cost-plus gives a floor, competitor prices give a reference, **value to the customer gives the ceiling**. Test tiers (good / better / best), anchor with a higher plan, and model conversion × price, not price alone. Validate with real willingness-to-pay conversations or experiments.

## Fundraising math

Dilution = new shares / post-money shares. Pre-money + raise = post-money. Raise enough for 18 to 24 months of runway to the next milestone. Show use of funds and the milestones that justify the next round. Legal and tax specifics depend on jurisdiction: involve a qualified advisor.

## Output to give the user

Assumptions table (with source tags), unit economics, a monthly forecast (spreadsheet or CSV), three scenarios, key sensitivities, and a short narrative of risks. State clearly that outputs are estimates, not financial advice.

## Pitfalls

- Hockey-stick growth with no mechanism.
- Ignoring churn, or using blended CAC that hides paid-channel reality.
- LTV computed on revenue, not gross profit.
- Runway based on gross rather than net burn.
- Forgetting working capital and payment delays.
- Presenting a single point forecast as certain.
