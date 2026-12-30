"""Every cutoff in one place. Change a number here and nothing else needs editing."""
GOAL_MULTIPLE, GOAL_YEARS = 2.1, 5
MIN_MARKET_CAP = 2_000_000_000
MIN_DOLLAR_VOLUME = 5_000_000        # average traded per day
MIN_FISCAL_YEARS = 3                 # full years of filings
MAX_REPORT_AGE_US = 200              # days since the latest reported period ended
MAX_REPORT_AGE_FOREIGN = 500         # many foreign companies only file yearly
MAX_SHARE_GROWTH = 0.05              # per year, last 3 years
MAX_NEEDED_GROWTH = 0.50             # per year
EXIT_PE_CAP = 35                     # year-5 P/E is never assumed above this
TOP_N_FLAG = 25                      # flag the largest companies
VALUE_CHECKS = 15                    # how many get the full /value checklist
MAX_SHARE_GROWTH_REIT = 0.05         # REITs must pay out most profit, so they issue shares to grow. 0.10 would let more in
HEAVY_INVESTORS = False              # True = keep profitable companies whose free cash flow is negative only because of heavy investment
HEAVY_MIN_ROIC = 0.10                # ...if they earn at least this on their capital
PREDECESSOR = {2115436: 34088}       # company re-registered under a new SEC number: new -> old (Exxon Mobil, July 2026)
INDUSTRY_BAR = 0.08                  # checklist question 1
WEIGHTS = dict(gap=0.50, checklist=0.35, price=0.15)
SPEC_WEIGHTS = dict(growth=0.40, margin=0.20, cash=0.20, dilution=0.20)
SPEC_MIN_SALES = 50_000_000          # below this there is too little to measure
RECHECK_DAYS = 30                    # /value results older than this are redone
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
