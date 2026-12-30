# Gameplan-Ranker plan (Dec 30, 2026)

## Decided by Ethan
- Rank every Robinhood-tradable stock; table with Top 20/50/100/All. Stocks only; a Funds tab may come later.
- Runs Monday and Friday, ready by 9 AM Central, using the prior close. Run-now button.
- Filters: sector, industry, market cap and more. Trends (AI, semis, energy...) are filter tags, not score boosts.
- $2B market cap floor. Top 25 companies get a flag only, no toggle. ADRs included with a data-quality flag.
- Unprofitable companies get judged in their own right.
- `/value` runs on the top **15**, from the main list only.
- Growth-needed limit 50% and year-5 P/E cap 35 (raised from 30% and 25): fine with pricier stocks that have strong growth, but being expensive must still cost points.
- REITs may grow shares up to 10% a year. Profitable heavy investors (Amazon, Oracle) stay in if they earn 10%+ on capital.
- Score weights left to Claude. Public, free data only.

## Sources
Robinhood public feed (list, sector, industry, market cap, P/E, volume) and SEC filings. Nasdaq's screener was dropped (it disallows automated access); Yahoo isn't needed.

## Cutoffs (the workbook's only number is 8% industry growth)
| Rule | Cutoff |
|---|---|
| Market cap / daily trading | $2B+ / $5M+ |
| Filings | 3+ years; latest within 200 days (500 for foreign) |
| Profit | Positive last 12 months and 3-year average, else Speculative |
| Share growth | 5% a year or less, basic shares (10% for REITs) |
| Free cash flow | Positive, or negative only from heavy investment while earning 10%+ on capital, flagged (not applied to banks, lenders, brokers, insurers, REITs) |
| Growth needed | 50% a year or less |
| Year-5 P/E | See Core score |

## Core score (v1.7)
- **Candidates first:** strong business (15%+ return on capital or 50%+ gross margin; 15%+ return on equity for financials), sales growing 8%+, not cyclical, 6+ checklist answers. The best 15 go to `/value`.
- **50% odds of 2.1x:** how often similar companies grew as fast as the stock needs. Measured on 19,018 company-years, 2012-2020 (`reports/growth_study.md`). Past growth of 30-50% became about 16% for strong businesses, 8% for others, 5% for cyclical ones. 60% odds = full marks.
- **Why it changed:** v1.6 left Toast out (first profits treated as a one-time spike, P/E 238 vs. a real 36) and ranked NU #206 (P/E assumed to fall to a normal bank's 10.6). The same trim hit 51 of 193 companies growing 20%+.
- **Year-5 P/E:** the industry's middle, or more for strong companies still growing fast (cap 35; 18 for financials), never above today's.
- **Limits:** the odds use sales growth as a stand-in for profit growth, and don't count the 25% of companies that stopped reporting. Banks weren't separately tested.
- **35% checklist data:** questions 1, 2, 7, 8, 11-15 in full; 6, 20 in part (3 needs overseas sales, which the SEC's bulk file lacks). Mostly compared within industry. Question 1 uses the 8% bar.
- **15% price:** half vs. its industry, half vs. all stocks. Banks and insurers use P/TBV, REITs use approximate FFO.
- **Cyclical companies** (sales fell 15%+ in one of the last 8 years, commodity producers, or sales up 60%+ with margins far above usual): growth counts only from the previous peak, capped at 20% a year, and half of any above-usual margin fades. Added after Micron, Sandisk and three gold miners filled the first top 16.
- **High-inflation currencies** (Turkey, Argentina...) aren't ranked: their growth is mostly inflation (Turkcell).
- **Few checklist answers** pull the checklist score further toward 50, so banks and insurers need more proof.
- **Buybacks** above 5% a year, and dividends above 6%, aren't assumed to continue. Unknown share counts assume 2% growth.
- **P/E:** if filings and Robinhood differ by 15%+, Robinhood's is used (flagged).
- **Trims:** one-time gains and profit spikes are cut back before the P/E is worked out. One bad year from write-offs is judged on 3-year average profit if cash flow supports it (flagged).

Growth needed = (2.1^(1/5) - dividend yield) x (1 + share growth) x (P/E now / P/E year 5)^(1/5) - 1

## Speculative score (ranked only against each other)
| Weight | Measure |
|---|---|
| 40% | Sales growth needed for 2.1x after paying off net debt, assuming the industry's middle profit margin at maturity, vs. actual sales growth |
| 20% | Operating margin improving over 3 years |
| 20% | Years of cash left at the current burn (zero if debt is high) |
| 20% | Dilution |

Example: $5B company, $500M sales, 15% mature margin, year-5 P/E 25, 3% dilution = needs 45.4% sales growth a year.

## /value on the top 15
A scheduled Claude task after each run, covering Core stocks with 6+ scorable questions. Rules version 2 (Dec 30, 2026) uses Ethan's own rating definitions, yes/no answers, and at most 6 stocks a run for depth. Version 1 rated too harshly. To limit usage, it reruns a stock only if it's new to the top 15, reported earnings, or its last check is over 30 days old. The site shows the rating and yes-count, and reorders the 15 by rating, then score. The ranker itself never says "Buy".

## Steps
1. **Data check (built; runs every time).** First real run Dec 30, 2026: PASS, but it exposed gaps. The SEC's bulk file lacks some filings (Citigroup, TSMC, NextEra), so v1.2 reads those directly. Passes if 85%+ of $2B+ stocks have usable data and 85%+ of P/Es are within 15% of Robinhood's.
2. Ranking, both lists (built; first real run Dec 30, 2026: 1,048 ranked, 380 speculative).
3. Site, schedule, Run-now button, track record (built, v1.0).
4. `/value` on the top 15: scheduled (built Dec 30, 2026). Claude task "Stock ranker: /value on the top 15", Mondays and Fridays 9:30 AM Central, saves to `ethano1323/Stock-Rankings`.
5. Known gap: REIT P/Es look unreliable (National Health Investors shows 4.0). Fix before trusting REIT ranks.
6. Later: Funds tab.
