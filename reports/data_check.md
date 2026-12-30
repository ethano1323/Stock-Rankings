# Data check, 2026-12-30

## Verdict: PASS

| Test | Result | Needed |
|---|---|---|
| $2B+ stocks that trade enough, with usable, current SEC data | 88.9% (1,803 of 2,028) | 85% |
| P/E from filings within 15% of Robinhood's (REITs excluded) | 87.2% of 1,320 | 85% |
| Robinhood batches that failed | 0 | 0 |

Filings missing from the SEC's bulk file: 139. Read directly: 139. Couldn't be read: 0. Companies not checked: 0.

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
| Under $2B market cap | 3,385 | BKE, ULCC, TRAX, ATEX, FORTY |
| CORE | 1,124 | AAPL, GOOGL, MSFT, NVDA, AVGO |
| Too thinly traded | 609 | IDCBY, ACGBY, BACHY, CIHKY, CSUAY |
| SPECULATIVE | 361 | INTC, CRWD, SONY, NET, BA |
| No SEC financials | 162 | ANT, SPCX, SKHY, TCEHY, RHHBY |
| Diluting over 5% a year | 150 | PANW, WELL, HDB, PLD, NEM |
| Negative free cash flow | 91 | AMZN, ORCL, MS, SO, DUK |
| Latest report too old | 63 | TSM, TM, HTHIY, SMFG, ATEYY |
| Needs over 50% growth a year | 60 | TSLA, AMD, PLTR, SHOP, ARM |
| Second share class | 42 | GOOG, BRK.A, PBR.A, HEI.A, FOX |
| Under 3 years of filings | 15 | LLYVK, CBC, FPS, MANE, GRDN |
| No usable P/E | 2 | GFL, TU |

`CORE` gets ranked. `SPECULATIVE` gets its own list and score.

## 3. Data available, $2B+ stocks that trade enough

| Number | Checklist | Regular (1,663) | Bank (124) | Lender/Broker (79) | Insurer (73) | REIT (89) |
|---|---|---|---|---|---|---|
| revenue | 1, 2, 12 | 90% | 76% | 85% | 92% | 96% |
| gross_profit | 2, 11, 13 | 65% | 2% | 25% | 7% | 24% |
| ebit | 11 | 85% | 13% | 43% | 30% | 73% |
| net_income | 11 | 92% | 85% | 94% | 92% | 98% |
| fcf | 2, 11 | 92% | 85% | 94% | 90% | 98% |
| roic | 2, 11, 13, 15 | 80% | 10% | 42% | 30% | 73% |
| rnd | 6, 7, 8 | 49% | 3% | 10% | 1% | 1% |
| sbc | 14 | 87% | 70% | 76% | 81% | 93% |
| share_growth | 14 | 89% | 83% | 87% | 89% | 97% |
| revenue_growth_3y | 1, 2 | 88% | 73% | 84% | 90% | 94% |

Missing R&D usually means the company reports none.

## 4. Growth needed for 2.1x, CORE plus those needing too much

| 10th pct | 25th | Middle | 75th | 90th |
|---|---|---|---|---|
| 9.0% | 11.9% | 15.5% | 23.0% | 36.9% |

## 5. CORE by sector

| Sector | Stocks |
|---|---|
| Finance | 275 |
| Technology Services | 94 |
| Producer Manufacturing | 93 |
| Electronic Technology | 90 |
| Health Technology | 65 |
| Consumer Services | 59 |
| Consumer Non-Durables | 58 |
| Retail Trade | 56 |
| Industrial Services | 46 |
| Commercial Services | 43 |
| Transportation | 42 |
| Process Industries | 37 |
| Energy Minerals | 35 |
| Non-Energy Minerals | 35 |
| Consumer Durables | 26 |
| Distribution Services | 22 |
| Health Services | 19 |
| Utilities | 17 |
| Communications | 10 |
| Miscellaneous | 2 |

## 6. Spot check

| Ticker | Currency | Data through | Market cap | Revenue | Net income | FCF | My P/E | Robinhood P/E | Result |
|---|---|---|---|---|---|---|---|---|---|
| NVDA | USD | 2026-10-25 | 3,334.3B | 361.8B | 226.3B | 148.7B | 14.7 | 15.054907 | CORE |
| AAPL | USD | 2026-09-26 | 4,950.1B | 478.8B | 132.2B | 136.1B | 37.5 | 38.244367 | CORE |
| MSFT | USD | 2026-09-30 | 3,426.5B | 346.4B | 142.6B | 60.0B | 24.0 | 24.119238 | CORE |
| TSM | USD | 2024-12-31 | 1,765.7B | 88.3B | 35.3B | 26.5B | 50.0 | 22.049378 | Latest report too old |
| PLTR | USD | 2026-09-30 | 506.5B | 7.3B | 3.7B | 4.1B | 299.6 | 146.152229 | Needs over 50% growth a year |
| SHOP | USD | 2026-09-30 | 225.3B | 14.2B | 2.1B | 2.7B | 108.9 | 108.150317 | Needs over 50% growth a year |
| JPM | USD | 2026-09-30 | 818.0B | 203.2B | 66.0B | -84.2B | 12.4 | 13.055517 | CORE |
| COST | USD | 2026-11-22 | 466.6B | 311.6B | 9.7B | 9.5B | 47.9 | 48.217887 | CORE |
| XOM | USD | 2026-09-30 | 659.5B | 396.6B | 40.6B | 43.0B | 16.2 | 16.731913 | CORE |
| ASML | EUR | 2025-12-31 | 525.7B | 32.7B | 9.6B | 11.1B | 33.8 | 33.841134 | CORE |
| GILD | USD | 2026-09-30 | 204.5B | 31.0B | -3.9B | 13.8B | 41.9 | -52.69 | CORE |
| C | USD | 2026-09-30 | 182.9B | 93.1B | 19.3B | -1.7B | 9.5 | 10.889554 | CORE |
| MS | USD | 2026-09-30 | 257.7B | 80.2B | 20.5B | -58.3B | 13.1 | 13.225126 | Negative free cash flow |
| NEE | USD | 2026-09-30 | 174.4B | 26.9B | 11.6B | 14.8B | 20.1 | 15.146061 | CORE |
| PGR | USD | 2026-09-30 | 133.8B | 91.7B | 11.6B | 15.2B | 11.5 | 11.701924 | CORE |
| O | USD | 2026-09-30 | 56.3B | 6.2B | 1.4B | 4.1B | 14.4 | 41.202043 | Diluting over 5% a year |
| CROX | USD | 2026-09-30 | 6.3B | 4.1B | 0.7B | 0.8B | 9.4 | 10.525608 | CORE |

## 7. Largest problems to fix

| Ticker | Name | Type | Exchange | Market cap | Problem | Last data |
|---|---|---|---|---|---|---|
| ANT | Anthropic | stock | XNAS | 2,065.3B | No SEC financials |  |
| SPCX | SpaceX | stock | XNAS | 2,033.0B | No SEC financials |  |
| TSM | Taiwan Semiconductor Manufacturing | adr | XNYS | 1,765.7B | Latest report too old | 2024-12-31 |
| SKHY | SK hynix Inc. ADR | adr | XNAS | 793.4B | No SEC financials |  |
| TCEHY | Tencent | adr | OTCM | 412.1B | No SEC financials | no SEC match |
| RHHBY | Roche | adr | OTCM | 381.6B | No SEC financials | no SEC match |
| CICHY | China Construction Bank Corporation | adr | OTCM | 362.2B | No SEC financials | no SEC match |
| TM | Toyota | adr | XNYS | 323.7B | Latest report too old | 2025-03-31 |
| NSRGY | Nestle | adr | OTCM | 257.2B | No SEC financials | no SEC match |
| LRLCY | L'Oréal S.A. ADR | adr | OTCM | 256.1B | No SEC financials | no SEC match |
| SIEGY | Siemens | adr | OTCM | 221.2B | No SEC financials | no SEC match |
| ALIZY | Allianz SE | adr | OTCM | 193.8B | No SEC financials | no SEC match |
| LVMUY | LVMH Moet Hennessy Louis Vuitton | adr | OTCM | 192.4B | No SEC financials | no SEC match |
| CMWAY | Commonwealth Bank of Australia | adr | OTCM | 175.6B | No SEC financials | no SEC match |
| HTHIY | Hitachi | adr | OTCM | 166.7B | Latest report too old | 2011-03-31 |
| RYCEY | Rolls-Royce | adr | OTCM | 155.0B | No SEC financials | no SEC match |
| SFTBY | SoftBank | adr | OTCM | 151.9B | No SEC financials | no SEC match |
| SBGSY | Schneider Electric SE ADR | adr | OTCM | 150.9B | No SEC financials | no SEC match |
| DTEGY | Deutsche Telekom | adr | OTCM | 150.4B | No SEC financials |  |
| RCRUY | Recruit | adr | OTCM | 149.7B | No SEC financials | no SEC match |
| FRCOY | Fast Retailing | adr | OTCM | 148.9B | No SEC financials | no SEC match |
| SAFRY | Safran | adr | OTCM | 144.4B | No SEC financials | no SEC match |
| SMFG | Sumitomo Mitsui Financial Group, Inc ADR | adr | XNYS | 138.7B | Latest report too old | 2025-03-31 |
| DBSDY | DBS Group | adr | OTCM | 133.9B | No SEC financials | no SEC match |
| HESAY | Hermes | adr | OTCM | 133.6B | No SEC financials | no SEC match |

| Ticker | My P/E | Robinhood P/E | Data through |
|---|---|---|---|
| TTE | 14.7 | 8.4 | 2025-12-31 |
| UBS | 18.5 | 14.0 | 2025-12-31 |
| BX | 39.3 | 25.7 | 2026-09-30 |
| IBKR | 115.4 | 31.2 | 2026-09-30 |
| CVNA | 50.2 | 34.1 | 2026-09-30 |
| AEM | 18.8 | 13.6 | 2025-12-31 |
| FDX | 8.4 | 17.0 | 2026-09-30 |
| NU | 21.9 | 16.1 | 2025-12-31 |
| KMB | 18.6 | 10.2 | 2026-09-30 |
| WPM | 41.3 | 29.1 | 2025-12-31 |
| B | 11.3 | 8.9 | 2025-12-31 |
| MDLN | 92.5 | 61.3 | 2026-09-26 |
| OXY | 7.0 | 12.3 | 2026-09-30 |
| DVN | 14.0 | 11.0 | 2026-09-30 |
| FNV | 44.1 | 30.8 | 2025-12-31 |
| WAT | 479.8 | 208.8 | 2026-10-03 |
| MT | 14.9 | 25.7 | 2025-12-31 |
| FERG | 23.0 | 19.8 | 2025-12-31 |
| TKO | 147.6 | 59.1 | 2026-09-30 |
| FOXA | 20.6 | 15.7 | 2026-09-30 |
| ESLT | 74.6 | 59.4 | 2025-12-31 |
| STM | 239.4 | 77.1 | 2025-12-31 |
| MLM | 17.3 | 15.0 | 2026-09-30 |
| RPRX | 57.4 | 44.2 | 2026-09-30 |
| ALC | 39.3 | 56.7 | 2025-12-31 |

Filings that couldn't be read: 0

## 8. Top 40

| Rank | Ticker | Company | Score | P/E | Needs | Est. | Sales 3y | Sales recent | Shares | Checklist | Price | Industry | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | KGC | Kinross Gold | 90 | 8.9 | 13% | 22% | 27% | 37% | -2% | 7/8 | 90 | Precious Metals | Foreign filer |
| 2 | MU | Micron Technology | 90 | 6.2 | 17% | 34% | 104% | 366% | 1% | 8/11 | 98 | Semiconductors | Top 25 size |
| 3 | LVS | Las Vegas Sands | 89 | 14.0 | 13% | 20% | 47% | 6% | -3% | 7/8 | 77 | Casinos/Gaming |  |
| 4 | SNDK | Sandisk Corporation | 89 | 11.5 | 17% | 31% | 49% | 378% | 0% | 9/11 | 88 | Computer Peripherals | Profit spike trimmed |
| 5 | NVDA | NVIDIA | 87 | 14.7 | 15% | 34% | 101% | 99% | -1% | 8/11 | 78 | Semiconductors | Top 25 size |
| 6 | HMY | Harmony Gold | 87 | 5.1 | 12% | 23% | 30% | 39% | 0% | 6/8 | 98 | Precious Metals | Foreign filer |
| 7 | SKYW | SkyWest | 86 | 7.6 | 8% | 13% | 11% | 7% | -7% | 5/8 | 95 | Airlines | Profit spike trimmed |
| 8 | RDN | Radian | 86 | 8.3 | 6% | 15% | 0% | 86% | -6% | 4/6 | 92 | Specialty Insurance |  |
| 9 | FUTU | Futu Holdings | 86 | 8.3 | 12% | 28% | 44% | 68% | -1% | 5/7 | 89 | Investment Banks/Brokers | Foreign filer |
| 10 | NWG | NatWest Group | 86 | 7.6 | 3% | 12% | 22% | 3% | -7% | 2/4 | 93 | Major Banks | Foreign filer, Few checklist answers |
| 11 | TKC | Turkcell | 85 | 7.6 | 12% | 21% | 37% | 11% | -0% | 5/9 | 94 | Wireless Telecommunications | Foreign filer |
| 12 | PLGO | Pelagos Insurance Capital | 85 | 6.5 | -7% | 16% | 18% | 9% | -18% | 2/4 | 92 | Multi-Line Insurance | Few checklist answers |
| 13 | FICO | Fair Isaac | 85 | 15.7 | 13% | 15% | 19% | 27% | -3% | 8/9 | 71 | Financial Publishing/Services |  |
| 14 | TCOM | Trip.com Group | 85 | 13.0 | 17% | 25% | 45% | 22% | 0% | 8/9 | 70 | Other Consumer Services | Foreign filer, One-time gain trimmed, P/E mismatch |
| 15 | SPNT | SiriusPoint | 85 | 6.0 | 4% | 10% | 15% | 7% | -10% | 3/4 | 84 | Property/Casualty Insurance | Few checklist answers |
| 16 | GFI | Gold Fields | 84 | 9.0 | 12% | 26% | 27% | 68% | 0% | 4/6 | 83 | Precious Metals | Foreign filer |
| 17 | AGO | Assured Guaranty | 84 | 8.8 | 5% | 11% | 15% | -20% | -9% | 2/4 | 95 | Specialty Insurance | Few checklist answers |
| 18 | TAL | TAL Education Group | 84 | 19.6 | 12% | 24% | 43% | 34% | -4% | 5/8 | 62 | Miscellaneous Commercial Services | Foreign filer, One-time gain trimmed |
| 19 | CVSA | Covista Inc. | 84 | 14.7 | 7% | 11% | 10% | 11% | -8% | 8/8 | 70 | Other Consumer Services |  |
| 20 | VIRT | Virtu Financial | 84 | 12.6 | 7% | 14% | 15% | 29% | -6% | 4/4 | 71 | Investment Banks/Brokers | P/E mismatch, Few checklist answers |
| 21 | AGX | Argan | 83 | 29.4 | 20% | 25% | 28% | 59% | -1% | 8/8 | 53 | Engineering & Construction | Profit spike trimmed |
| 22 | WTM | White Mountains Insurance | 83 | 4.9 | 12% | 16% | 48% | -6% | -4% | 3/5 | 85 | Multi-Line Insurance | Few checklist answers |
| 23 | EME | Emcor | 83 | 19.3 | 12% | 16% | 15% | 23% | -3% | 8/8 | 61 | Engineering & Construction |  |
| 24 | HG | Hamilton Insurance Group | 83 | 3.9 | 15% | 16% | 33% | 11% | -1% | 3/4 | 82 | Multi-Line Insurance | Few checklist answers |
| 25 | IDCC | InterDigital | 83 | 21.2 | 9% | 14% | 22% | -2% | -5% | 9/10 | 59 | Packaged Software |  |
| 26 | ATAT | Atour Lifestyle | 82 | 22.3 | 17% | 31% | 62% | 41% | 3% | 6/8 | 57 | Hotels/Resorts/Cruise lines | Foreign filer |
| 27 | FIX | Comfort Systems | 82 | 31.1 | 22% | 26% | 30% | 53% | -1% | 8/8 | 47 | Engineering & Construction | Profit spike trimmed |
| 28 | ANF | Abercrombie & Fitch | 82 | 13.1 | 14% | 14% | 12% | 6% | -2% | 7/8 | 70 | Apparel/Footwear Retail |  |
| 29 | DECK | Deckers Outdoor | 82 | 9.2 | 13% | 11% | 15% | 4% | -3% | 8/9 | 83 | Apparel/Footwear |  |
| 30 | EXEL | Exelixis | 82 | 20.3 | 10% | 15% | 13% | 10% | -5% | 8/10 | 67 | Pharmaceuticals: Major | Profit spike trimmed |
| 31 | FCNCA | First Citizens Bank | 82 | 9.2 | 9% | 13% | 23% | 1% | -6% | 2/4 | 91 | Regional Banks | Few checklist answers |
| 32 | IESC | IES | 82 | 12.8 | 15% | 20% | 23% | 33% | -0% | 6/8 | 69 | Engineering & Construction |  |
| 33 | FTI | TechnipFMC | 82 | 23.8 | 12% | 15% | 14% | 10% | -3% | 6/9 | 59 | Oilfield Services/Equipment | Profit spike trimmed |
| 34 | EXPE | Expedia | 82 | 16.7 | 7% | 10% | 8% | 13% | -7% | 6/8 | 68 | Other Consumer Services | Profit spike trimmed |
| 35 | JEF | Jefferies | 82 | 10.3 | 7% | 12% | 15% | 17% | -5% | 3/7 | 82 | Investment Banks/Brokers |  |
| 36 | ONON | On Holding | 82 | 17.2 | 20% | 23% | 35% | 30% | n/a | 6/8 | 50 | Apparel/Footwear | Foreign filer |
| 37 | USAC | USA Compression Partners, LP | 82 | 24.9 | 8% | 15% | 12% | 38% | n/a | 5/6 | 58 | Oilfield Services/Equipment | Profit spike trimmed |
| 38 | DVA | DaVita | 82 | 11.1 | 8% | 7% | 6% | 5% | -7% | 7/8 | 89 | Medical/Nursing Services |  |
| 39 | DBX | Dropbox | 82 | 17.9 | 5% | 10% | 3% | 1% | -9% | 7/9 | 74 | Packaged Software |  |
| 40 | PDD | PDD Holdings | 81 | 9.3 | 20% | 23% | 48% | 14% | 3% | 5/9 | 86 | Department Stores | Foreign filer, One-time gain trimmed |

## 9. Speculative top 15

| Rank | Ticker | Company | Score | Sales growth needed | Est. | Cash years | Shares | Industry |
|---|---|---|---|---|---|---|---|---|
| 1 | APO | Apollo Global Management | 99 | 6% | 16% | 99.0 | 0% | Investment Managers |
| 2 | RNG | RingCentral | 98 | -0% | 7% | 99.0 | -2% | Packaged Software |
| 3 | ALNY | Alnylam Pharmaceuticals | 96 | 20% | 30% | 99.0 | 2% | Pharmaceuticals: Major |
| 4 | FRSH | Freshworks | 95 | 8% | 13% | 99.0 | 1% | Packaged Software |
| 5 | BLKB | Blackbaud | 94 | -6% | 3% | 99.0 | -3% | Packaged Software |
| 6 | SNAP | Snap | 93 | -5% | 10% | 99.0 | 2% | Packaged Software |
| 7 | LEGN | Legend Biotech | 93 | 14% | 47% | 7.0 | 5% | Pharmaceuticals: Major |
| 8 | BILL | BILL Holdings | 93 | 6% | 11% | 99.0 | -2% | Packaged Software |
| 9 | DKNG | DraftKings | 93 | 9% | 18% | 99.0 | 4% | Movies/Entertainment |
| 10 | TWLO | Twilio | 93 | 10% | 11% | 99.0 | -6% | Packaged Software |
| 11 | GPN | Global Payments | 93 | -6% | 16% | 33.0 | -4% | Packaged Software |
| 12 | SDRL | Seadrill Limited | 91 | 5% | 11% | 99.0 | -4% | Contract Drilling |
| 13 | BHC | Bausch Health Companies | 90 | -32% | 9% | 99.0 | 1% | Pharmaceuticals: Other |
| 14 | AXSM | Axsome Therapeutics | 90 | 29% | 44% | 3.8 | 7% | Biotechnology |
| 15 | HIMS | Hims & Hers Health | 89 | 7% | 29% | 99.0 | 3% | Medical/Nursing Services |
