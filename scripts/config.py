"""Every cutoff in one place. Change a number here and nothing else needs editing."""
GOAL_MULTIPLE, GOAL_YEARS = 2.1, 5
MIN_MARKET_CAP = 2_000_000_000
MIN_DOLLAR_VOLUME = 5_000_000        # average traded per day
MIN_FISCAL_YEARS = 3                 # full years of filings
MAX_REPORT_AGE_US = 200              # days since the latest reported period ended
MAX_REPORT_AGE_FOREIGN = 500         # many foreign companies only file yearly
MAX_SHARE_GROWTH = 0.05              # per year, last 3 years
EXIT_PE_CAP = 35                     # year-5 P/E is never assumed above this
EXIT_PE_CAP_FINANCIAL = 18           # same, for banks, lenders, brokers and insurers
QUALITY_ROIC, QUALITY_GM, QUALITY_ROE = 0.15, 0.50, 0.15       # one of these marks a strong business
# What came next: middle yearly sales growth over the following 5 years, by past growth. 19,018 company-years, 2012-2020 (reports/growth_study.md)
PAST = [-0.20, -0.03, 0.045, 0.11, 0.17, 0.24, 0.37, 0.62]
NEXT_QUALITY = [0.00, 0.030, 0.049, 0.069, 0.090, 0.116, 0.161, 0.190]
NEXT_OTHER = [0.00, 0.028, 0.041, 0.055, 0.064, 0.066, 0.080, 0.100]
NEXT_CYCLICAL = [0.00, 0.034, 0.034, 0.045, 0.045, 0.050, 0.050, 0.055]
# The same study's 25th and 75th percentiles, used for the odds of reaching the growth a stock needs
LOW_QUALITY, HIGH_QUALITY = [-0.05, -0.008, 0.012, 0.030, 0.042, 0.045, 0.055, 0.075], [0.05, 0.066, 0.086, 0.111, 0.146, 0.186, 0.243, 0.335]
LOW_OTHER, HIGH_OTHER = [-0.08, -0.020, -0.001, 0.005, 0.007, -0.004, -0.005, 0.005], [0.06, 0.087, 0.078, 0.103, 0.128, 0.136, 0.166, 0.225]
LOW_CYCLICAL, HIGH_CYCLICAL = [-0.08, -0.020, -0.008, -0.007, -0.025, -0.016, -0.050, -0.030], [0.07, 0.100, 0.077, 0.096, 0.105, 0.130, 0.170, 0.175]
FULL_ODDS = 0.60                     # odds of 2.1x that earn full marks
TOP_N_FLAG = 25                      # flag the largest companies
VALUE_CHECKS = 50                    # how many get the full /value checklist
VALUE_TOP = 25                       # ranks up to here are rechecked after RECHECK_DAYS, the rest after RECHECK_DAYS_LOWER
FORECASTS = 75                       # how many get their real analyst sales forecast looked up (data/forecasts.csv)
FORECAST_REFRESH, FORECAST_EXPIRES = 45, 120                              # days until a forecast is looked up again / no longer used
MAX_SHARE_GROWTH_REIT = 0.10         # REITs must pay out most profit, so they issue shares to grow
HEAVY_INVESTORS = True               # keep profitable companies whose free cash flow is negative only because of heavy investment
HEAVY_MIN_ROIC = 0.10                # ...if they earn at least this on their capital
MAX_BUYBACK = -0.05                  # share count is never assumed to keep shrinking faster than this
UNKNOWN_SHARE_GROWTH = 0.02          # used when a company doesn't report share counts we can read
CYCLE_DROP = 0.15                    # sales fell this much in one of the last 8 years = cyclical
CYCLE_GROWTH_CAP = 0.20              # yearly sales growth credited to a cyclical company, before fading
CYCLICAL = ["precious metals", "steel", "aluminum", "metals/minerals", "oil & gas", "integrated oil", "coal", "oil refining", "marine shipping", "contract drilling", "chemicals: agricultural", "forest products", "agricultural commodities"]
BOOM_SALES, BOOM_MARGIN = 0.60, 0.15 # sales up this much AND profit margin this far above usual (and 1.5x it) = treated as cyclical
MAX_DIVIDEND_CREDIT = 0.06           # a dividend above this isn't assumed to last
HIGH_INFLATION = {"TRY", "ARS", "EGP", "NGN", "VES", "LBP", "IRR"}      # growth in these currencies is mostly inflation, so it can't be ranked
HIGH_DEBT = 4                        # flag when debt minus cash is above this many years of operating profit
PREDECESSOR = {2115436: 34088}       # company re-registered under a new SEC number: new -> old (Exxon Mobil, July 2026)
# --- Ethan's Dec 9, 2026 screen: the quant gates every candidate must pass ---
GATE_GROWTH_3Y, GATE_FORWARD, GATE_FORWARD_ALONE = 0.08, 0.10, 0.15       # 3-year sales growth 8%+ AND forward 10%+, or forward 15%+
GATE_SHARES = 0.04                   # share count growth over the last year
GATE_PEG = 3
GATE_FORWARD_PE = 60
NEAR = 0.85                          # returns within 85% of the industry's middle still pass (his list and this data group industries differently)
STRONG_RETURN, STRONG_RETURN_FIN = 0.25, 0.20                             # ...as does a high return in its own right
STRONG_FORWARD = 0.20                # forward growth this high makes up for 3-year growth below the industry's middle
MEMORY = {"MU", "SNDK", "SKHY"}      # memory chips: price-driven, capped at Hold in his screen
MIN_CANDIDATE_ANSWERS = 5
INDUSTRY_BAR = 0.08                  # checklist question 1
WEIGHTS = dict(checklist=0.30, forward=0.20, peg=0.20, durability=0.15, returns=0.05, growth=0.05, odds=0.05)   # Ethan, Dec 30, 2026: checklist data 30%
RECENT = (0.60, 0.25, 0.15)          # backward-looking scores: weight of the last 12 months, months 13-24 and months 25-36 (Ethan, Dec 30, 2026)
DURABLE_YEARS = 4                    # full years needed to judge a lasting edge
SPEC_WEIGHTS = dict(growth=0.40, margin=0.20, cash=0.20, dilution=0.20)
SPEC_MIN_SALES = 50_000_000          # below this there is too little to measure
DEAL_FORMS = ("DEFM14A", "PREM14A", "DEFM14C", "PREM14C", "SC 14D9", "SC 13E3")       # filings that usually mean the company is being bought (or is buying): Claude confirms
DEAL_DAYS = 270                      # how far back to look for them
BUYOUT_DAYS = 365                    # a confirmed buyout keeps a stock out this long unless data/buyouts.csv is changed
EST_PE, EST_GROWTH = 18, 0.08        # 5-year estimate: P/E drifts halfway to this, profit growth fades to this. Shown, not scored (fixed Dec 31, 2026, so it can be tested fairly)
MIN_ANSWERS = 6                      # checklist answers a stock needs before it can use one of the /value spots
VALUE_RULES = 4                      # raise by 1 when the /value rating rules change: every stock gets rechecked
RECHECK_DAYS, RECHECK_DAYS_LOWER = 30, 60                                 # /value results older than this are redone
MIN_UNIVERSE = 2000                  # fewer stocks than this means a broken download, so the old ranking is kept
# Data check passes only if both of these hold (set before seeing any results)
PASS_USABLE = 0.85
PASS_PE_MATCH = 0.85
PE_TOLERANCE = 0.15
STOCK_TYPES = {"stock", "adr", "reit", "mlp", "lp", "nyrs", "tracking"}
TRENDS = {                           # words looked for in the company description and industry (filter tags only)
    "AI": ["artificial intelligence", " ai ", "ai-", "machine learning"], "Automation": ["automation", "robot", "autonomous"],
    "Digital finance": ["digital payment", "payment processing", "payments", "fintech", "digital banking"], "Cloud": ["cloud", "data center", "software-as-a-service", "saas"],
    "Semiconductors": ["semiconductor", "integrated circuit", "wafer"], "Energy production": ["power generation", "electricity", "nuclear", "natural gas", "crude oil", "solar", "uranium", "renewable energy"],
    "Blockchain": ["blockchain", "bitcoin", "cryptocurrenc", "digital asset"]}
