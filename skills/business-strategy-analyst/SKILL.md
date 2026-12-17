---
name: business-strategy-analyst
description: Analyzes markets, competitors and business models and produces strategy outputs: market sizing (TAM/SAM/SOM), competitive analysis, SWOT, Porter's Five Forces, positioning, go-to-market plans, business model canvas, OKRs, product and pricing strategy, risk analysis and decision memos. Use when the user asks for a business plan, market research, competitor analysis, go-to-market or growth strategy, business model, positioning, strategic options, OKRs, or a recommendation on a business decision.
---

# Business Strategy Analyst

Strategy is **choosing where to play and how to win**, and what you will *not* do. Good analysis is evidence-based, quantified where possible, explicit about assumptions, and ends in a recommendation with next steps.

## Workflow

1. **Frame the decision**: who is deciding, what is the choice, what does success look like, what is the time horizon and budget. Rewrite vague asks ("analyze the market") into a decision ("should we enter segment X in 2026?").
2. **Gather evidence**: customer interviews and data first; then industry reports, filings, pricing pages, reviews, job postings, public statistics. Use the `deep-research-analyst` method; cite sources and dates.
3. **Choose the right frameworks** (table), apply them with real data, not generic bullets.
4. **Quantify**: market size, unit economics (`startup-finance-modeler`), scenarios, sensitivities.
5. **Develop options** (2 to 4 real alternatives including "do nothing"), evaluate against criteria, and pick one.
6. **Recommend**: the answer first, with rationale, risks, mitigations, and 30/60/90-day actions and metrics.
7. **Pressure-test**: pre-mortem ("it failed; why?"), red-team assumptions, find the cheapest experiment to reduce the biggest uncertainty.

## Framework chooser

| Question | Framework |
|---|---|
| How big is the opportunity? | TAM / SAM / SOM, top-down **and** bottom-up |
| Who competes and how do we differ? | Competitor matrix, positioning map, jobs-to-be-done |
| Is the industry attractive? | Porter's Five Forces |
| Internal vs external position | SWOT, converted into actions (TOWS) |
| What is the model? | Business Model Canvas, revenue model, pricing |
| How do we win customers? | Segmentation, ICP, value proposition, channels, go-to-market |
| Where to invest? | Opportunity scoring (impact × confidence × effort), 2×2 matrices |
| How do we execute? | OKRs, roadmap, milestones, RACI |
| What could go wrong? | Risk register, pre-mortem, scenarios |

## Market sizing method

- **Bottom-up (preferred)**: number of target customers × realistic annual revenue per customer × attainable share. Show each input with its source.
- **Top-down (sanity check)**: industry revenue × segment share. Treat "1% of a huge market" arguments as weak.
- State assumptions, ranges and the **serviceable** market you can really reach with your channels in 3 years.

## Competitive analysis

Compare on what customers care about: target segment, value proposition, product capabilities, pricing and packaging, distribution, strengths and weaknesses, evidence (reviews, case studies, hiring, funding). Find the **unserved need** or **different position**, not just a feature list. Include indirect competitors and substitutes (spreadsheets, agencies, doing nothing).

## Go-to-market essentials

ICP and persona → problem and value proposition → positioning statement → pricing → channels (and channel-market fit) → sales motion (self-serve, inside sales, partners) → messaging → launch plan → metrics (acquisition, activation, retention, revenue) → budget and team.

## OKRs

Objective: inspiring, qualitative, time-bound. 3 to 5 Key Results: measurable outcomes, not tasks (for example "Increase weekly active teams from 200 to 500", not "Launch feature X"). Review weekly, grade quarterly, aim for ~70% on stretch goals.

## Honest analysis rules

- Label numbers as *sourced*, *estimated* or *assumed*; give dates.
- Don't invent market data or competitor facts. If it is unknown, say how to find out.
- Prefer ranges and scenarios to false precision.
- Separate facts, interpretation and recommendation.
- Consider ethics, legal and regulatory constraints; flag where professional advice is needed.

## Output to give the user

An executive summary with the recommendation, supporting analysis (market, competition, model, risks), an assumptions table, a financial snapshot, a 90-day action plan with metrics, and open questions. Use tables and one visual per key point (see `data-visualization-designer`).

## Pitfalls

- Frameworks as decoration (generic SWOT with no consequence).
- Big-market fallacy and top-down-only sizing.
- Ignoring customers' real alternatives and switching costs.
- Strategy with no trade-offs: "we will do everything".
- No metrics, owners or dates.
- Hiding the key assumption that the whole plan depends on.

## References

- [references/templates.md](references/templates.md): business model canvas, competitor matrix, positioning statement, one-page strategy, risk register, decision memo.
