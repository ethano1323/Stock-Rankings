# Data check, 2026-12-31

## Verdict: PASS

| Test | Result | Needed |
|---|---|---|
| $2B+ stocks that trade enough, with usable, current SEC data | 90.7% (1,842 of 2,031) | 85% |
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
| CORE | 1,186 | AAPL, GOOGL, MSFT, NVDA, AMZN |
| Too thinly traded | 605 | IDCBY, ACGBY, BACHY, CIHKY, CSUAY |
| SPECULATIVE | 363 | INTC, CRWD, SONY, NET, BA |
| No SEC financials | 159 | ANT, SPCX, SKHY, TCEHY, RHHBY |
| Diluting too fast | 143 | PANW, WELL, HDB, NEM, COF |
| Negative free cash flow | 74 | SO, DUK, WMB, SU, SRE |
| Needs over 50% growth a year | 55 | TSLA, AMD, PLTR, ARM, KLAC |
| Second share class | 42 | GOOG, BRK.A, PBR.A, HEI.A, FOX |
| Latest report too old | 30 | HTHIY, ATEYY, FERG, SKYD, STM |
| Under 3 years of filings | 15 | LLYVK, CBC, FPS, MANE, GRDN |
| High-inflation currency | 4 | GGAL, BMA, TKC, BBAR |
| No usable P/E | 2 | GFL, TU |

`CORE` gets ranked. `SPECULATIVE` gets its own list and score.

## 3. Data available, $2B+ stocks that trade enough

| Number | Checklist | Regular (1,629) | Bank (124) | Lender/Broker (116) | Insurer (73) | REIT (89) |
|---|---|---|---|---|---|---|
| revenue | 1, 2, 12 | 90% | 76% | 87% | 92% | 96% |
| gross_profit | 2, 11, 13 | 66% | 2% | 20% | 7% | 24% |
| ebit | 11 | 86% | 13% | 42% | 30% | 73% |
| net_income | 11 | 92% | 86% | 94% | 92% | 98% |
| fcf | 2, 11 | 92% | 86% | 94% | 90% | 98% |
| roic | 2, 11, 13, 15 | 81% | 10% | 41% | 30% | 73% |
| rnd | 6, 7, 8 | 51% | 3% | 8% | 1% | 1% |
| sbc | 14 | 87% | 70% | 80% | 81% | 93% |
| share_growth | 14 | 89% | 84% | 85% | 89% | 97% |
| revenue_growth_3y | 1, 2 | 88% | 73% | 85% | 90% | 94% |

Missing R&D usually means the company reports none.

## 4. Growth needed for 2.1x, CORE plus those needing too much

| 10th pct | 25th | Middle | 75th | 90th |
|---|---|---|---|---|
| 10.2% | 12.2% | 15.7% | 23.1% | 35.7% |

## 5. CORE by sector

| Sector | Stocks |
|---|---|
| Finance | 294 |
| Technology Services | 100 |
| Electronic Technology | 96 |
| Producer Manufacturing | 95 |
| Health Technology | 70 |
| Consumer Services | 61 |
| Consumer Non-Durables | 59 |
| Retail Trade | 57 |
| Industrial Services | 47 |
| Transportation | 47 |
| Commercial Services | 45 |
| Non-Energy Minerals | 38 |
| Energy Minerals | 37 |
| Process Industries | 37 |
| Consumer Durables | 28 |
| Distribution Services | 22 |
| Utilities | 20 |
| Health Services | 19 |
| Communications | 12 |
| Miscellaneous | 2 |

## 6. Spot check

| Ticker | Currency | Data through | Market cap | Revenue | Net income | FCF | My P/E | Robinhood P/E | Result |
|---|---|---|---|---|---|---|---|---|---|
| NVDA | USD | 2026-10-25 | 3,359.5B | 361.8B | 226.3B | 148.7B | 14.8 | 15.054907 | CORE |
| MU | USD | 2026-12-03 | 788.8B | 183.2B | 126.9B | 91.0B | 9.3 | 6.428983 | CORE |
| AAPL | USD | 2026-09-26 | 4,938.2B | 478.8B | 132.2B | 136.1B | 37.4 | 38.244367 | CORE |
| MSFT | USD | 2026-09-30 | 3,429.1B | 346.4B | 142.6B | 60.0B | 24.0 | 24.119238 | CORE |
| AMZN | USD | 2026-09-30 | 2,938.0B | 797.5B | 134.8B | -46.9B | 33.8 | 22.146512 | CORE |
| TSM | USD | 2025-12-31 | 1,771.9B | 121.4B | 54.1B | 32.0B | 22.0 | 22.049378 | CORE |
| ORCL | USD | 2026-11-30 | 356.0B | 77.8B | 17.7B | -43.2B | 20.1 | 19.682713 | CORE |
| PLTR | USD | 2026-09-30 | 512.8B | 7.3B | 3.7B | 4.1B | 303.3 | 146.152229 | Needs over 50% growth a year |
| SHOP | USD | 2026-09-30 | 226.9B | 14.2B | 2.1B | 2.7B | 109.6 | 108.150317 | CORE |
| JPM | USD | 2026-09-30 | 818.5B | 203.2B | 66.0B | -84.2B | 12.4 | 13.055517 | CORE |
| COST | USD | 2026-11-22 | 467.5B | 311.6B | 9.7B | 9.5B | 48.0 | 48.217887 | CORE |
| XOM | USD | 2026-09-30 | 659.9B | 396.6B | 40.6B | 43.0B | 16.7 | 16.731913 | CORE |
| ASML | EUR | 2025-12-31 | 533.7B | 32.7B | 9.6B | 11.1B | 33.8 | 33.841134 | CORE |
| GILD | USD | 2026-09-30 | 204.1B | 31.0B | -3.9B | 13.8B | 41.8 | -52.69 | CORE |
| C | USD | 2026-09-30 | 183.1B | 93.1B | 19.3B | -1.7B | 11.2 | 10.889554 | CORE |
| MS | USD | 2026-09-30 | 257.0B | 80.2B | 20.5B | -58.3B | 13.1 | 13.225126 | CORE |
| WELL | USD | 2026-09-30 | 192.0B | 13.8B | 1.7B | 3.3B | 44.4 | -453.66 | Diluting too fast |
| NEE | USD | 2026-09-30 | 174.3B | 26.9B | 11.6B | 14.8B | 20.1 | 15.146061 | CORE |
| NU | USD | 2025-12-31 | 62.0B | 15.8B | 2.9B | 3.5B | 16.1 | 16.127834 | CORE |
| SOFI | USD | 2026-09-30 | 16.5B | 4.7B | 0.7B | -10.5B | 22.3 | 23.514259 | Diluting too fast |
| MELI | USD | 2026-09-30 | 74.3B | 38.5B | 1.9B | 12.3B | 39.3 | 40.066416 | CORE |
| PGR | USD | 2026-09-30 | 133.8B | 91.7B | 11.6B | 15.2B | 11.5 | 11.701924 | CORE |
| IBKR | USD | 2026-09-30 | 136.0B | 7.1B | 1.2B | 12.3B | 31.2 | 31.232311 | CORE |
| O | USD | 2026-09-30 | 56.0B | 6.2B | 1.4B | 4.1B | 14.3 | 41.202043 | Diluting too fast |
| TOST | USD | 2026-09-30 | 19.6B | 7.2B | 0.6B | 0.6B | 38.3 | 37.12522 | CORE |
| CROX | USD | 2026-09-30 | 6.3B | 4.1B | 0.7B | 0.8B | 9.4 | 10.525608 | CORE |
| TM | JPY | 2026-03-31 | 322.7B | 50,685.0B | 3,848.1B | 5,472.9B | 10.3 | 10.048216 | CORE |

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

**Candidates (strong, growing 8%+): 177 of 1,164 ranked. With 40%+ odds of 2.1x: 23.**

## 8. Top 40

| Rank | Ticker | Company | Score | P/E | Odds | Needs | Est. | Sales 3y | Sales recent | Shares | Checklist | Price | Industry | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | NVDA | NVIDIA | 96 | 14.8 | 59% | 15% | 19% | 101% | 99% | -1% | 8/11 | 77 | Semiconductors | Top 25 size |
| 2 | FUTU | Futu Holdings | 95 | 8.3 | 62% | 12% | 17% | 44% | 68% | -1% | 6/8 | 89 | Investment Banks/Brokers | Foreign filer |
| 3 | FIX | Comfort Systems | 87 | 25.2 | 54% | 15% | 17% | 30% | 53% | -1% | 8/8 | 55 | Engineering & Construction |  |
| 4 | ATAT | Atour Lifestyle | 87 | 18.3 | 53% | 17% | 18% | 62% | 41% | 3% | 6/8 | 69 | Hotels/Resorts/Cruise lines | Foreign filer, P/E from Robinhood |
| 5 | HALO | Halozyme Therapeutics | 85 | 24.2 | 59% | 11% | 14% | 28% | 43% | -4% | 6/11 | 60 | Biotechnology |  |
| 6 | EXEL | Exelixis | 85 | 20.4 | 52% | 10% | 11% | 13% | 10% | -5% | 8/10 | 69 | Pharmaceuticals: Major | Profit spike trimmed |
| 7 | EME | Emcor | 84 | 19.4 | 48% | 12% | 11% | 15% | 23% | -3% | 8/8 | 61 | Engineering & Construction |  |
| 8 | FICO | Fair Isaac | 83 | 15.5 | 44% | 13% | 11% | 19% | 27% | -3% | 8/9 | 72 | Financial Publishing/Services |  |
| 9 | IDCC | InterDigital | 82 | 28.8 | 51% | 10% | 10% | 22% | -2% | -5% | 9/10 | 46 | Packaged Software | P/E from Robinhood |
| 10 | CLS | Celestica | 82 | 22.9 | 52% | 13% | 14% | 20% | 67% | -2% | 7/11 | 55 | Electronic Components |  |
| 11 | IESC | IES | 80 | 12.8 | 47% | 15% | 15% | 23% | 33% | -0% | 6/8 | 69 | Engineering & Construction |  |
| 12 | ONON | On Holding | 78 | 17.2 | 44% | 18% | 16% | 35% | 30% | n/a | 6/8 | 53 | Apparel/Footwear | Foreign filer, Share count unknown |
| 13 | PODD | Insulet | 78 | 22.5 | 44% | 17% | 15% | 28% | 25% | 0% | 10/11 | 52 | Medical Specialties |  |
| 14 | META | Meta Platforms | 78 | 23.9 | 48% | 13% | 13% | 20% | 29% | -2% | 11/11 | 41 | Internet Software/Services | Top 25 size |
| 15 | VRT | Vertiv | 77 | 33.1 | 45% | 16% | 15% | 22% | 39% | 0% | 9/11 | 45 | Electronic Production Equipment |  |
| 16 | ENVA | Enova International | 77 | 10.8 | 53% | 10% | 11% | 22% | 22% | -8% | 4/7 | 73 | Finance/Rental/Leasing |  |
| 17 | CVSA | Covista Inc. | 76 | 17.3 | 40% | 10% | 8% | 10% | 11% | -8% | 8/8 | 64 | Other Consumer Services | P/E from Robinhood |
| 18 | ANF | Abercrombie & Fitch | 75 | 13.1 | 35% | 14% | 10% | 12% | 6% | -2% | 7/8 | 71 | Apparel/Footwear Retail |  |
| 19 | HTHT | H World | 74 | 24.2 | 39% | 12% | 9% | 22% | 11% | -0% | 7/8 | 57 | Hotels/Resorts/Cruise lines | Foreign filer |
| 20 | BZ | Kanzhun | 74 | 15.0 | 34% | 14% | 10% | 22% | 17% | 1% | 7/9 | 73 | Commercial Printing/Forms | Foreign filer, One-time gain trimmed, P/E from Robinhood |
| 21 | NU | Nu | 74 | 16.1 | 49% | 17% | 17% | 49% | 37% | 1% | 4/6 | 33 | Regional Banks | Foreign filer, P/E from Robinhood |
| 22 | FLOC | Flowco Holdings | 73 | 21.1 | 50% | 17% | 17% | 77% | 25% | n/a | 4/7 | 69 | Oilfield Services/Equipment | Share count unknown, P/E from Robinhood |
| 23 | CRM | Salesforce | 73 | 13.6 | 38% | 13% | 10% | 10% | 12% | -1% | 7/11 | 84 | Packaged Software | One-time gain trimmed, Profit spike trimmed |
| 24 | KSPI | Joint Stock Company Kaspi | 72 | 7.7 | 68% | 10% | 17% | 47% | 60% | -0% | 2/7 | 89 | Finance/Rental/Leasing | Foreign filer |
| 25 | MNSO | MINISO Group | 72 | 17.1 | 50% | 14% | 14% | 24% | 26% | 4% | 4/8 | 59 | Specialty Stores | Foreign filer |
| 26 | YMM | Full Truck Alliance Co. Ltd. American Depositary Shares (each representing 20 Class A Ordinary Shares) | 72 | 15.1 | 45% | 11% | 10% | 22% | 16% | -1% | 6/10 | 75 | Packaged Software | Foreign filer, One-time gain trimmed |
| 27 | APH | Amphenol | 72 | 32.4 | 39% | 16% | 13% | 22% | 60% | 1% | 9/11 | 41 | Electronic Components |  |
| 28 | EAT | Brinker | 71 | 18.2 | 29% | 16% | 10% | 12% | 9% | -0% | 7/8 | 77 | Restaurants |  |
| 29 | HRMY | Harmony Biosciences | 71 | 12.9 | 35% | 15% | 11% | 26% | 19% | -1% | 6/11 | 87 | Pharmaceuticals: Major |  |
| 30 | NBIX | Neurocrine | 69 | 23.1 | 38% | 17% | 14% | 24% | 41% | 1% | 6/11 | 62 | Biotechnology |  |
| 31 | CELH | Celsius | 69 | 37.1 | 40% | 22% | 18% | 57% | 36% | 4% | 6/9 | 24 | Beverages: Non-Alcoholic | P/E from Robinhood |
| 32 | AFRM | Affirm | 69 | 11.1 | 35% | 21% | 16% | 39% | 35% | 4% | 4/7 | 70 | Finance/Rental/Leasing |  |
| 33 | PDD | PDD Holdings | 69 | 9.2 | 38% | 20% | 16% | 48% | 14% | 3% | 5/9 | 87 | Department Stores | Foreign filer, One-time gain trimmed |
| 34 | DECK | Deckers Outdoor | 69 | 9.2 | 25% | 13% | 8% | 15% | 4% | -3% | 8/9 | 81 | Apparel/Footwear |  |
| 35 | TTD | Trade Desk | 66 | 20.5 | 34% | 16% | 12% | 22% | 4% | 0% | 6/11 | 70 | Packaged Software |  |
| 36 | TSM | Taiwan Semiconductor Manufacturing | 66 | 22.0 | 35% | 15% | 11% | 18% | 38% | -0% | 7/11 | 55 | Semiconductors | Top 25 size, Foreign filer, P/E from Robinhood |
| 37 | LRCX | Lam Research Corp | 65 | 26.5 | 31% | 12% | 9% | 10% | 54% | -3% | 10/11 | 41 | Industrial Machinery | Profit spike trimmed |
| 38 | SFM | Sprouts Farmers Market | 65 | 9.0 | 23% | 12% | 7% | 11% | 5% | -3% | 7/8 | 83 | Food Retail |  |
| 39 | STRL | Sterling Infrastructure | 65 | 24.3 | 27% | 16% | 11% | 12% | 105% | 0% | 8/8 | 55 | Engineering & Construction | Profit spike trimmed |
| 40 | MORN | Morningstar | 64 | 19.0 | 25% | 14% | 9% | 9% | 10% | -1% | 8/9 | 57 | Financial Publishing/Services | Profit spike trimmed |

## 9. Speculative top 15

| Rank | Ticker | Company | Score | Sales growth needed | Est. | Cash years | Shares | Industry | Flags |
|---|---|---|---|---|---|---|---|---|---|
| 1 | LEGN | Legend Biotech | 92 | 11% | 19% | 7.0 | 5% | Pharmaceuticals: Major | Foreign filer |
| 2 | FRSH | Freshworks | 91 | 9% | 9% | 99.0 | 1% | Packaged Software | One-time gain trimmed |
| 3 | HIMS | Hims & Hers Health | 89 | 7% | 18% | 99.0 | 3% | Medical/Nursing Services |  |
| 4 | ALNY | Alnylam Pharmaceuticals | 88 | 19% | 18% | 99.0 | 2% | Pharmaceuticals: Major | One-time gain trimmed |
| 5 | TWLO | Twilio | 88 | 11% | 6% | 99.0 | -6% | Packaged Software | One-time gain trimmed |
| 6 | SDRL | Seadrill Limited | 86 | 7% | 4% | 99.0 | -4% | Contract Drilling | Cyclical |
| 7 | FIVN | Five9 | 86 | 0% | 7% | 99.0 | 3% | Packaged Software | One-time gain trimmed |
| 8 | DKNG | DraftKings | 85 | 8% | 7% | 99.0 | 4% | Movies/Entertainment |  |
| 9 | LIVN | LivaNova | 84 | 11% | 7% | 99.0 | 1% | Medical Specialties | One-time gain trimmed |
| 10 | TPC | Tutor Perini | 82 | 2% | 4% | 99.0 | 1% | Engineering & Construction | Cyclical |
| 11 | PTON | Peloton Interactive | 82 | 5% | 3% | 99.0 | 7% | Other Consumer Services | Cyclical, P/E from Robinhood |
| 12 | CPNG | Coupang | 81 | 0% | 6% | 13.2 | 1% | Internet Retail |  |
| 13 | HUBS | HubSpot | 81 | 4% | 11% | 99.0 | 3% | Packaged Software | One-time gain trimmed |
| 14 | SONO | Sonos | 81 | 4% | 4% | 99.0 | -2% | Electronics/Appliances |  |
| 15 | ILMN | Illumina | 80 | 19% | 4% | 99.0 | -0% | Biotechnology |  |
