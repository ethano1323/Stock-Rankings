# Data check, 2026-12-30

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

**Stocks estimated to reach 2.1x in 5 years: 12 of 1,164 ranked.**

## 8. Top 40

| Rank | Ticker | Company | Score | P/E | Needs | Est. | Sales 3y | Sales recent | Shares | Checklist | Price | Industry | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | NVDA | NVIDIA | 96 | 14.8 | 15% | 19% | 101% | 99% | -1% | 8/11 | 77 | Semiconductors | Top 25 size |
| 2 | FICO | Fair Isaac | 95 | 15.5 | 13% | 11% | 19% | 27% | -3% | 8/9 | 72 | Financial Publishing/Services |  |
| 3 | FUTU | Futu Holdings | 94 | 8.3 | 12% | 17% | 44% | 68% | -1% | 6/8 | 89 | Investment Banks/Brokers | Foreign filer |
| 4 | HG | Hamilton Insurance Group | 94 | 6.8 | 15% | 12% | 33% | 11% | -1% | 4/5 | 80 | Multi-Line Insurance | P/E from Robinhood, Few checklist answers |
| 5 | FHI | Federated Hermes | 94 | 10.4 | 9% | 7% | 8% | 13% | -4% | 7/7 | 84 | Investment Managers |  |
| 6 | ALV | Autoliv | 94 | 13.6 | 8% | 6% | 7% | 3% | -4% | 8/11 | 71 | Auto Parts: OEM |  |
| 7 | ANF | Abercrombie & Fitch | 93 | 13.1 | 14% | 10% | 12% | 6% | -2% | 7/8 | 71 | Apparel/Footwear Retail |  |
| 8 | DECK | Deckers Outdoor | 93 | 9.2 | 13% | 8% | 15% | 4% | -3% | 8/9 | 81 | Apparel/Footwear |  |
| 9 | SPNT | SiriusPoint | 93 | 6.0 | 10% | 7% | 15% | 7% | -10% | 4/5 | 83 | Property/Casualty Insurance | Few checklist answers |
| 10 | MTCH | Match | 93 | 13.4 | 8% | 5% | 3% | -0% | -5% | 8/11 | 81 | Internet Software/Services |  |
| 11 | FIX | Comfort Systems | 92 | 25.2 | 15% | 17% | 30% | 53% | -1% | 8/8 | 55 | Engineering & Construction |  |
| 12 | EME | Emcor | 92 | 19.4 | 12% | 11% | 15% | 23% | -3% | 8/8 | 61 | Engineering & Construction |  |
| 13 | THC | Tenet Healthcare | 92 | 10.4 | 10% | 5% | 4% | 5% | -6% | 6/8 | 88 | Hospital/Nursing Management | Profit spike trimmed |
| 14 | BZ | Kanzhun | 92 | 15.0 | 14% | 10% | 22% | 17% | 1% | 7/9 | 73 | Commercial Printing/Forms | Foreign filer, One-time gain trimmed, P/E from Robinhood |
| 15 | ATAT | Atour Lifestyle | 92 | 18.3 | 17% | 18% | 62% | 41% | 3% | 6/8 | 69 | Hotels/Resorts/Cruise lines | Foreign filer, P/E from Robinhood |
| 16 | YUMC | Yum China | 92 | 17.9 | 9% | 7% | 7% | 10% | -4% | 5/9 | 77 | Restaurants |  |
| 17 | VIRT | Virtu Financial | 92 | 9.6 | 8% | 4% | 15% | 29% | -6% | 5/5 | 82 | Investment Banks/Brokers | Profit spike trimmed, Cyclical, P/E from Robinhood, Few checklist answers |
| 18 | CVSA | Covista Inc. | 92 | 17.3 | 10% | 8% | 10% | 11% | -8% | 8/8 | 64 | Other Consumer Services | P/E from Robinhood |
| 19 | DVA | DaVita | 91 | 11.1 | 10% | 6% | 6% | 5% | -7% | 7/8 | 90 | Medical/Nursing Services | High debt |
| 20 | EAT | Brinker | 91 | 18.2 | 16% | 10% | 12% | 9% | -0% | 7/8 | 77 | Restaurants |  |
| 21 | PRI | Primerica | 91 | 9.9 | 9% | 6% | 7% | 8% | -5% | 4/6 | 63 | Life/Health Insurance |  |
| 22 | EXEL | Exelixis | 91 | 20.4 | 10% | 11% | 13% | 10% | -5% | 8/10 | 69 | Pharmaceuticals: Major | Profit spike trimmed |
| 23 | TIMB | TIM S.A. | 91 | 11.7 | 10% | 7% | 7% | 5% | -0% | 7/8 | 81 | Wireless Telecommunications | Foreign filer |
| 24 | SFM | Sprouts Farmers Market | 91 | 9.0 | 12% | 7% | 11% | 5% | -3% | 7/8 | 83 | Food Retail |  |
| 25 | ONON | On Holding | 91 | 17.2 | 18% | 16% | 35% | 30% | n/a | 6/8 | 53 | Apparel/Footwear | Foreign filer, Share count unknown |
| 26 | PODD | Insulet | 90 | 22.5 | 17% | 15% | 28% | 25% | 0% | 10/11 | 52 | Medical Specialties |  |
| 27 | HTHT | H World | 90 | 24.2 | 12% | 9% | 22% | 11% | -0% | 7/8 | 57 | Hotels/Resorts/Cruise lines | Foreign filer |
| 28 | PYPL | PayPal | 90 | 9.8 | 9% | 6% | 6% | 5% | -6% | 6/8 | 89 | Miscellaneous Commercial Services |  |
| 29 | NWG | NatWest Group | 90 | 7.6 | 4% | 4% | 22% | 3% | -7% | 3/5 | 93 | Major Banks | Foreign filer, Cyclical, Few checklist answers |
| 30 | IESC | IES | 90 | 12.8 | 15% | 15% | 23% | 33% | -0% | 6/8 | 69 | Engineering & Construction |  |
| 31 | IDCC | InterDigital | 90 | 28.8 | 10% | 10% | 22% | -2% | -5% | 9/10 | 46 | Packaged Software | P/E from Robinhood |
| 32 | PGR | Progressive | 89 | 11.5 | 10% | 12% | 21% | 6% | 0% | 4/5 | 47 | Multi-Line Insurance | Few checklist answers |
| 33 | CRM | Salesforce | 89 | 13.6 | 13% | 10% | 10% | 12% | -1% | 7/11 | 84 | Packaged Software | One-time gain trimmed, Profit spike trimmed |
| 34 | UHS | Universal Health Services | 89 | 7.7 | 10% | 6% | 9% | 8% | -5% | 6/8 | 91 | Hospital/Nursing Management |  |
| 35 | GNTX | Gentex | 89 | 10.2 | 11% | 6% | 10% | 4% | -2% | 8/11 | 86 | Auto Parts: OEM |  |
| 36 | CLS | Celestica | 89 | 22.9 | 13% | 14% | 20% | 67% | -2% | 7/11 | 55 | Electronic Components |  |
| 37 | VRT | Vertiv | 89 | 33.1 | 16% | 15% | 22% | 39% | 0% | 9/11 | 45 | Electronic Production Equipment |  |
| 38 | HRMY | Harmony Biosciences | 88 | 12.9 | 15% | 11% | 26% | 19% | -1% | 6/11 | 87 | Pharmaceuticals: Major |  |
| 39 | META | Meta Platforms | 88 | 23.9 | 13% | 13% | 20% | 29% | -2% | 11/11 | 41 | Internet Software/Services | Top 25 size |
| 40 | HRB | H&R Block | 87 | 8.0 | 7% | 6% | 4% | 10% | -6% | 6/8 | 90 | Other Consumer Services |  |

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
