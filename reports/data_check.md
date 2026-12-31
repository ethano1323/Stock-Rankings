# Data check, 2026-12-31

## Verdict: PASS

| Test | Result | Needed |
|---|---|---|
| $2B+ stocks that trade enough, with usable, current SEC data | 92.1% (1,866 of 2,027) | 85% |
| P/E from filings within 15% of Robinhood's (REITs excluded) | 87.2% of 1,322 | 85% |
| Robinhood batches that failed | 0 | 0 |

Filings missing from the SEC's bulk file: 196. Read directly: 186. Couldn't be read: 10 [no data file, no usable numbers] (IBN, CNI, BWXT, BBUC, MWH, AUGO, CGAU, BNL, CLBK, BOBS). Companies not checked: 0.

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
| escrow | 293 | 0 | no |  |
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
| Under $2B market cap | 3,386 | NYAX, TRAX, BKE, ULCC, MBIN |
| CORE | 1,332 | AAPL, GOOGL, MSFT, NVDA, AMZN |
| Too thinly traded | 609 | IDCBY, ACGBY, BACHY, CIHKY, CSUAY |
| SPECULATIVE | 257 | INTC, SONY, NET, BA, BTI |
| Diluting too fast | 156 | PANW, ORCL, STX, MRVL, WDC |
| No SEC financials | 155 | ANT, SPCX, SKHY, TCEHY, RHHBY |
| Negative free cash flow | 76 | DUK, WMB, SU, SRE, EXC |
| Second share class | 42 | GOOG, BRK.A, PBR.A, HEI.A, FOX |
| Forward P/E over 60 | 24 | TSLA, PLTR, CRWD, SHOP, ARM |
| Under 3 years of filings | 15 | LLYVK, CBC, FPS, MANE, GRDN |
| Latest report too old | 6 | HTHIY, ATEYY, FERG, SKYD, BBUC |
| High-inflation currency | 4 | GGAL, BMA, TKC, BBAR |
| No usable P/E | 2 | GFL, TU |

`CORE` gets ranked. `SPECULATIVE` gets its own list and score.

## 3. Data available, $2B+ stocks that trade enough

| Number | Checklist | Regular (1,625) | Bank (124) | Lender/Broker (116) | Insurer (73) | REIT (89) |
|---|---|---|---|---|---|---|
| revenue | 1, 2, 12 | 90% | 76% | 87% | 92% | 96% |
| gross_profit | 2, 11, 13 | 67% | 2% | 20% | 7% | 24% |
| ebit | 11 | 86% | 13% | 42% | 30% | 73% |
| net_income | 11 | 92% | 86% | 94% | 92% | 98% |
| fcf | 2, 11 | 92% | 86% | 94% | 90% | 98% |
| roic | 2, 11, 13, 15 | 82% | 10% | 41% | 30% | 73% |
| rnd | 6, 7, 8 | 51% | 3% | 8% | 1% | 1% |
| sbc | 14 | 87% | 70% | 80% | 81% | 93% |
| share_growth | 14 | 89% | 84% | 85% | 89% | 97% |
| revenue_growth_3y | 1, 2 | 89% | 73% | 85% | 90% | 94% |

Missing R&D usually means the company reports none.

## 4. Growth needed for 2.1x, CORE plus those needing too much

| 10th pct | 25th | Middle | 75th | 90th |
|---|---|---|---|---|
| 10.2% | 12.4% | 16.3% | 25.9% | 43.0% |

## 5. CORE by sector

| Sector | Stocks |
|---|---|
| Finance | 315 |
| Technology Services | 130 |
| Electronic Technology | 111 |
| Producer Manufacturing | 99 |
| Health Technology | 83 |
| Consumer Non-Durables | 69 |
| Retail Trade | 64 |
| Consumer Services | 62 |
| Industrial Services | 53 |
| Transportation | 53 |
| Commercial Services | 50 |
| Non-Energy Minerals | 45 |
| Process Industries | 43 |
| Energy Minerals | 41 |
| Consumer Durables | 32 |
| Health Services | 24 |
| Distribution Services | 24 |
| Utilities | 17 |
| Communications | 14 |
| Miscellaneous | 3 |

## 6. Spot check

| Ticker | Currency | Data through | Market cap | Revenue | Net income | FCF | My P/E | Robinhood P/E | Result |
|---|---|---|---|---|---|---|---|---|---|
| NVDA | USD | 2026-10-25 | 3,359.5B | 361.8B | 226.3B | 148.7B | 14.8 | 15.054907 | CORE |
| MU | USD | 2026-12-03 | 788.8B | 183.2B | 126.9B | 91.0B | 9.3 | 6.428983 | CORE |
| AAPL | USD | 2026-09-26 | 4,938.2B | 478.8B | 132.2B | 136.1B | 37.4 | 38.244367 | CORE |
| AVGO | USD | 2026-11-01 | 1,882.4B | 106.5B | 45.5B | 45.3B | 41.4 | 42.742533 | CORE |
| MSFT | USD | 2026-09-30 | 3,429.1B | 346.4B | 142.6B | 60.0B | 24.0 | 24.119238 | CORE |
| AMZN | USD | 2026-09-30 | 2,938.0B | 797.5B | 134.8B | -46.9B | 33.8 | 22.146512 | CORE |
| TSM | USD | 2025-12-31 | 1,771.9B | 121.4B | 54.1B | 32.0B | 22.0 | 22.049378 | CORE |
| ORCL | USD | 2026-11-30 | 356.0B | 77.8B | 17.7B | -43.2B | 20.1 | 19.682713 | Diluting too fast |
| PLTR | USD | 2026-09-30 | 512.8B | 7.3B | 3.7B | 4.1B | 303.3 | 146.152229 | Forward P/E over 60 |
| SHOP | USD | 2026-09-30 | 226.9B | 14.2B | 2.1B | 2.7B | 109.6 | 108.150317 | Forward P/E over 60 |
| APP | USD | 2026-09-30 | 164.0B | 7.6B | 5.0B | 4.9B | 50.6 | 33.24382 | CORE |
| JPM | USD | 2026-09-30 | 818.5B | 203.2B | 66.0B | -84.2B | 12.4 | 13.055517 | CORE |
| COST | USD | 2026-11-22 | 467.5B | 311.6B | 9.7B | 9.5B | 48.0 | 48.217887 | CORE |
| ASML | EUR | 2025-12-31 | 533.7B | 32.7B | 9.6B | 11.1B | 33.8 | 33.841134 | CORE |
| XOM | USD | 2026-09-30 | 659.9B | 396.6B | 40.6B | 43.0B | 16.7 | 16.731913 | CORE |
| C | USD | 2026-09-30 | 183.1B | 93.1B | 19.3B | -1.7B | 11.2 | 10.889554 | CORE |
| GILD | USD | 2026-09-30 | 204.1B | 31.0B | -3.9B | 13.8B | 41.8 | -52.27 | CORE |
| MS | USD | 2026-09-30 | 257.0B | 80.2B | 20.5B | -58.3B | 13.1 | 13.225126 | CORE |
| NEE | USD | 2026-09-30 | 174.3B | 26.9B | 11.6B | 14.8B | 20.1 | 15.146061 | CORE |
| WELL | USD | 2026-09-30 | 192.0B | 13.8B | 1.7B | 3.3B | 44.4 | -451.32 | CORE |
| SOFI | USD | 2026-09-30 | 16.5B | 4.7B | 0.7B | -10.5B | 22.3 | 23.514259 | Diluting too fast |
| NU | USD | 2025-12-31 | 62.0B | 15.8B | 2.9B | 3.5B | 16.1 | 16.127834 | CORE |
| MELI | USD | 2026-09-30 | 74.3B | 38.5B | 1.9B | 12.3B | 39.3 | 40.066416 | CORE |
| PGR | USD | 2026-09-30 | 133.8B | 91.7B | 11.6B | 15.2B | 11.5 | 11.701924 | CORE |
| RDDT | USD | 2026-09-30 | 20.8B | 3.1B | 1.0B | 1.2B | 41.9 | 21.9654 | CORE |
| IBKR | USD | 2026-09-30 | 136.0B | 7.1B | 1.2B | 12.3B | 31.2 | 31.232311 | CORE |
| O | USD | 2026-09-30 | 56.0B | 6.2B | 1.4B | 4.1B | 14.3 | 41.202043 | CORE |
| TOST | USD | 2026-09-30 | 19.6B | 7.2B | 0.6B | 0.6B | 38.3 | 37.12522 | CORE |
| CROX | USD | 2026-09-30 | 6.3B | 4.1B | 0.7B | 0.8B | 9.4 | 10.525608 | CORE |
| TM | JPY | 2026-03-31 | 322.7B | 50,685.0B | 3,848.1B | 5,472.9B | 10.3 | 10.048216 | CORE |
| GLBE | USD | 2025-12-31 | 6.2B | 1.0B | 0.1B | 0.3B | 29.9 | 29.898609 | CORE |
| WSE | USD | 2026-03-31 | 14.6B | 2.5B | 0.5B | 7.5B | 24.9 | 24.938675 | CORE |

## 7. Largest problems to fix

| Ticker | Name | Type | Exchange | Market cap | Problem | Last data |
|---|---|---|---|---|---|---|
| ANT | Anthropic | stock | XNAS | 2,051.1B | No SEC financials |  |
| SPCX | SpaceX | stock | XNAS | 2,050.1B | No SEC financials |  |
| SKHY | SK hynix Inc. ADR | adr | XNAS | 797.8B | No SEC financials |  |
| TCEHY | Tencent | adr | OTCM | 404.5B | No SEC financials | no SEC match |
| RHHBY | Roche | adr | OTCM | 379.3B | No SEC financials | no SEC match |
| CICHY | China Construction Bank Corporation | adr | OTCM | 363.0B | No SEC financials | no SEC match |
| NSRGY | Nestle | adr | OTCM | 256.5B | No SEC financials | no SEC match |
| LRLCY | L'Oréal S.A. ADR | adr | OTCM | 255.4B | No SEC financials | no SEC match |
| SIEGY | Siemens | adr | OTCM | 221.4B | No SEC financials | no SEC match |
| LVMUY | LVMH Moet Hennessy Louis Vuitton | adr | OTCM | 194.2B | No SEC financials | no SEC match |
| ALIZY | Allianz SE | adr | OTCM | 193.9B | No SEC financials | no SEC match |
| CMWAY | Commonwealth Bank of Australia | adr | OTCM | 175.7B | No SEC financials | no SEC match |
| HTHIY | Hitachi | adr | OTCM | 167.0B | Latest report too old | 2011-03-31 |
| RYCEY | Rolls-Royce | adr | OTCM | 155.3B | No SEC financials | no SEC match |
| SFTBY | SoftBank | adr | OTCM | 152.9B | No SEC financials | no SEC match |
| SBGSY | Schneider Electric SE ADR | adr | OTCM | 151.6B | No SEC financials | no SEC match |
| DTEGY | Deutsche Telekom | adr | OTCM | 150.7B | No SEC financials |  |
| RCRUY | Recruit | adr | OTCM | 149.5B | No SEC financials | no SEC match |
| FRCOY | Fast Retailing | adr | OTCM | 149.1B | No SEC financials | no SEC match |
| SAFRY | Safran | adr | OTCM | 144.6B | No SEC financials | no SEC match |
| DBSDY | DBS Group | adr | OTCM | 134.0B | No SEC financials | no SEC match |
| HESAY | Hermes | adr | OTCM | 133.5B | No SEC financials | no SEC match |
| IBN | ICICI Bank | adr | XNYS | 132.7B | No SEC financials |  |
| AIQUY | Air Liquide | adr | OTCM | 124.6B | No SEC financials | no SEC match |
| ATEYY | Advantest Corporation American Depositary Receipts - Sponsored (Japan) | adr | OTCM | 121.0B | Latest report too old | 2015-03-31 |

| Ticker | My P/E | Robinhood P/E | Data through |
|---|---|---|---|
| TTE | 14.8 | 8.4 | 2025-12-31 |
| UBS | 18.5 | 14.0 | 2025-12-31 |
| BX | 39.4 | 25.7 | 2026-09-30 |
| IBKR | 115.6 | 31.2 | 2026-09-30 |
| CVNA | 50.4 | 34.1 | 2026-09-30 |
| AEM | 18.6 | 13.6 | 2025-12-31 |
| FDX | 8.4 | 17.0 | 2026-09-30 |
| NU | 21.6 | 16.1 | 2025-12-31 |
| KMB | 18.5 | 10.2 | 2026-09-30 |
| WPM | 41.1 | 29.1 | 2025-12-31 |
| B | 11.3 | 8.9 | 2025-12-31 |
| MDLN | 92.6 | 61.3 | 2026-09-26 |
| OXY | 7.0 | 12.3 | 2026-09-30 |
| DVN | 13.9 | 11.0 | 2026-09-30 |
| FNV | 43.6 | 30.8 | 2025-12-31 |
| WAT | 478.1 | 208.8 | 2026-10-03 |
| MT | 14.9 | 25.7 | 2025-12-31 |
| FERG | 23.1 | 19.8 | 2025-12-31 |
| TKO | 147.3 | 59.1 | 2026-09-30 |
| FOXA | 20.7 | 15.7 | 2026-09-30 |
| STM | 243.7 | 77.1 | 2025-12-31 |
| ESLT | 74.9 | 59.4 | 2025-12-31 |
| MLM | 17.3 | 15.0 | 2026-09-30 |
| RPRX | 57.3 | 44.2 | 2026-09-30 |
| ALC | 39.3 | 56.7 | 2025-12-31 |

Filings that couldn't be read: 0

**Candidates that pass every gate: 219 of 1,304 ranked. Analyst estimates: 1,247.**

| Gate missed | Stocks |
|---|---|
| sales growth | 880 |
| 3-yr growth below industry | 649 |
| returns below industry | 409 |
| commodity or memory | 117 |
| PEG over 3 | 48 |
| free cash flow | 14 |
| too few checklist answers | 9 |
| forward P/E | 3 |

## 8. Top 40

| Rank | Ticker | Company | Score | Fwd growth | Sales 3y | Fwd P/E | PEG | ROIC/ROE | Shares 1y | Odds | Checklist | Industry | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | NVDA | NVIDIA | 94 | 68% | 101% | 10 | 0.2 | 70% | -1% | 59% | 8/11 | Semiconductors | Top 25 size |
| 2 | FIX | Comfort Systems | 94 | 34% | 30% | 19 | 0.6 | 135% | -1% | 54% | 8/8 | Engineering & Construction |  |
| 3 | STRL | Sterling Infrastructure | 93 | 63% | 12% | 10 | 0.2 | 45% | 0% | 27% | 8/8 | Engineering & Construction | Profit spike trimmed |
| 4 | FUTU | Futu Holdings | 93 | 44% | 44% | 6 | 0.2 | 28% | 1% | 62% | 6/8 | Investment Banks/Brokers | Foreign filer, No analyst estimate, China or Hong Kong |
| 5 | ATAT | Atour Lifestyle | 92 | 33% | 62% | 14 | 0.5 | 625% | 0% | 53% | 6/8 | Hotels/Resorts/Cruise lines | Foreign filer, China or Hong Kong, P/E from Robinhood |
| 6 | FICO | Fair Isaac | 92 | 19% | 19% | 12 | 0.5 | 86% | -6% | 44% | 8/9 | Financial Publishing/Services |  |
| 7 | LRCX | Lam Research Corp | 92 | 32% | 10% | 17 | 0.5 | 75% | -1% | 31% | 10/11 | Industrial Machinery | Profit spike trimmed |
| 8 | VRT | Vertiv | 90 | 31% | 22% | 20 | 0.6 | 42% | 1% | 45% | 9/11 | Electronic Production Equipment |  |
| 9 | NU | Nu | 89 | 29% | 49% | 13 | 0.5 | 25% | 1% | 49% | 4/6 | Regional Banks | Foreign filer, P/E from Robinhood |
| 10 | APH | Amphenol | 89 | 38% | 22% | 27 | 0.6 | 24% | 1% | 39% | 9/11 | Electronic Components |  |
| 11 | IESC | IES | 89 | 25% | 23% | 12 | 0.4 | 38% | -0% | 47% | 6/8 | Engineering & Construction |  |
| 12 | EME | Emcor | 86 | 18% | 15% | 17 | 0.7 | 47% | -2% | 48% | 8/8 | Engineering & Construction |  |
| 13 | BZ | Kanzhun | 85 | 15% | 22% | 8 | 0.3 | 12% | 2% | 34% | 7/9 | Commercial Printing/Forms | Foreign filer, One-time gain trimmed, China or Hong Kong, P/E from Robinhood |
| 14 | ONON | On Holding | 85 | 24% | 35% | 14 | 0.7 | 49% | n/a | 44% | 6/8 | Apparel/Footwear | Foreign filer, Share count unknown |
| 15 | AGX | Argan | 85 | 38% | 28% | 22 | 0.8 | 182% | 1% | 2% | 8/8 | Engineering & Construction | Profit spike trimmed, Cyclical, No analyst estimate |
| 16 | GCT | GigaCloud Technology | 84 | 23% | 38% | 9 | 0.4 | 77% | -5% | 8% | 7/9 | Wholesale Distributors |  |
| 17 | MNDY | Monday.com | 84 | 21% | 33% | 9 | 0.3 | 10% | 3% | 28% | 8/10 | Packaged Software | Foreign filer |
| 18 | PLMR | Palomar Holdings | 83 | 38% | 39% | 15 | 0.5 | 22% | -1% | 38% | 5/5 | Property/Casualty Insurance | Few checklist answers |
| 19 | TSM | Taiwan Semiconductor Manufactu | 82 | 24% | 18% | 16 | 0.5 | 59% | 0% | 35% | 7/11 | Semiconductors | Top 25 size, Foreign filer, P/E from Robinhood |
| 20 | HALO | Halozyme Therapeutics | 82 | 28% | 28% | 10 | 0.4 | 29% | -3% | 59% | 6/11 | Biotechnology |  |
| 21 | ALNY | Alnylam Pharmaceuticals | 82 | 28% | 53% | 6 | 0.2 | 31% | 2% | 48% | 7/11 | Pharmaceuticals: Major | One-time gain trimmed |
| 22 | WHD | Cactus | 82 | 35% | 16% | 14 | 0.5 | 24% | 1% | 0% | 4/7 | Oilfield Services/Equipment | Cyclical, Share count unknown, P/E from Robinhood |
| 23 | IMAX | IMAX | 82 | 27% | 11% | 13 | 0.6 | 36% | 2% | 0% | 8/11 | Electronics/Appliances | One-time gain trimmed, Profit spike trimmed, Cyclical |
| 24 | ALAB | Astera Labs, Inc. | 81 | 78% | 120% | 32 | 0.5 | 18% | 4% | 0% | 9/11 | Semiconductors | One-time gain trimmed, Profit spike trimmed, Cyclical |
| 25 | NBIX | Neurocrine | 81 | 27% | 24% | 13 | 0.5 | 22% | 2% | 38% | 6/11 | Biotechnology |  |
| 26 | DELL | Dell | 81 | 50% | 4% | 9 | 0.2 | 65% | -5% | 0% | 8/11 | Computer Processing Hardware | Profit spike trimmed |
| 27 | SEZL | Sezzle Inc. | 81 | 32% | 53% | 22 | 0.8 | 66% | -1% | 30% | 5/7 | Finance/Rental/Leasing |  |
| 28 | RDDT | Reddit | 80 | 39% | 49% | 16 | 0.5 | 32% | 2% | 0% | 10/11 | Internet Software/Services | One-time gain trimmed, Cyclical |
| 29 | NVMI | Nova | 80 | 21% | 16% | 22 | 0.9 | 18% | 3% | 18% | 8/11 | Electronic Equipment/Instruments | Foreign filer, One-time gain trimmed |
| 30 | HRMY | Harmony Biosciences | 80 | 15% | 26% | 7 | 0.3 | 30% | 1% | 35% | 6/11 | Pharmaceuticals: Major |  |
| 31 | HG | Hamilton Insurance Group | 79 | 17% | 33% | 6 | 0.5 | 31% | -0% | 39% | 4/5 | Multi-Line Insurance | P/E from Robinhood, Few checklist answers |
| 32 | NTAP | NetApp | 79 | 20% | 3% | 17 | 0.7 | 70% | -2% | 11% | 9/11 | Computer Peripherals | Profit spike trimmed |
| 33 | HTHT | H World | 79 | 11% | 22% | 17 | 1.0 | 186% | -1% | 39% | 7/8 | Hotels/Resorts/Cruise lines | Foreign filer, China or Hong Kong |
| 34 | ECG | Everus Construction Group | 79 | 23% | 12% | 13 | 0.5 | 26% | 0% | 20% | 5/8 | Engineering & Construction | Profit spike trimmed |
| 35 | LPLA | LPL Financial | 78 | 18% | 25% | 10 | 0.5 | 24% | -2% | 32% | 3/5 | Investment Banks/Brokers | Few checklist answers |
| 36 | AVGO | Broadcom | 78 | 48% | 44% | 21 | 0.4 | 31% | 1% | 33% | 7/11 | Semiconductors | Top 25 size |
| 37 | SII | Sprott | 78 | 37% | 25% | 19 | 0.7 | 18% | -0% | 42% | 5/5 | Investment Managers | Foreign filer, P/E from Robinhood, Few checklist answers |
| 38 | PODD | Insulet | 78 | 18% | 28% | 18 | 0.9 | 24% | -1% | 44% | 10/11 | Medical Specialties |  |
| 39 | APP | AppLovin | 77 | 35% | 25% | 25 | 0.8 | 128% | -1% | 2% | 7/10 | Packaged Software | Profit spike trimmed, Cyclical |
| 40 | SGHC | Super Group | 77 | 17% | 20% | 11 | 0.5 | 27% | 1% | 12% | 5/5 | Casinos/Gaming | Foreign filer, P/E from Robinhood, Few checklist answers |

## 9. Speculative top 15

| Rank | Ticker | Company | Score | Sales growth needed | Est. | Cash years | Shares | Industry | Flags |
|---|---|---|---|---|---|---|---|---|---|
| 1 | LEGN | Legend Biotech | 92 | 11% | 19% | 7.0 | 5% | Pharmaceuticals: Major | Foreign filer |
| 2 | HIMS | Hims & Hers Health | 89 | 7% | 18% | 99.0 | 3% | Medical/Nursing Services |  |
| 3 | SDRL | Seadrill Limited | 86 | 7% | 4% | 99.0 | -4% | Contract Drilling | Cyclical |
| 4 | DKNG | DraftKings | 85 | 8% | 7% | 99.0 | 4% | Movies/Entertainment |  |
| 5 | CPNG | Coupang | 81 | 0% | 6% | 13.2 | 1% | Internet Retail |  |
| 6 | MOH | Molina Healthcare | 80 | 0% | 4% | 99.0 | -3% | Managed Health Care |  |
| 7 | ELAN | Elanco | 79 | 0% | 5% | 99.0 | 1% | Biotechnology |  |
| 8 | PTCT | PTC Therapeutics | 77 | 18% | 5% | 99.0 | 4% | Pharmaceuticals: Major |  |
| 9 | IRTC | iRhythm | 77 | 20% | 11% | 99.0 | 2% | Medical Specialties |  |
| 10 | KLAR | Klarna Group | 76 | 9% | 7% | 3.7 | 1% | Miscellaneous Commercial Services | Foreign filer |
| 11 | HOG | Harley-Davidson | 75 | 0% | 2% | 99.0 | -7% | Motor Vehicles | Cyclical |
| 12 | DOW | Dow | 75 | 0% | 3% | 99.0 | -0% | Chemicals: Specialty | Cyclical |
| 13 | BLSH | Bullish | 73 | 0% | 7% | 99.0 | 7% | Packaged Software | Foreign filer |
| 14 | ZLAB | Zai Lab | 71 | 21% | 6% | 3.4 | 5% | Biotechnology | Foreign filer, China or Hong Kong |
| 15 | FLR | Fluor | 71 | 0% | 3% | 7.2 | 5% | Engineering & Construction | Cyclical |
