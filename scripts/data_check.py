"""Joins the two sources, screens every stock, and reports whether the data can be trusted."""
import os, sys
from concurrent.futures import ProcessPoolExecutor
from datetime import date, timedelta
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
import config as C, sources as S, financials as F


TOO_MUCH = f"Forward P/E over {C.GATE_FORWARD_PE}"


def kind(ind, rh_type=""):
    s = str(ind or "").lower()
    if "real estate investment trust" in s or rh_type == "reit":
        return "REIT"
    if "investment banks" in s or "financial conglomerates" in s or "finance/rental" in s or "investment managers" in s or "savings" in s:
        return "Lender/Broker"
    if "bank" in s:
        return "Bank"
    if "insurance" in s and "broker" not in s and "service" not in s:
        return "Insurer"
    return "Regular"


def needed_growth(pe, exit_pe, share_g, div_yield):
    """Yearly profit growth needed for 2.1x in 5 years, after the P/E change, share count change and dividends."""
    per_year = C.GOAL_MULTIPLE ** (1 / C.GOAL_YEARS) - div_yield
    return per_year * (1 + share_g) * (pe / exit_pe) ** (1 / C.GOAL_YEARS) - 1


def build(u, f, tick, facts_path):
    d = u.merge(f, on="url", how="left")
    d["key"] = d.symbol.map(S.norm)
    d = d.merge(tick, on="key", how="left")
    ciks = sorted(d.cik.dropna().astype(int).unique())
    since = str(date.today() - timedelta(460))
    with ProcessPoolExecutor(os.cpu_count()) as ex:
        res = {r["cik"]: r for r in ex.map(F.one, [(str(facts_path), c, since, None) for c in ciks], chunksize=20)}
        vol = d.average_volume_30_days.fillna(d.average_volume) * d.market_cap / d.shares_outstanding
        want = d[(d.market_cap >= C.MIN_MARKET_CAP) & (vol >= C.MIN_DOLLAR_VOLUME) & d.cik.notna()].cik.astype(int).unique()
        extra, gaps = S.fill_gaps({int(c): set(res[c].get("filings", "").split("|")) for c in want}, since)
        res.update({r["cik"]: r for r in ex.map(F.one, [(str(facts_path), c, since, x) for c, x in extra.items()])})
    res = [{k: v for k, v in r.items() if k != "filings"} for r in res.values()]
    fin = pd.DataFrame(res, columns=None if res else ["cik"])
    for c in ("error", "years", "data_through", "currency", "share_growth", "revenue", "net_income", "net_income_3y_avg", "fcf", "roic", "revenue_growth_3y", "standard", "ebit", "da", "revenue_recent_growth", "ocf", "sales_drop", "growth_from_peak", "revenue_growth_5y", "usual_margin", "debt", "cash", "st_inv", "equity", "gross_profit", "revenue_quarter_growth", "share_growth_1y", "files_abroad", "fy_offset"):
        if c not in fin:
            fin[c] = np.nan
    for c in fin:
        if c not in ("standard", "currency", "data_through", "error") and not c.endswith("_asof"):
            fin[c] = pd.to_numeric(fin[c], errors="coerce")
    d = d.merge(fin, on="cik", how="left").copy()
    d["dollar_volume"] = d.average_volume_30_days.fillna(d.average_volume) * d.market_cap / d.shares_outstanding
    # two share classes of one company: keep the most traded
    d = d.sort_values("dollar_volume", ascending=False, na_position="last")
    d["duplicate"] = d.cik.notna() & d.duplicated("cik")
    d["kind"] = [kind(i, t) for i, t in zip(d.industry, d.type)]
    d["age"] = (pd.Timestamp(date.today()) - pd.to_datetime(d.data_through)).dt.days
    d["foreign"] = (d.type == "adr") | (d.standard == "IFRS") | (d.currency.fillna("USD") != "USD") | (d.files_abroad == 1)
    d = d.copy()
    d["deal_filing"] = d.cik.map(gaps.get("deals", {}))
    d.attrs["gaps"] = gaps
    return d


def forward(d, est):
    """Forward numbers from free data: analyst EPS for the next quarter (Robinhood) plus the newest sales growth (SEC).
    Checked against Ethan's Dec 9 sheet: forward P/E within a median 7% for 133 stocks; sales growth is rougher (rank correlation 0.5)."""
    rows = {}
    for sym, q in (est or {}).items():
        done, nxt = [x for x in q if x[3] is not None], [x for x in q if x[3] is None and x[2] is not None]
        if not nxt or len(done) < 4:
            continue
        n = nxt[0]
        ly = [x for x in q if x[0] == n[0] - 1 and x[1] == n[1]] or [done[-4]]
        base = max(v for v in ly[0][2:4] if v is not None)
        rows[sym] = (sum(max(v for v in x[2:4] if v is not None) for x in done[-3:]) + n[2], n[2] / base - 1 if base > 0 else np.nan)
    e = pd.DataFrame.from_dict(rows, orient="index", columns=["eps_run", "eps_growth_next"]) if rows else pd.DataFrame(columns=["eps_run", "eps_growth_next"], dtype=float)
    d["eps_run"], d["eps_growth_next"] = d.symbol.map(e.eps_run).astype(float), d.symbol.map(e.eps_growth_next).astype(float)
    q = d.revenue_quarter_growth.fillna(d.revenue_recent_growth)
    now = pd.concat([q, d.revenue_recent_growth.fillna(q)], axis=1).mean(axis=1)
    d["forward_growth"] = (0.03 + 0.50 * now.clip(-.3, 1.2) + 0.15 * d.revenue_growth_3y.clip(-.3, 1)).where(now.notna() & d.revenue_growth_3y.notna())
    price, g = d.market_cap / d.shares_outstanding, d.eps_growth_next.clip(-.5, 1)
    d["forward_pe"] = (price / d.eps_run.where(d.eps_run > 0)) * np.exp(-.05 - .15 * now.clip(-.2, 1).fillna(.1) - .15 * g.fillna(0))
    d["no_estimate"] = d.eps_run.isna()
    d["forward_eps_growth"] = (.10 + .45 * d.forward_growth.clip(0, .8) + .15 * g.fillna(.1)).clip(.02, .8)
    return d


def screen(d):
    """First reason a stock leaves, in order. 'Core' = ranked normally, 'Speculative' = own list."""
    usd = d.currency == "USD"
    reg, reit = d.kind == "Regular", d.kind == "REIT"
    ind = d.industry.fillna("").str.lower()
    d["cyclical"] = ~reit & (d.sales_drop.notna() | ind.map(lambda x: any(w in x for w in C.CYCLICAL)))
    now, usual = d.net_income / d.revenue.where(d.revenue > 0), d.usual_margin.clip(lower=0)
    d["boom_year"] = ~reit & (d.revenue_recent_growth > C.BOOM_SALES) & (now > usual + C.BOOM_MARGIN) & (now > 1.5 * usual)      # Sandisk 2026: too new to show a past drop
    d["cyclical"] = d.cyclical | d.boom_year
    # Profit used for the P/E. One-time gains, profit spikes and boom-year margins are trimmed so they can't make a stock look cheap.
    used = d.net_income.where(~(reg & (d.ebit > 0) & (d.net_income > d.ebit)), d.ebit)
    d["gain_trimmed"] = used < d.net_income
    ceiling = d.net_income_3y_avg * (1 + d.revenue_growth_3y.fillna(0).clip(lower=0)) ** 2 * 1.25
    # A company turning profitable while sales grow fast isn't a spike (Toast: real P/E 36, was shown as 238)
    growing = ~d.cyclical & (d.revenue_growth_3y >= 0.15) & (d.revenue_recent_growth >= 0.10)
    spike = ~reit & ~growing & (d.net_income_3y_avg > 0) & (used > ceiling)
    used = used.where(~spike, ceiling)
    d["spike_trimmed"] = spike
    normal = d.revenue * (d.usual_margin.clip(lower=0) + 0.5 * (d.net_income / d.revenue.where(d.revenue > 0) - d.usual_margin.clip(lower=0)))
    boom = d.cyclical & (d.net_income > 0) & (normal < used)          # cyclical: half of any margin above its usual level is assumed to fade
    used = used.where(~boom, normal)
    # One bad year from write-offs (Gilead 2026): judge the P/E on the 3-year average profit while cash flow still supports it
    charge = reg & usd & (d.net_income_3y_avg > 0) & (d.net_income < 0.6 * d.net_income_3y_avg) & (d.fcf >= 0.8 * d.net_income_3y_avg) & (d.revenue_recent_growth > -0.05)
    used = used.where(~charge, d.net_income_3y_avg)
    d["charge_smoothed"] = charge
    ffo = reit & d.da.notna()
    used = used.where(~ffo, d.net_income + d.da)             # REITs: profit plus depreciation, close to FFO
    mine = (d.market_cap / used).where((used > 0) & usd)
    scale = (d.net_income / used).where((used > 0) & (d.net_income > 0), 1)
    raw, rh = (d.market_cap / d.net_income).where((d.net_income > 0) & usd), d.pe_ratio.where(d.pe_ratio > 0)
    # When filings and Robinhood disagree by over 15%, trust Robinhood's per-share P/E: it handles owners' stakes held outside the listed shares
    # and one-time gains. Our own trims still apply on top, unless Robinhood's P/E is already the higher one.
    low, high = ~reit & ~charge & (rh < raw / (1 + C.PE_TOLERANCE)), ~reit & ~charge & (rh > raw * (1 + C.PE_TOLERANCE))
    d["pe"] = mine.where(~low, rh * scale).where(~high, np.fmax(mine, rh)).fillna((rh * scale).where(~usd))
    d["pe_from_robinhood"] = low | high
    ev_debt = d.debt.fillna(0) - d.cash.fillna(0) - d.st_inv.fillna(0)
    d["high_debt"] = reg & (ev_debt > C.HIGH_DEBT * d.ebit.clip(lower=0)) & d.ebit.notna() & (ev_debt > 0)
    d["share_growth_used"] = d.share_growth.fillna(C.UNKNOWN_SHARE_GROWTH).clip(lower=C.MAX_BUYBACK)
    pe = d.pe
    med = d[(d.market_cap >= C.MIN_MARKET_CAP) & ~d.duplicate & (pe < 100)].groupby("industry").pe.agg(["median", "size"])
    med = med["median"].where(med["size"] >= 5)
    d["industry_pe"] = d.industry.map(med)
    # Year-5 P/E: the industry's middle for an ordinary business. A strong one that is still growing fast can keep more of its premium,
    # up to the cap. Never above today's P/E.
    fin_ = d.kind.isin(["Bank", "Insurer", "Lender/Broker"])
    roe, gm = d.net_income / d.equity.where(d.equity > 0), d.gross_profit / d.revenue.where(d.revenue > 0)
    d["roe"] = roe
    d["quality"] = np.where(fin_, roe >= C.QUALITY_ROE, (d.roic >= C.QUALITY_ROIC) | (gm >= C.QUALITY_GM)) & ~d.cyclical & ~reit
    cap = pd.Series(np.where(fin_, C.EXIT_PE_CAP_FINANCIAL, C.EXIT_PE_CAP), index=d.index, dtype=float)
    pace = d[["revenue_growth_3y", "revenue_recent_growth"]].min(axis=1)
    keep = ((pace - 0.08) / 0.17).clip(0, 1).fillna(0).where(d.quality, 0)              # none at 8% growth, all at 25%+
    usual = d.industry_pe.fillna(d.pe).clip(upper=cap)
    d["exit_pe"] = pd.concat([d.pe, usual + keep * (cap - usual)], axis=1).min(axis=1).where(d.pe.notna())
    d["needed_growth"] = needed_growth(d.pe, d.exit_pe, d.share_growth_used, (d.dividend_yield.fillna(0) / 100).clip(upper=C.MAX_DIVIDEND_CREDIT))
    old = d.age > np.where(d.foreign, C.MAX_REPORT_AGE_FOREIGN, C.MAX_REPORT_AGE_US)
    unprof = ~((d.net_income > 0) & (d.net_income_3y_avg > 0)) & ~charge & ~((d.kind == "REIT") & (d.net_income + d.da.fillna(0) > 0))
    d["heavy"] = C.HEAVY_INVESTORS & reg & (d.fcf <= 0) & (d.ocf > 0) & (d.roic >= C.HEAVY_MIN_ROIC)
    unprof = unprof & ~((d.net_income > 0) & (d.eps_run > 0))                 # profitable now and expected to stay so: judged normally even if it lost money before
    d["forward_pe"] = d.forward_pe.fillna((d.pe / 1.4).where(d.no_estimate))      # no analyst estimate: trailing P/E, scaled by the usual gap
    d["peg"] = d.forward_pe / (100 * d.forward_eps_growth)
    rules = [("No market cap on Robinhood", d.market_cap.isna()), ("Second share class", d.duplicate),
             ("Under $2B market cap", d.market_cap < C.MIN_MARKET_CAP), ("Too thinly traded", ~(d.dollar_volume >= C.MIN_DOLLAR_VOLUME)),
             ("No SEC financials", d.years.isna() | (d.years == 0) | d.net_income.isna()), ("Latest report too old", old),
             ("Under 3 years of filings", d.years < C.MIN_FISCAL_YEARS), ("High-inflation currency", d.currency.isin(C.HIGH_INFLATION)), ("SPECULATIVE", unprof),
             ("Diluting too fast", d.share_growth_1y.fillna(d.share_growth) > np.where(d.kind == "REIT", C.MAX_SHARE_GROWTH_REIT, C.GATE_SHARES)),
             ("Negative free cash flow", reg & (d.sector != "Finance") & ~(d.fcf > 0) & ~d.heavy),
             ("No usable P/E", d.pe.isna()), (TOO_MUCH, d.forward_pe > C.GATE_FORWARD_PE)]
    d["status"] = np.select([pd.Series(m, index=d.index).fillna(False).to_numpy(bool) for _, m in rules], [n for n, _ in rules], "CORE")
    return d.copy()


def pct(a, b):
    return f"{a / b:.0%}" if b else "n/a"


def table(rows, head):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(str(x) for x in r) + " |" for r in rows] + [""]


def report(allrows, d, failed, backup):
    big = d[(d.market_cap >= C.MIN_MARKET_CAP) & ~d.duplicate]
    big = big[big.status != "Too thinly traded"]
    usable = big[~big.status.isin(["No SEC financials", "Latest report too old"])]
    t = big[(big.kind != "REIT") & (big.currency == "USD") & (big.type != "adr") & (big.net_income > 0) & (big.pe_ratio > 0)]
    off = (t.market_cap / t.net_income / t.pe_ratio - 1).abs()
    ok1, ok2 = len(usable) / max(len(big), 1), (off <= C.PE_TOLERANCE).mean() if len(t) else 0
    good = ok1 >= C.PASS_USABLE and ok2 >= C.PASS_PE_MATCH and failed == 0
    L = [f"# Data check, {date.today()}", "", f"## Verdict: {'PASS' if good else 'NEEDS WORK'}", ""]
    L += table([["$2B+ stocks that trade enough, with usable, current SEC data", f"{ok1:.1%} ({len(usable):,} of {len(big):,})", f"{C.PASS_USABLE:.0%}"],
                [f"P/E from filings within {C.PE_TOLERANCE:.0%} of Robinhood's (REITs excluded)", f"{ok2:.1%} of {len(t):,}", f"{C.PASS_PE_MATCH:.0%}"],
                ["Robinhood batches that failed", failed, 0]], ["Test", "Result", "Needed"])
    g = d.attrs.get("gaps") or {}
    if g:
        names = big[big.cik.isin(g["unread"])].sort_values("market_cap", ascending=False).symbol.head(15)
        L += [f"Filings missing from the SEC's bulk file: {g['found']:,}. Read directly: {g['filled']:,}. Couldn't be read: {len(g['unread'])}" + (f" [{', '.join(sorted(set(g.get('reasons', []))))}]" if g.get('reasons') else "") + (f" ({', '.join(names)})" if len(names) else "") + f". Companies not checked: {g['unchecked']}.", ""]
    if backup:
        L += ["**Robinhood's list didn't load, so this used the saved backup.**", ""]
    L += ["## 1. What Robinhood lists", ""]
    g = allrows.groupby("type").agg(listed=("symbol", "size"), tradable=("tradable", "sum"))
    L += table([[k, f"{r.listed:,}", f"{r.tradable:,}", "yes" if k in C.STOCK_TYPES else "no", ", ".join(allrows[(allrows.type == k) & allrows.tradable].symbol.astype(str).head(4))]
                for k, r in g.sort_values("listed", ascending=False).iterrows()], ["Type", "Listed", "Tradable", "Used", "Examples"])
    L += table([[k, f"{v:,}"] for k, v in d.market.value_counts().items()], ["Exchange", "Stocks used"])
    L += ["## 2. Where stocks leave", ""]
    order = d.status.value_counts()
    L += table([[k, f"{v:,}", ", ".join(d[d.status == k].sort_values("market_cap", ascending=False).symbol.head(5))] for k, v in order.items()], ["Result", "Stocks", "Largest"])
    L += ["`CORE` gets ranked. `SPECULATIVE` gets its own list and score.", "", "## 3. Data available, $2B+ stocks that trade enough", ""]
    names = {"revenue": "1, 2, 12", "gross_profit": "2, 11, 13", "ebit": "11", "net_income": "11", "fcf": "2, 11", "roic": "2, 11, 13, 15", "rnd": "6, 7, 8", "sbc": "14", "share_growth": "14", "revenue_growth_3y": "1, 2"}
    ks = ["Regular", "Bank", "Lender/Broker", "Insurer", "REIT"]
    L += table([[n, q] + [pct(big[(big.kind == k)].get(n, pd.Series(dtype=float)).notna().sum(), (big.kind == k).sum()) for k in ks] for n, q in names.items()], ["Number", "Checklist"] + [f"{k} ({(big.kind == k).sum():,})" for k in ks])
    L += ["Missing R&D usually means the company reports none.", "", "## 4. Growth needed for 2.1x, CORE plus those needing too much", ""]
    q = d[d.status.isin(["CORE", TOO_MUCH])]
    if len(q):
        v = q.needed_growth.quantile([.1, .25, .5, .75, .9])
        L += table([[f"{x:.1%}" for x in v]], ["10th pct", "25th", "Middle", "75th", "90th"])
    L += ["## 5. CORE by sector", ""] + table([[k, v] for k, v in d[d.status == "CORE"].sector.value_counts().items()], ["Sector", "Stocks"])
    L += ["## 6. Spot check", ""]
    m = lambda x: "n/a" if pd.isna(x) else f"{x / 1e9:,.1f}B"
    s = d[d.symbol.isin(["AAPL", "MSFT", "JPM", "COST", "NVDA", "O", "PGR", "TSM", "ASML", "SHOP", "PLTR", "CROX", "XOM", "C", "NEE", "GILD", "MS", "TM", "MU", "NU", "TOST", "PLTR", "MELI", "SOFI", "APP", "AVGO", "WSE", "GLBE", "RDDT", "IBKR", "AMZN", "ORCL", "WELL"])]
    L += table([[r.symbol, r.currency, r.data_through, m(r.market_cap), m(r.revenue), m(r.net_income), m(r.fcf), "n/a" if pd.isna(r.pe) else f"{r.pe:.1f}", r.pe_ratio, r.status] for r in s.itertuples()],
               ["Ticker", "Currency", "Data through", "Market cap", "Revenue", "Net income", "FCF", "My P/E", "Robinhood P/E", "Result"])
    L += ["## 7. Largest problems to fix", ""]
    bad = big[big.status.isin(["No SEC financials", "Latest report too old"])].sort_values("market_cap", ascending=False).head(25)
    L += table([[r.symbol, r.name_, r.type, r.market, m(r.market_cap), r.status, r.data_through if isinstance(r.data_through, str) else ("no SEC match" if pd.isna(r.cik) else "")] for r in bad.rename(columns={"name": "name_"}).itertuples()],
               ["Ticker", "Name", "Type", "Exchange", "Market cap", "Problem", "Last data"])
    w = t.assign(off=off, mine=t.market_cap / t.net_income).query("off > @C.PE_TOLERANCE").sort_values("market_cap", ascending=False).head(25)
    L += table([[r.symbol, f"{r.mine:.1f}", f"{r.pe_ratio:.1f}", r.data_through] for r in w.itertuples()], ["Ticker", "My P/E", "Robinhood P/E", "Data through"])
    err = d[d.error.notna()] if "error" in d else d.iloc[:0]
    L += [f"Filings that couldn't be read: {len(err)}" + (f" ({', '.join(err.symbol.head(10))}; first: {err.error.iloc[0]})" if len(err) else ""), ""]
    return "\n".join(L), good
