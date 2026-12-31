# Scheduled Claude task: /value on the top 50 (rules version 4)
Mondays, 9:30 AM Central. Repo: `ethano1323/Stock-Rankings`. At most 6 stocks a run. Follows the deep pass in Ethan's Dec 9, 2026 market screen.

**First, real forecasts:** look up analyst sales growth and forward P/E for the stocks in `data/forecast_queue.csv`, save them in `data/forecasts.csv` with links, then run `scripts/rerank.py`. The checklists follow the new order. Merger filings in that list are confirmed in `data/buyouts.csv`. The watchlist is checked after the top 50.

1. **Check the forward numbers first:** analyst forward sales growth, next-year EPS growth, forward P/E, PEG, share count change. The ranker only estimates these. If the real numbers fail a gate (3-year sales growth 8%+ and forward 10%+, or forward 15%+; PEG 3 or less; forward P/E 60 or less; shares +4% or less; positive free cash flow unless financial), say so.
2. **21 questions:** Y (yes), N (no) or L (lean: leaning yes, not settled). Compare with the closest competitors, adjusted for size. Only Y counts.
3. **Base and bull 5-year price multiples**, from consensus growth, today's multiple and competitive position. Goal: 2.1x base, 3.0x bull. Show the math. Remove one-time gains.
   - **Count each risk once:** a risk may lower the profit estimate, the growth rate or the year-5 P/E, but only one of them. List each adjustment and its risk. Normal slowing of growth and a normal mature P/E need no extra cut on top.
   - **At least 8 different sources per stock**, linked in the report.
4. **Conviction:** A, A-, B+, B, B- or C+.
5. **Rating:**
| Rating | Guide |
|---|---|
| Buy | Base 2.1x or better, nearly all questions Y (1-3 misses, each explained), little room for doubt |
| Overweight | Base about 1.7x or better (about 11% a year), passes the gates, real edge |
| Hold | Base about 1.5-1.7x, or capped |
| Pass for Now | Base below about 1.5x: expected to trail the market |
| Fade | Serious risk of stagnating or failing |

**Caps:** commodity or price-driven growth (miners, energy, memory chips) and growth inflated by high inflation can't rate above Hold. The top 50 companies by size get extra scrutiny.
**Order:** rating, then base multiple plus conviction (A +0.15, A- +0.10, B+ +0.05, B 0, B- -0.05, C+ -0.10), then bull multiple.
