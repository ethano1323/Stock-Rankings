# Data check, 2026-12-30

## Verdict: PASS

| Test | Result | Needed |
|---|---|---|
| $2B+ stocks with usable, current SEC data | 89% (2,352 of 2,637) | 85% |
| My P/E within 15% of Robinhood's | 85% of 1,398 | 85% |
| Robinhood batches that failed | 0 | 0 |

## 1. What Robinhood lists

| Type | Listed | Tradable | Used | Examples |
|---|---|---|---|---|
| stock | 13,519 | 5,030 | yes | CHNR, JCSE, ARTV, SNWV |
| etp | 8,882 | 5,890 | no | PRTO, CLOO, LALT, XCCC |
| adr | 2,003 | 1,126 | yes | GLAPY, TCEHY, MITFY, WEGRY |
| wrt | 1,823 | 2 | no | XRXDW, EOSEW |
| pfd | 1,355 | 16 | no | STRK, BMNP, STRD, IMPPP |
| unit | 1,138 | 1 | no | VOC |
| contra | 953 | 0 | no |  |
| cef | 721 | 358 | no | PCQ, FSSL, FMY, BMN |
| reit | 412 | 177 | yes | RHP, BXMT, EQIX, GNL |
| right | 382 | 0 | no |  |
| unknown | 322 | 0 | no |  |
| escrow | 292 | 0 | no |  |
| mlp | 148 | 26 | yes | MMLP, BSM, AB, ET |
| tracking | 44 | 0 | yes |  |
| cvr | 33 | 0 | no |  |
| rlt | 26 | 0 | no |  |
| open_ended_fund | 26 | 0 | no |  |
| lp | 21 | 1 | yes | PAGP |
| nyrs | 11 | 8 | yes | ASML, MT, APEMY, PHG |
| pre_ipo | 6 | 0 | no |  |
| when_issued | 1 | 0 | no |  |

| Exchange | Stocks used |
|---|---|
| XNAS | 3,139 |
| XNYS | 1,817 |
| OTCM | 862 |
| XASE | 235 |
| TXSE | 10 |
| BATS | 1 |

## 2. Where stocks leave

| Result | Stocks | Largest |
|---|---|---|
| Under $2B market cap | 3,385 | TAVHY, DHC, TRAX, BKE, RUN |
| CORE | 1,048 | AAPL, GOOGL, MSFT, NVDA, AVGO |
| Too thinly traded | 608 | IDCBY, ACGBY, BACHY, CIHKY, CSUAY |
| SPECULATIVE | 380 | INTC, CRWD, GILD, NET, BA |
| No SEC financials | 163 | ANT, SPCX, SKHY, XOM, TCEHY |
| Diluting over 5% a year | 163 | PLTR, WELL, WDC, NEM, COF |
| Latest report too old | 122 | TSM, TM, BHP, C, NEE |
| Negative free cash flow | 79 | AMZN, ORCL, MS, WMB, SU |
| Needs over 50% growth a year | 53 | TSLA, AMD, PANW, MRK, SHOP |
| Second share class | 42 | GOOG, BRK.A, PBR.A, HEI.A, FOX |
| Under 3 years of filings | 19 | LLYVK, CBC, FPS, MANE, HWC |
| No usable P/E | 2 | GFL, TU |

`CORE` gets ranked. `SPECULATIVE` gets its own list and score.

## 3. Data available, $2B+ stocks

| Number | Checklist | Regular (2,234) | Bank (212) | Insurer (101) | REIT (90) |
|---|---|---|---|---|---|
| revenue | 1, 2, 12 | 70% | 46% | 66% | 92% |
| gross_profit | 2, 11, 13 | 50% | 5% | 5% | 23% |
| ebit | 11 | 65% | 15% | 22% | 71% |
| net_income | 11 | 72% | 67% | 66% | 96% |
| fcf | 2, 11 | 72% | 67% | 65% | 96% |
| roic | 2, 11, 13, 15 | 62% | 13% | 22% | 71% |
| rnd | 6, 7, 8 | 38% | 4% | 1% | 1% |
| sbc | 14 | 67% | 55% | 58% | 91% |
| share_growth | 14 | 69% | 64% | 64% | 94% |
| revenue_growth_3y | 1, 2 | 68% | 44% | 65% | 91% |

Missing R&D usually means the company reports none.

## 4. Growth needed for 2.1x, CORE plus those needing too much

| 10th pct | 25th | Middle | 75th | 90th |
|---|---|---|---|---|
| 8.9% | 11.9% | 15.5% | 22.9% | 36.9% |

## 5. CORE by sector

| Sector | Stocks |
|---|---|
| Finance | 250 |
| Electronic Technology | 90 |
| Producer Manufacturing | 90 |
| Technology Services | 89 |
| Health Technology | 57 |
| Retail Trade | 56 |
| Consumer Services | 55 |
| Consumer Non-Durables | 53 |
| Industrial Services | 46 |
| Transportation | 38 |
| Commercial Services | 38 |
| Process Industries | 36 |
| Energy Minerals | 33 |
| Non-Energy Minerals | 33 |
| Consumer Durables | 26 |
| Distribution Services | 19 |
| Health Services | 18 |
| Utilities | 11 |
| Communications | 8 |
| Miscellaneous | 2 |

## 6. Spot check

| Ticker | Currency | Data through | Market cap | Revenue | Net income | FCF | My P/E | Robinhood P/E | Result |
|---|---|---|---|---|---|---|---|---|---|
| NVDA | USD | 2026-10-25 | 3,344.1B | 361.8B | 226.3B | 148.7B | 14.8 | 15.054907 | CORE |
| AAPL | USD | 2026-09-26 | 4,946.9B | 478.8B | 132.2B | 136.1B | 37.4 | 38.244367 | CORE |
| MSFT | USD | 2026-09-30 | 3,432.0B | 346.4B | 142.6B | 60.0B | 24.1 | 24.119238 | CORE |
| TSM | USD | 2024-12-31 | 1,768.6B | 88.3B | 35.3B | 26.5B | 50.1 | 22.049378 | Latest report too old |
| PLTR | USD | 2026-09-30 | 507.8B | 7.3B | 3.7B | 4.1B | 300.3 | 146.152229 | Diluting over 5% a year |
| SHOP | USD | 2026-09-30 | 226.3B | 14.2B | 2.1B | 2.7B | 109.4 | 108.150317 | Needs over 50% growth a year |
| JPM | USD | 2026-09-30 | 819.0B | 203.2B | 66.0B | -84.2B | 12.4 | 13.055517 | CORE |
| COST | USD | 2026-11-22 | 466.2B | 311.6B | 9.7B | 9.5B | 47.9 | 48.217887 | CORE |
| ASML | EUR | 2025-12-31 | 527.1B | 32.7B | 9.6B | 11.1B | 33.8 | 33.841134 | CORE |
| PGR | USD | 2026-09-30 | 133.9B | 91.7B | 11.6B | 15.2B | 11.5 | 11.701924 | CORE |
| O | USD | 2026-09-30 | 56.3B | 6.2B | 1.4B | 4.1B | 14.4 | 41.202043 | Diluting over 5% a year |
| CROX | USD | 2026-09-30 | 6.3B | 4.1B | 0.7B | 0.8B | 9.4 | 10.525608 | CORE |

## 7. Largest problems to fix

| Ticker | Name | Type | Exchange | Market cap | Problem | Last data |
|---|---|---|---|---|---|---|
| ANT | Anthropic | stock | XNAS | 2,070.5B | No SEC financials |  |
| SPCX | SpaceX | stock | XNAS | 2,033.7B | No SEC financials |  |
| TSM | Taiwan Semiconductor Manufacturing | adr | XNYS | 1,768.6B | Latest report too old | 2024-12-31 |
| SKHY | SK hynix Inc. ADR | adr | XNAS | 797.5B | No SEC financials |  |
| XOM | ExxonMobil Holdings Corporation | stock | XNYS | 659.7B | No SEC financials |  |
| TCEHY | Tencent | adr | OTCM | 412.9B | No SEC financials | no SEC match |
| RHHBY | Roche | adr | OTCM | 381.8B | No SEC financials | no SEC match |
| CICHY | China Construction Bank Corporation | adr | OTCM | 363.2B | No SEC financials | no SEC match |
| TM | Toyota | adr | XNYS | 324.1B | Latest report too old | 2025-03-31 |
| NSRGY | Nestle | adr | OTCM | 257.2B | No SEC financials | no SEC match |
| LRLCY | L'Oréal S.A. ADR | adr | OTCM | 255.9B | No SEC financials | no SEC match |
| SIEGY | Siemens | adr | OTCM | 221.4B | No SEC financials | no SEC match |
| ALIZY | Allianz SE | adr | OTCM | 193.8B | No SEC financials | no SEC match |
| LVMUY | LVMH Moet Hennessy Louis Vuitton | adr | OTCM | 192.5B | No SEC financials | no SEC match |
| BHP | BHP Billiton | adr | XNYS | 190.2B | Latest report too old | 2025-06-30 |
| C | Citigroup | stock | XNYS | 183.3B | Latest report too old | 2025-12-31 |
| CMWAY | Commonwealth Bank of Australia | adr | OTCM | 175.7B | No SEC financials | no SEC match |
| NEE | NextEra Energy | stock | XNYS | 174.5B | Latest report too old | 2026-03-31 |
| HTHIY | Hitachi | adr | OTCM | 166.9B | Latest report too old | 2011-03-31 |
| SONY | Sony | adr | XNYS | 156.9B | Latest report too old | 2025-03-31 |
| RYCEY | Rolls-Royce | adr | OTCM | 155.3B | No SEC financials | no SEC match |
| SFTBY | SoftBank | adr | OTCM | 151.5B | No SEC financials | no SEC match |
| SBGSY | Schneider Electric SE ADR | adr | OTCM | 151.4B | No SEC financials | no SEC match |
| DTEGY | Deutsche Telekom | adr | OTCM | 150.8B | No SEC financials |  |
| RCRUY | Recruit | adr | OTCM | 149.7B | No SEC financials | no SEC match |

| Ticker | My P/E | Robinhood P/E | Data through |
|---|---|---|---|
| TTE | 14.7 | 8.4 | 2025-12-31 |
| C | 12.8 | 10.9 | 2025-12-31 |
| NEE | 21.3 | 15.1 | 2026-03-31 |
| UBS | 18.5 | 14.0 | 2025-12-31 |
| BX | 39.4 | 25.7 | 2026-09-30 |
| IBKR | 115.7 | 31.2 | 2026-09-30 |
| PLD | 34.0 | 29.0 | 2026-03-31 |
| SO | 24.9 | 21.5 | 2026-03-31 |
| CEG | 27.8 | 22.3 | 2026-06-30 |
| CVNA | 50.4 | 34.1 | 2026-09-30 |
| AEM | 18.8 | 13.6 | 2025-12-31 |
| FDX | 8.5 | 17.0 | 2026-09-30 |
| SPG | 15.9 | 42.0 | 2026-09-30 |
| DLR | 46.5 | 72.0 | 2026-03-31 |
| NU | 31.8 | 16.1 | 2024-12-31 |
| KMB | 18.6 | 10.2 | 2026-09-30 |
| WPM | 41.4 | 29.1 | 2025-12-31 |
| B | 11.3 | 8.9 | 2025-12-31 |
| MDLN | 92.8 | 61.3 | 2026-09-26 |
| OXY | 7.0 | 12.3 | 2026-09-30 |
| VMRK | 59.5 | 270.6 | 2026-06-30 |
| SRE | 26.2 | 16.9 | 2026-03-31 |
| ETR | 28.3 | 24.5 | 2026-03-31 |
| DVN | 14.0 | 11.0 | 2026-09-30 |
| FNV | 44.1 | 30.8 | 2025-12-31 |

Filings that couldn't be read: 0
