# Gameplan-Ranker plan (Dec 30, 2026)

## Decided by Ethan
- Rank every Robinhood-tradable stock; table with Top 20/50/100/All. Stocks only; a Funds tab may come later.
- Runs Mondays only (changed from Monday and Friday), ready by 9 AM Central, using the prior close. Run-now button.
- Filters: sector, industry, market cap and more. Trends (AI, semis, energy...) are filter tags, not score boosts.
- $2B market cap floor. Top 25 companies get a flag only, no toggle. ADRs included with a data-quality flag.
- Unprofitable companies get judged in their own right.
- `/value` runs on the top **50** (raised from 25 on Dec 30, 2026), from the main list only.
- Growth-needed limit 50% and year-5 P/E cap 35 (raised from 30% and 25): fine with pricier stocks that have strong growth, but being expensive must still cost points.
- REITs may grow shares up to 10% a year. Profitable heavy investors (Amazon, Oracle) stay in if they earn 10%+ on capital.
- Checklist data counts 30% of the score; the other weights are left to Claude. Public, free data only.

## Sources
Robinhood public feed (list, sector, industry, market cap, P/E, volume) and SEC filings. Nasdaq's screener was dropped (it disallows automated access); Yahoo isn't needed.

## The screen (v1.10, built on Ethan's Dec 9, 2026 market screen)
**His method:** 3,830 stocks -> quant gates -> 256 -> 21-question deep pass with base and bull 5-year multiples -> 2 Buy, 63 Overweight. NU #1, VRT #3, TSM #4, SE #5, TOST #6.

**Basic screen:** $2B+ cap, $5M+ traded daily, 3+ years of filings, profitable (or newly profitable with positive estimates), forward P/E 60 or less, shares +4% or less over the last year (REITs 10%).

**Gates (candidates pass all and rank first):**
| Gate | Rule |
|---|---|
| Sales growth | 3-year 8%+ and forward 10%+, or forward 15%+ |
| vs. industry | 3-year growth at or above the middle (forward 20%+ also passes); ROIC/ROE at 85%+ of the middle, or 25%+ (20%+ for financials) |
| Cash | Free cash flow positive (not financials or REITs) |
| Price | PEG 3 or less |
| Caps | No commodity producers or memory chips |
| Data | 5+ checklist answers |

**Score (Ethan, Dec 30, 2026: checklist data 30%):** checklist data 30%, forward growth 20%, PEG 20%, lasting edge 15%, ROIC/ROE 5%, 3-year growth 5%, odds of 2.1x 5% (`reports/growth_study.md`).

**Lasting edge:** return on capital, falls in profit margin, and gross margin vs. rivals. Weighted 60% last 12 months, 25% months 13-24, 15% months 25-36 (Ethan, Dec 30, 2026: past years shouldn't punish companies like Toast that are strong now). The 3-year growth score uses the same weights; his 3-year growth gate is unchanged. Lenders' one-time tax gains don't count.

**Real forecasts:** Claude looks up analyst sales forecasts for the top 75 (`data/forecasts.csv`), then `scripts/rerank.py` re-ranks in seconds. Only stocks with a real forecast can take a checklist spot. Refreshed after earnings or 45 days. The ranker's own estimates are about right on average but too high for the top-ranked stocks.

**Real forward P/Es (Dec 30, 2026):** looked up with the sales forecasts and moved with the market value each run. On 53 checked stocks the ranker's own P/E was within 25% for 47; Alnylam and Alphabet looked much too cheap because of one-time gains.

**Missed-stock test (Dec 31, 2026):** average base case 1.59x for the top 25, 1.48x for ranks 26-50, 1.43x for 7 stocks drawn at random from ranks 51-150 (1.50x without ReNew, a cash buyout), and 1.73x for Toast, MercadoLibre and Meta. Across 65 checked stocks the score had only a 0.15 rank correlation with the base case, and the old v1.8 weights 0.16, so the weights stay as they are.

**5-year estimate (v1.10, shown, not scored):** 4 years of profit growth fading to 8%, P/E moving halfway to 18, plus 5 years of dividends. Correlation 0.35 on the 65 stocks used to design it. `data/estimate_log.csv` records it before each new check; the Track record tab compares it with the score after 20 new stocks. Don't change the formula before then, and don't score it unless it still wins.

**Watchlist (v1.10):** `data/watchlist.csv`, checked whatever the rank, rechecked after earnings or 60 days. Started with TOST, MELI, META, GOOGL and RJF.

**Cash buyouts (v1.10):** merger filings (SEC) from the last 270 days are flagged; Claude confirms them in `data/buyouts.csv`; confirmed ones can't be candidates.

**No limit per industry:** Ethan is fine with crowding (Dec 30, 2026).

**What his data showed:** among his 256 survivors, picks stood out on forward growth, 3-year growth, size, low PEG and returns. P/E alone made no difference, so it's no longer scored directly. Size isn't rewarded either, because he largely avoids the biggest companies.

**Forward numbers from free data:** EPS estimates for the next quarter come from Robinhood. Forward P/E lands within a median 7% of his sheet. Forward sales growth is estimated from the newest growth (rank correlation about 0.5), because no free source has analyst sales forecasts for every stock. `/value` looks up the real ones.

**Kept from earlier versions:** one-time gain and spike trims, high-inflation currencies unranked, missing SEC filings read directly.

## Speculative score (ranked only against each other)
| Weight | Measure |
|---|---|
| 40% | Sales growth needed for 2.1x after paying off net debt, assuming the industry's middle profit margin at maturity, vs. actual sales growth |
| 20% | Operating margin improving over 3 years |
| 20% | Years of cash left at the current burn (zero if debt is high) |
| 20% | Dilution |

Example: $5B company, $500M sales, 15% mature margin, year-5 P/E 25, 3% dilution = needs 45.4% sales growth a year.

## /value on the top 50
Rules version 4 (`VALUE_TASK.md`) follows his Dec 9 deep pass: Y/N/L answers, base and bull multiples, conviction, Overweight from about 1.7x, and Hold caps. Version 4 (Dec 30, 2026) counts each risk once and needs 8+ sources a stock, because version 3 averaged 0.39x below Dec 9 on the 19 stocks both rated: 18 of 25 cut the profit estimate, and most also lowered growth or the P/E. At most 6 stocks a run. A stock is rechecked if it's new to the top 50, reported earnings, or was checked over 30 days ago (60 days for ranks 26-50).

## Steps
1. **Data check (built; runs every time).** First real run Dec 30, 2026: PASS, but it exposed gaps. The SEC's bulk file lacks some filings (Citigroup, TSMC, NextEra), so v1.2 reads those directly. Passes if 85%+ of $2B+ stocks have usable data and 85%+ of P/Es are within 15% of Robinhood's.
2. Ranking, both lists (built; first real run Dec 30, 2026: 1,048 ranked, 380 speculative).
3. Site, schedule, Run-now button, track record (built).
4. Real forecasts, then `/value` on the top 50: scheduled. Claude task "Stock ranker: forecasts and /value on the top 50", Mondays 9:30 AM Central, saves to `ethano1323/Stock-Rankings`.
5. Known gap: REIT P/Es look unreliable (National Health Investors shows 4.0). Fix before trusting REIT ranks.
6. Later: Funds tab.
