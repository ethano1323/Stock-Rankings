import json
from pathlib import Path
import pandas as pd, requests, streamlit as st

D = Path(__file__).parent / "data"
st.set_page_config(page_title="Gameplan Ranker", page_icon="📈", layout="wide")
QTEXT = {"Q1": "1. Industry growth vs. 8%", "Q2": "2. Gaining on rivals", "Q6": "6. Continuous improvement (partly)", "Q7": "7. R&D commitment", "Q8": "8. R&D pays off", "Q11": "11. Creates economic value",
         "Q12": "12. Growth makes cash", "Q13": "13. Durable margins", "Q14": "14. Dilution discipline", "Q15": "15. Capital allocation", "Q20": "20. Widening advantage (partly)"}
ORDER = ["Buy", "Overweight", "Hold", "Pass for Now", "Fade"]


def secret(k):
    try:
        return st.secrets.get(k)
    except Exception:
        return None


def github(method, path, **kw):
    try:
        return requests.request(method, f"https://api.github.com/repos/{secret('REPO')}/actions/workflows/stock-data.yml{path}",
                                headers={"Authorization": f"Bearer {secret('GH_TOKEN')}", "Accept": "application/vnd.github+json"}, timeout=20, **kw)
    except requests.RequestException:
        return None


def running():
    r = github("GET", "/runs?per_page=5")
    if r is None or not r.ok:
        return None
    return any(x["status"] != "completed" for x in r.json()["workflow_runs"])


def run_now():
    if not (secret("GH_TOKEN") and secret("REPO")):
        return st.sidebar.error("Add GH_TOKEN and REPO in the app's Secrets first (README step 6).")
    busy = running()
    if busy is None:
        return st.sidebar.error("GitHub refused. Check the GH_TOKEN and REPO secrets.")
    if busy:
        return st.sidebar.info("A run is already going.")
    r = github("POST", "/dispatches", json={"ref": secret("BRANCH") or "main"})
    if r is not None and r.ok:
        st.sidebar.success("Started. The page updates after the run finishes.")
    else:
        st.sidebar.error(f"GitHub refused ({getattr(r, 'status_code', 'no answer')}). The token needs Actions: Read and write.")


@st.cache_data(ttl=300)
def load(stamp):
    d = pd.read_csv(D / "rankings.csv", keep_default_na=False, na_values=[""])
    for c in ("trends", "alerts", "why", "sector", "industry", "name"):
        d[c] = d[c].fillna("")
    v = pd.read_csv(D / "value_checks.csv", keep_default_na=False) if (D / "value_checks.csv").exists() else pd.DataFrame(columns=["symbol", "date", "rating", "yes_count", "summary", "rules"])
    v = v[pd.to_numeric(v["rules"], errors="coerce") >= 2] if "rules" in v else v.iloc[:0]          # ratings made under older rules are hidden
    v = v.drop_duplicates("symbol", keep="last").rename(columns={"date": "value_date", "rating": "value_rating"})
    return d.merge(v[["symbol", "value_date", "value_rating", "yes_count", "summary"]], on="symbol", how="left")


st.title("Gameplan Ranker")
st.sidebar.button("▶ Run now", on_click=run_now, type="primary", width="stretch")
if not (D / "rankings.csv").exists():
    st.info("No ranking yet. Press **Run now**, or start it from the repo's Actions tab.")
    st.stop()
last = json.loads((D / "last_run.json").read_text())
d = load(last["time"])
st.caption(f"Goal: 2.1x in 5 years (16.0% a year). Updated {last['time']}. {last['checked']:,} stocks checked, {last['ranked']:,} ranked, {last['speculative']:,} speculative. Research tool, not financial advice.")
if not last["data_ok"]:
    st.warning("The data check didn't pass on this run, so treat these ranks as a draft. Details: `reports/data_check.md` in the repo.")
if last["backup"]:
    st.warning("Robinhood's stock list didn't load, so this run used the saved copy.")

S = st.sidebar
S.header("Filters")
find = S.text_input("Ticker or name")
sec = S.multiselect("Sector", sorted(x for x in d.sector.unique() if x))
ind = S.multiselect("Industry", sorted(x for x in (d[d.sector.isin(sec)] if sec else d).industry.unique() if x))
CAPS = {"Mid ($2B-$10B)": (2e9, 1e10), "Large ($10B-$200B)": (1e10, 2e11), "Mega ($200B+)": (2e11, 1e15)}
cap = S.multiselect("Market cap", list(CAPS))
trend = S.multiselect("Trend", sorted({t for x in d.trends for t in x.split("|") if t}))
pe = S.number_input("Highest P/E (0 = any)", 0, 500, 0, 5)
need = S.number_input("Highest growth needed, % (0 = any)", 0, 100, 0, 5)
where = S.radio("Company", ["All", "US filers", "Foreign filers"], horizontal=True)
pays = S.checkbox("Pays a dividend")


def keep(x):
    if find:
        x = x[x.symbol.str.contains(find, case=False, regex=False) | x.name.str.contains(find, case=False, regex=False)]
    if sec: x = x[x.sector.isin(sec)]
    if ind: x = x[x.industry.isin(ind)]
    if cap: x = x[pd.concat([x.market_cap.ge(a) & x.market_cap.lt(b) for a, b in (CAPS[c] for c in cap)], axis=1).any(axis=1)]
    if trend: x = x[x.trends.map(lambda s: bool(set(s.split("|")) & set(trend))).astype(bool)]
    if pe: x = x[x.pe <= pe]
    if need: x = x[x.needed_growth.fillna(x.sales_growth_needed) <= need / 100]
    if where != "All": x = x[x.foreign == (where == "Foreign filers")]
    if pays: x = x[x.dividend_yield > 0]
    return x


def table(x, cols, key):
    x = x.copy()
    x["market_cap"] = x.market_cap / 1e9
    for c in ("odds", "needed_growth", "expected_growth", "sales_growth_needed", "sales_growth_est", "margin_change", "share_growth"):
        x[c] = x[c] * 100
    for c in ("alerts", "trends"):
        x[c] = x[c].str.replace("|", ", ", regex=False)
    x["passed"] = [f"{int(a)}/{int(b)}" if pd.notna(b) else "" for a, b in zip(x.yes, x.answered)]
    x["move"] = [("new" if pd.isna(o) else f"{int(o - r):+d}" if o != r else "-") if pd.notna(r) else "" for o, r in zip(x.old_rank, x["rank"])]
    N, T = st.column_config.NumberColumn, st.column_config.TextColumn
    cfg = dict(rank=N("Rank", format="%d"), spec_rank=N("Rank", format="%d"), move=T("Move", help="Change since the last ranking; new = wasn't in the top 100"), symbol=T("Ticker"), name=T("Company"), score=N("Score", format="%.0f"),
               spec_score=N("Score", format="%.0f"), value_rating=T("/value"), odds=N("Odds of 2.1x", format="%.0f%%", help="How often similar companies grew as fast as this stock needs. A rough guide, not a forecast"), needed_growth=N("Growth needed", format="%.0f%%"),
               expected_growth=N("Growth est.", format="%.0f%%"), passed=T("Checklist", help="Data questions scoring 60+, out of those answered"), pe=N("P/E", format="%.1f", help="After trimming one-time gains"), market_cap=N("Cap ($B)", format="%.1f"),
               sector=T("Sector"), industry=T("Industry"), alerts=T("Flags"), trends=T("Trends"), why=T("Why", width="large"), status=T("Result"), sales_growth_needed=N("Sales growth needed", format="%.0f%%"),
               sales_growth_est=N("Sales growth est.", format="%.0f%%"), margin_change=N("Margin change (pts)", format="%.0f"), cash_years=N("Cash years", format="%.1f", help="99 = not burning cash"), share_growth=N("Share growth", format="%.1f%%"), summary=T("Checklist summary", width="large"), value_date=T("Checked"), yes_count=T("Yes (of 21)"))
    st.dataframe(x[cols], column_config=cfg, hide_index=True, width="stretch", height=min(38 * (len(x) + 1), 800), key=key)


t1, t2, t3, t4, t5, t6 = st.tabs(["Rankings", "Top 15 checklist", "Speculative", "All stocks", "Track record", "How it works"])
core = keep(d[d["rank"].notna()]).sort_values("rank")
with t1:
    st.caption("Strong businesses growing 8%+ a year rank first. All other stocks that passed the screen follow.")
    n = st.radio("Show", ["Top 20", "Top 50", "Top 100", "All"], horizontal=True, label_visibility="collapsed")
    x = core if n == "All" else core.head(int(n.split()[1]))
    table(x, ["rank", "move", "symbol", "name", "score", "value_rating", "odds", "needed_growth", "expected_growth", "passed", "pe", "market_cap", "sector", "industry", "alerts", "trends", "why"], "core")
    st.download_button("Download this table", x.to_csv(index=False), "rankings.csv")
    if len(x):
        s = st.selectbox("Look closer", x.symbol, format_func=lambda k: f"{k}: {x.set_index('symbol').name[k]}")
        r = x[x.symbol == s].iloc[0]
        a, b, c, e = st.columns(4)
        a.metric("Score", f"{r.score:.0f}"); b.metric("Odds of 2.1x (50%)", f"{r.odds * 100:.0f}%"); c.metric("Checklist data (35%)", f"{r.checklist_score:.0f}"); e.metric("Price (15%)", f"{r.price_pct:.0f}")
        st.write(r.why + ".")
        st.dataframe(pd.DataFrame([dict(Question=t, Score=None if pd.isna(r[k]) else round(r[k]), Result="No data" if pd.isna(r[k]) else "Yes" if r[k] >= 60 else "No") for k, t in QTEXT.items()]), hide_index=True, width="stretch")
with t2:
    st.caption("The full 21-question checklist, run by Claude on the top 15. Sorted by rating, then score.  Filters don't apply here.")
    q = pd.read_csv(D / "value_queue.csv", keep_default_na=False)
    y = d[d.symbol.isin(q.symbol)].copy()
    y["o"] = y.value_rating.map({k: i for i, k in enumerate(ORDER)}).fillna(9)
    table(y.sort_values(["o", "rank"]), ["symbol", "name", "value_rating", "yes_count", "rank", "score", "summary", "value_date"], "value")
    if y.value_rating.isna().all():
        st.info("No checklists yet.")
with t3:
    st.caption("Unprofitable companies, ranked only against each other. Higher risk: these scores can't be compared with the main list.")
    table(keep(d[d.spec_rank.notna()]).sort_values("spec_rank"), ["spec_rank", "symbol", "name", "spec_score", "sales_growth_needed", "sales_growth_est", "margin_change", "cash_years", "share_growth", "market_cap", "sector", "industry", "alerts", "trends"], "spec")
with t4:
    st.caption("Every Robinhood stock checked, and why it was or wasn't ranked.")
    table(keep(d).assign(status=lambda z: z.status.replace({"CORE": "Ranked", "SPECULATIVE": "Speculative list"})), ["symbol", "name", "status", "rank", "score", "market_cap", "pe", "sector", "industry", "alerts"], "all")
with t5:
    rows = []
    for p in sorted((D / "history").glob("*.csv")):
        if p.stem >= last["date"]:
            continue
        h = pd.read_csv(p, keep_default_na=False, na_values=[""])
        now = pd.read_csv(D / "history" / f"{last['date']}.csv", keep_default_na=False, na_values=[""])
        h = h[(h.list == "core") & (h["rank"] <= 20)].merge(d[["symbol", "price", "market_cap", "shares_outstanding"]], on="symbol", suffixes=("", "_now"))
        split = (h.shares_outstanding_now / h.shares_outstanding).pipe(lambda z: (z > 1.4) | (z < .7))
        ret = (h.price_now / h.price - 1).where(~split, h.market_cap_now / h.market_cap - 1)
        spy = now.spy.iloc[0] / h.spy.iloc[0] - 1 if len(h) else None
        rows.append({"Ranking from": p.stem, "Stocks still listed": len(h), "Top 20 return": ret.mean() * 100, "S&P 500 (SPY)": spy * 100 if spy is not None else None, "Difference": (ret.mean() - spy) * 100 if spy is not None else None})
    if rows:
        P = st.column_config.NumberColumn
        st.dataframe(pd.DataFrame(rows[::-1]), hide_index=True, width="stretch", column_config={k: P(k, format="%.1f%%") for k in ("Top 20 return", "S&P 500 (SPY)", "Difference")})
        st.caption("Price only, equal amounts in each stock. A few weeks or months says little about a 5-year goal.")
    else:
        st.info("Starts with the second ranking.")
with t6:
    st.markdown("""
**1. Screen.** $2B+ market cap, $5M+ traded daily, 3+ years of filings, profitable, share count growing 5% a year or less (10% for REITs), positive free cash flow (or heavy investment while earning 10%+ on capital), and 50% or less yearly growth needed.

**2. Put strong growers first.** A 15%+ return on capital or 50%+ gross margin (15%+ return on equity for financials), sales growing 8%+ a year, not cyclical, and at least 6 checklist questions answered. These rank ahead of everything else, and the best 15 get the full checklist.

**3. Score.**
| Weight | Part | What it asks |
|---|---|---|
| 50% | Odds of 2.1x | How often did similar companies grow as fast as this one needs? |
| 35% | Checklist data | 11 of your 21 questions, mostly compared with the industry |
| 15% | Price | Cheap vs. its industry and vs. all stocks? |

**Growth needed** counts the P/E today, share count changes and dividends. The year-5 P/E is the industry's middle, or higher for strong businesses still growing fast (up to 35, or 18 for financials), and never above today's. Expensive stocks need more growth.

**Cyclical companies** (sales fell 15%+ in one of the last 8 years, commodity producers, or a sudden boom in sales and margins) get credit only for growth past their previous peak, up to 20% a year, and half of any unusually high profit margin is assumed to fade. **Buybacks** above 5% a year aren't assumed to continue, nor are dividends above 6%. Companies reporting in high-inflation currencies aren't ranked.

**Growth estimate** starts from 3-year sales growth, recent sales growth and 3-year profit growth, then uses what similar companies actually did over the next 5 years (19,018 cases, 2012-2020). For past growth of 30-50%, the middle result was about 16% a year for strong businesses, 8% for others and 5% for cyclical ones. Strong means a 15%+ return on capital or a 50%+ gross margin (15%+ return on equity for financials). Half of companies did worse than the middle.

**Speculative score.** 40% sales growth vs. what's needed, 20% improving margins, 20% years of cash (zero if debt is high), 20% dilution.

**What it can't judge:** management, products, customers and moat. That's what `/value` is for, so a high rank is a reason to look closer, never a Buy by itself.""")
