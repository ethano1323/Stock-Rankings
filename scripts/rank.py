"""Scores the stocks that pass the screen: main list and Speculative list."""
from math import erf
import numpy as np, pandas as pd
import config as C


def line(x, zero, full):
    """0 at `zero`, 100 at `full`, straight line between."""
    return ((x - zero) / (full - zero) * 100).clip(0, 100)


def odds(need, g, quality, cyclical):
    """Rough odds that growth reaches what the stock needs: how often similar companies grew that fast over the next 5 years."""
    c, q = cyclical.fillna(False).astype(bool), quality.fillna(False).astype(bool)
    pick = lambda a, b, o: np.where(c, np.interp(g.fillna(0), C.PAST, a), np.where(q, np.interp(g.fillna(0), C.PAST, b), np.interp(g.fillna(0), C.PAST, o)))
    lo, mid, hi = pick(C.LOW_CYCLICAL, C.LOW_QUALITY, C.LOW_OTHER), pick(C.NEXT_CYCLICAL, C.NEXT_QUALITY, C.NEXT_OTHER), pick(C.HIGH_CYCLICAL, C.HIGH_QUALITY, C.HIGH_OTHER)
    z = (need - mid) / (np.where(need > mid, hi - mid, mid - lo) / 0.6745)
    return z.map(lambda x: 0.5 * (1 - erf(x / 2 ** 0.5)), na_action="ignore").where(g.notna())


def fade(g, quality, cyclical):
    """Growth to expect over the next 5 years: what similar companies went on to do (measured in reports/growth_study.md)."""
    look = lambda t: np.interp(g.fillna(0), C.PAST, t)
    y = np.where(cyclical.fillna(False).astype(bool), look(C.NEXT_CYCLICAL), np.where(quality.fillna(False).astype(bool), look(C.NEXT_QUALITY), look(C.NEXT_OTHER)))
    return pd.Series(y, index=g.index).where(g.notna())


def col(d, n):
    return pd.to_numeric(d[n], errors="coerce") if n in d else pd.Series(np.nan, index=d.index)


def back(d, f):
    """(newest full year, oldest of the last 4 full years with a value)"""
    old = col(d, f + "_y3").fillna(col(d, f + "_y2"))
    return col(d, f + "_y0"), old


def ratio(a, b):
    return (a / b.where(b > 0)).replace([np.inf, -np.inf], np.nan)


class Peers:
    """Compares each stock with its industry (8+ companies), else its sector, else everyone."""
    def __init__(self, d):
        self.d = d

    def pct(self, x):
        out = x.rank(pct=True) * 100
        for g in ("sector", "industry"):
            k = self.d[g]
            n = x.notna().groupby(k).transform("sum")
            out = (x.groupby(k).rank(pct=True) * 100).where(n >= 8, out)
        return out.where(x.notna())

    def median(self, x):
        out = pd.Series(x.median(), index=x.index)
        for g in ("sector", "industry"):
            k = self.d[g]
            n = x.notna().groupby(k).transform("sum")
            out = x.groupby(k).transform("median").where(n >= 8, out)
        return out


def average(*xs):
    return pd.concat(xs, axis=1).mean(axis=1)


def growth_shown(d):
    e0, e3 = back(d, "ebit")
    n0, n3 = back(d, "net_income")
    e0, e3 = e0.fillna(n0), e3.fillna(n3)
    prof = ((e0 / e3) ** (1 / 3) - 1).where((e0 > 0) & (e3 > 0))
    g3, now = col(d, "revenue_growth_3y"), col(d, "revenue_recent_growth")
    now = pd.concat([now, g3 + .15], axis=1).min(axis=1).where(now.notna())          # one hot year (or a purchase) adds at most 15 points
    # Cyclical: growth since the peak before the last drop, so a rebound isn't counted as growth. Commodity firms use their slower 3- or 5-year pace.
    peak = col(d, "growth_from_peak")
    cyc = pd.concat([g3, peak.where(peak > 0)], axis=1).min(axis=1)
    cyc = cyc.where(~((peak <= 0) & (g3 > C.INDUSTRY_BAR)), C.INDUSTRY_BAR).where(peak.notna(), pd.concat([g3, col(d, "revenue_growth_5y")], axis=1).min(axis=1))
    c = d.cyclical.fillna(False).astype(bool)
    g3 = g3.where(~c, cyc.clip(upper=C.CYCLE_GROWTH_CAP))
    now, prof = now.where(~c), prof.where(~c)
    parts = [(g3, .5), (now, .3), (prof, .2)]
    top = sum(p.clip(-.2, .6).fillna(0) * w for p, w in parts)
    wt = sum(p.notna() * w for p, w in parts)
    return (top / wt).where(wt >= .5)


def checklist(d, P):
    """Scores 0-100 for the checklist questions that numbers can answer."""
    rev, gp, eb, ni, fcf = (col(d, x) for x in ("revenue", "gross_profit", "ebit", "net_income", "fcf"))
    r0, r3 = back(d, "revenue"); g0, g3 = back(d, "gross_profit")
    c0, c3 = back(d, "cost"); g0, g3 = g0.fillna(r0 - c0), g3.fillna(r3 - c3)
    e0, e3 = back(d, "ebit"); o0, o3 = back(d, "ocf"); x0, x3 = back(d, "capex"); q0, q3 = back(d, "equity")
    b0, b3 = back(d, "debt"); h0, h3 = back(d, "cash"); s0, s3 = back(d, "rnd")
    gm, em = ratio(gp, rev), ratio(eb, rev)
    d_gm, d_em = ratio(g0, r0) - ratio(g3, r3), ratio(e0, r0) - ratio(e3, r3)
    f0, f3 = o0 - x0.fillna(0), o3 - x3.fillna(0)
    d_fm = ratio(f0, r0) - ratio(f3, r3)
    roic = lambda e, q, b, h: ratio(e * .79, q + b.fillna(0) - h.fillna(0)).clip(-1, 1)
    d_roic = roic(e0, q0, b0, h0) - roic(e3, q3, b3, h3)
    R = col(d, "roic").clip(-1, 1)
    money = d.kind.isin(["Bank", "Insurer", "Lender/Broker"])
    d_roe = ratio(col(d, "net_income_y0"), q0) - ratio(back(d, "net_income")[1], q3)
    q = pd.DataFrame(index=d.index)
    q["Q1"] = line(P.median(col(d, "revenue_growth_3y")), 0, 2 * C.INDUSTRY_BAR)
    q["Q2"] = average(P.pct(col(d, "revenue_growth_3y")), P.pct(d_gm), P.pct(d_fm.where(~money)), P.pct(d_roic.where(~money, d_roe)))
    rnd = ratio(col(d, "rnd"), rev)
    common = P.median(rnd.notna().astype(float)) >= .5                       # do most rivals report R&D?
    grow = ((s0 / s3.where(s3 > 0)) ** (1 / 3) - 1)
    q["Q6"] = P.pct(grow).where(common)
    q["Q7"] = P.pct(rnd).fillna(0).where(common)
    q["Q8"] = (50.0 * (r0 > r3) + 50.0 * (d_gm > 0)).where((s0 > s3) & d_gm.notna())
    q["Q11"] = average(P.pct(ratio(ni, col(d, "equity"))), P.pct(ratio(ni, col(d, "assets"))), P.pct(gm), P.pct(em), P.pct(ratio(fcf, rev).where(~money)), P.pct(R.where(~money)))
    q["Q12"] = average(line(ratio(fcf, ni), 0, 1), (100.0 * ((r0 > r3) & (f0 > f3))).where(r3.notna() & f3.notna())).where(~money)
    yrs = pd.concat([ratio(col(d, f"gross_profit_y{i}").fillna(col(d, f"revenue_y{i}") - col(d, f"cost_y{i}")), col(d, f"revenue_y{i}")) for i in range(5)], axis=1)
    alt = pd.concat([ratio(col(d, f"ebit_y{i}"), col(d, f"revenue_y{i}")) for i in range(5)], axis=1)
    wob = yrs.std(axis=1).where(yrs.notna().sum(axis=1) >= 3).fillna(alt.std(axis=1).where(alt.notna().sum(axis=1) >= 3))
    q["Q13"] = average(line(wob, .08, 0), P.pct(d_em)).where(wob.notna())
    q["Q14"] = average(line(col(d, "share_growth"), .05, -.02), line(ratio(col(d, "sbc"), rev), .15, 0)).where(col(d, "share_growth").notna())
    q["Q15"] = average(line(R, 0, .25), P.pct(d_roic)).where(R.notna() & ~money)
    roe = ratio(ni, col(d, "equity")).clip(-1, 1)
    q["Q15"] = q["Q15"].where(~money, average(line(roe, 0, .25), P.pct(d_roe)).where(roe.notna()))          # banks and insurers: return on equity
    q["Q20"] = P.pct((ratio(e0, r0) - P.median(ratio(e0, r0))) - (ratio(e3, r3) - P.median(ratio(e3, r3))))
    n = q.notna().sum(axis=1)
    return q, (q.sum(axis=1) + 50 * 4) / (n + 4), n                          # few answers pull the score toward 50


def weighted(parts):
    """Average that favors the newest year (C.RECENT). Years without data drop out; the last 12 months must be there."""
    x = pd.concat(parts, axis=1); x.columns = range(x.shape[1])
    w = x.notna() * list(C.RECENT)
    return ((x.fillna(0) * list(C.RECENT)).sum(axis=1) / w.sum(axis=1)).where(x[0].notna() & (x.notna().sum(axis=1) >= 2))


def by_year(d, now, years):
    """[last 12 months, months 13-24, 25-36, 37-48] from the last 12 months and full fiscal years, blended because the two rarely line up."""
    f = col(d, "fy_offset").fillna(.75).clip(0, 1)
    out = [now.fillna(years[0])]
    for i in range(3):
        a, b = years[i], years[i + 1]
        out.append((a.where(f > 0, 0) * f + b.where(f < 1, 0) * (1 - f)).fillna(a.where(f >= .5)))
    return out


def recent_growth(d):
    """Yearly sales growth over 3 years, mostly the last 12 months."""
    r = by_year(d, col(d, "revenue"), [col(d, f"revenue_y{i}") for i in range(4)])
    g = [ratio(r[i], r[i + 1]) - 1 for i in range(3)]
    g[0] = col(d, "revenue_recent_growth").fillna(g[0])
    return weighted([x.clip(-.5, 1.5) for x in g])


def durability(d, P):
    """Lasting edge, 0-100: returns on capital, profit margin that hasn't slipped, and gross margin vs. rivals. Mostly the last 12 months (C.RECENT)."""
    money = d.kind.isin(["Bank", "Insurer", "Lender/Broker"])
    N = range(4)
    rev = [col(d, f"revenue_y{i}") for i in N]
    # Lenders are judged on net income, unless it suddenly tripled while operating profit is under half of it: a one-time tax gain isn't an edge (Affirm 2026)
    def pick(e, n, before):
        once = money & (e > 0) & (e < .5 * n) & (n > 3 * before.clip(lower=0)) & before.notna()
        return e.where(~money).fillna(n.where(~once, e))
    prof = [pick(col(d, f"ebit_y{i}"), col(d, f"net_income_y{i}"), col(d, f"net_income_y{i + 1}")) for i in N]
    cap = [col(d, f"equity_y{i}") + (col(d, f"debt_y{i}").fillna(0) - col(d, f"cash_y{i}").fillna(0)).where(~money, 0) for i in N]
    # Capital below zero with a profit means the business needs none, so it counts as a full return
    back_ = lambda p, c: ratio(p * np.where(money, 1, .79), c).clip(-1, 1).where(~(c <= 0), (p > 0).astype(float))
    p0 = pick(col(d, "ebit"), col(d, "net_income"), col(d, "net_income_y1"))
    c0 = col(d, "equity") + (col(d, "debt").fillna(0) - col(d, "cash").fillna(0)).where(~money, 0)
    ret = by_year(d, back_(p0, c0), [back_(p, c) for p, c in zip(prof, cap)])
    mar = by_year(d, ratio(p0, col(d, "revenue")), [ratio(p, r) for p, r in zip(prof, rev)])
    gm = by_year(d, ratio(col(d, "gross_profit"), col(d, "revenue")), [ratio(col(d, f"gross_profit_y{i}").fillna(rev[i] - col(d, f"cost_y{i}")), rev[i]) for i in N])
    slip = weighted([(mar[i + 1] - mar[i]).clip(lower=0) for i in range(3)])          # falls in profit margin; rises don't count against anyone
    enough = pd.concat([ratio(col(d, f"net_income_y{i}").abs() + 1, col(d, f"revenue_y{i}")) for i in range(6)], axis=1).notna().sum(axis=1) >= C.DURABLE_YEARS
    return average(line(weighted(ret[:3]), 0, .25), line(slip, .06, 0), P.pct(weighted(gm[:3]).where(~money))).where(enough)


QTEXT = {"Q1": "industry growth", "Q2": "gaining on rivals", "Q6": "continuous improvement", "Q7": "R&D commitment", "Q8": "R&D pays off", "Q11": "economic value", "Q12": "growth makes cash",
         "Q13": "durable margins", "Q14": "low dilution", "Q15": "capital allocation", "Q20": "widening advantage"}


def why(r):
    up = [QTEXT[k] for k in sorted((k for k in QTEXT if pd.notna(r[k]) and r[k] >= 65), key=lambda k: -r[k])[:2]]
    dn = [QTEXT[k] for k in sorted((k for k in QTEXT if pd.notna(r[k]) and r[k] <= 35), key=lambda k: r[k])[:1]]
    s = f"Forward sales growth about {r.forward_growth:.0%}, forward P/E about {r.forward_pe:.0f}, PEG {r.peg:.1f}, {r.odds:.0%} odds of 2.1x" if pd.notna(r.forward_growth) and pd.notna(r.forward_pe) else "Limited forward data"
    return s + (f". Strong: {', '.join(up)}" if up else "") + (f". Weak: {dn[0]}" if dn else "")


def tags(d):
    txt = (" " + d.about.fillna("").astype(str) + " " + d.industry.fillna("").astype(str) + " ").str.lower()
    out = pd.Series("", index=d.index)
    for t, words in C.TRENDS.items():
        hit = txt.map(lambda s: any(w in s for w in words))
        out = out.where(~hit, out + t + "|")
    return out.str.strip("|")


def use_forecasts(d, fc, today):
    """Swaps the ranker's own growth estimates for real analyst forecasts where Claude has looked them up (data/forecasts.csv)."""
    for c in ("forward_growth", "forward_eps_growth", "forward_pe"):
        if c + "_est" not in d:
            d[c + "_est"] = d[c]
        d[c] = d[c + "_est"]
    d["forecast_date"] = pd.Series(index=d.index, dtype=object)
    if fc is not None and len(fc):
        f = fc.drop_duplicates("symbol", keep="last").set_index("symbol")
        f = f[(today - pd.to_datetime(f.date)).dt.days <= C.FORECAST_EXPIRES]
        g, e = (d.symbol.map(pd.to_numeric(f[c], errors="coerce")) for c in ("sales_growth", "eps_growth"))
        d["forecast_date"] = d.symbol.map(f.date).where(g.notna())
        # Profit growth: the analysts' figure if there is one, else the usual link to sales growth
        d["forward_eps_growth"] = e.clip(.02, .8).fillna((d.forward_eps_growth_est + .45 * (g.clip(0, .8) - d.forward_growth_est.clip(0, .8))).clip(.02, .8)).where(g.notna(), d.forward_eps_growth_est)
        d["forward_growth"] = g.fillna(d.forward_growth_est)
        if "forward_pe" in f and "market_cap_b" in f:          # real forward P/E, moved along with the market value since it was looked up
            pe, was = (d.symbol.map(pd.to_numeric(f[c], errors="coerce")) for c in ("forward_pe", "market_cap_b"))
            moved = (d.market_cap / 1e9 / was).where(lambda x: x.between(.4, 2.5), 1)
            d["forward_pe"] = (pe * moved).where(pe > 0).fillna(d.forward_pe_est)
    return d


def five_year(d):
    """A simple 5-year price multiple from forward P/E, profit growth and dividends. On 65 checklists it tracked the base case better than the score did (0.35 vs. 0.15), so it's being tested, not scored."""
    g, pe = d.forward_eps_growth.clip(.02, .4), d.forward_pe.where(d.forward_pe > 0)
    m = 1.0
    for i in range(4):
        m = m * (1 + g + (C.EST_GROWTH - g) * (i + 1) / 4)
    return m * (pe + C.EST_PE) / 2 / pe + 5 * col(d, "dividend_yield").fillna(0).clip(0, 6) / 100


def score(d, forecasts=None, today=None):
    """Ethan's Dec 9 gates, then the weighted score. Uses only columns saved in rankings.csv, so new forecasts can re-rank without a download."""
    d = use_forecasts(d.copy(), forecasts, today or pd.Timestamp.today().normalize())
    big = d[(d.market_cap >= C.MIN_MARKET_CAP) & (d.status != "Second share class") & d.net_income.notna()].copy()
    P, core = Peers(big), big.status == "CORE"
    big["peg"] = big.forward_pe / (100 * big.forward_eps_growth)
    # Ethan's Dec 9 quant gates. "missed" lists the ones a stock fails.
    fin, ret = (big.sector == "Finance") & (big.kind != "REIT"), big.returns
    fg, g3 = big.forward_growth, col(big, "revenue_growth_3y")
    ind = big.industry.fillna("").str.lower()
    gates = [("sales growth", ((g3 >= C.GATE_GROWTH_3Y) & (fg >= C.GATE_FORWARD)) | (fg >= C.GATE_FORWARD_ALONE)),
             ("3-yr growth below industry", (g3 >= P.median(g3)) | (fg >= C.STRONG_FORWARD)),
             ("returns below industry", (ret >= C.NEAR * P.median(ret)) | (ret >= np.where(fin, C.STRONG_RETURN_FIN, C.STRONG_RETURN))),
             ("free cash flow", (col(big, "fcf") > 0) | fin | (big.kind == "REIT")),
             ("PEG over 3", big.peg <= C.GATE_PEG), ("forward P/E", (big.forward_pe > 0) & (big.forward_pe <= C.GATE_FORWARD_PE)),
             ("commodity or memory", ~(ind.map(lambda x: any(w in x for w in C.CYCLICAL)) | big.symbol.isin(C.MEMORY))),
             ("too few checklist answers", big.answered >= C.MIN_CANDIDATE_ANSWERS),
             ("being bought out", ~big.buyout.fillna(False).astype(bool) if "buyout" in big else pd.Series(True, index=big.index))]
    miss = pd.Series("", index=big.index)
    for n, ok in gates:
        miss = miss.where(ok.fillna(False).astype(bool), miss + n + "|")
    big["missed"] = miss.str.strip("|")
    big["candidate"] = core & (big.missed == "")
    pc = lambda x: x.where(core).rank(pct=True) * 100
    parts = dict(forward=pc(fg), growth=pc(col(big, "growth_recent").fillna(g3)), peg=100 - pc(big.peg), returns=pc(ret), checklist=pc(big.checklist), durability=pc(big.durability), odds=line(big.odds.where(core), 0, C.FULL_ODDS))
    for k, v in parts.items():
        big["s_" + k] = v
    big["score"] = sum(w * parts[k].fillna(35) for k, w in C.WEIGHTS.items()).where(core)
    big["five_year"] = five_year(big).where(core)
    for c in ["peg", "missed", "candidate", "score", "five_year"] + ["s_" + k for k in C.WEIGHTS]:
        d[c] = big[c].reindex(d.index)
    d["candidate"] = d.candidate.fillna(False).astype(bool)
    d["rank"] = (d.score + 1000 * d.candidate).rank(ascending=False, method="first")
    d["why"] = [why(r) if r.status == "CORE" else "" for _, r in d.iterrows()]
    return d


def rank(d, forecasts=None):
    d = d.copy()
    d["trends"] = tags(d)
    d["price"] = d.market_cap / d.shares_outstanding
    big = d[(d.market_cap >= C.MIN_MARKET_CAP) & ~d.duplicate & d.net_income.notna()].copy()     # the peer group
    P = Peers(big)
    q, big["checklist"], big["answered"] = checklist(big, P)
    big = big.join(q)
    big["yes"] = (q >= 60).sum(axis=1)
    shown = growth_shown(big)
    big["growth_shown"], big["expected_growth"] = shown, fade(shown, big.quality, big.cyclical)
    big["gap"] = big.expected_growth - big.needed_growth
    big["est_multiple"] = C.GOAL_MULTIPLE * ((1 + big.expected_growth) / (1 + big.needed_growth)) ** C.GOAL_YEARS
    usd = big.currency == "USD"
    # Price: half vs. industry, half vs. every stock, so a pricey stock in a pricey industry still loses points
    tb = big.equity - big.goodwill.fillna(0) - big.intangibles.fillna(0) if "equity" in big else pd.Series(np.nan, index=big.index)
    money = big.kind.isin(["Bank", "Insurer"])
    ptbv = ratio(big.market_cap, tb).where(money & usd)
    fy = ratio(col(big, "fcf"), big.market_cap).where((big.kind == "Regular") & usd)
    vs_peers = average(100 - P.pct(big.pe.where(~money | ptbv.isna())), 100 - P.pct(ptbv), P.pct(fy))
    vs_all = 100 - big.pe.rank(pct=True) * 100
    big["price_score"] = average(vs_peers, vs_all)
    big["odds"] = odds(big.needed_growth, shown, big.quality, big.cyclical)
    fin = (big.sector == "Finance") & (big.kind != "REIT")
    big["returns"] = big.roic.where(~fin, big.roe).fillna(big.roe)
    big["durability"], big["growth_recent"] = durability(big, P), recent_growth(big)

    # Speculative: judged on sales growth, margin progress, cash and dilution, only against each other
    sp = (big.status == "SPECULATIVE") & (big.kind == "Regular") & (big.sector != "Finance") & usd & (big.revenue >= C.SPEC_MIN_SALES)
    nm = ratio(big.net_income, big.revenue)
    margin = P.median(nm.where(nm > 0)).fillna(.10).clip(.05, .25)
    net_debt = (big.debt.fillna(0) - big.cash.fillna(0) - big.st_inv.fillna(0)).clip(lower=0)      # lenders get paid before shareholders
    exitpe = big.industry_pe.fillna(25).clip(upper=C.EXIT_PE_CAP)
    need = ((C.GOAL_MULTIPLE * (1 + big.share_growth.fillna(.05)) ** C.GOAL_YEARS * big.market_cap + net_debt) / (exitpe * margin) / big.revenue.where(big.revenue > 0)) ** (1 / C.GOAL_YEARS) - 1
    need = need.clip(lower=0)
    parts = [(col(big, "revenue_growth_3y"), .6), (col(big, "revenue_recent_growth"), .4)]
    wt = sum(p.notna() * w for p, w in parts)
    sg = fade((sum(p.clip(-.3, 1).fillna(0) * w for p, w in parts) / wt).where(wt > 0), big.quality, big.cyclical)
    e0, e3 = back(big, "ebit"); r0, r3 = back(big, "revenue")
    e0, e3 = e0.fillna(col(big, "net_income_y0")), e3.fillna(back(big, "net_income")[1])
    dm = ratio(e0, r0) - ratio(e3, r3)
    cash = col(big, "cash").fillna(0) + col(big, "st_inv").fillna(0)
    burn = -col(big, "fcf")
    big["cash_years"] = (cash / burn.where(burn > 0)).clip(upper=99).where(burn > 0, 99.0).where(burn.notna())
    big["sales_growth_needed"], big["sales_growth_est"], big["margin_change"] = need, sg, dm
    S = C.SPEC_WEIGHTS
    big["spec_score"] = (S["growth"] * line(sg - need, -.4, .1) + S["margin"] * line(dm, -.1, .3).fillna(25) + S["cash"] * line(big.cash_years, 0, 4).fillna(0).where(~big.high_debt, 0)
                         + S["dilution"] * line(big.share_growth, .15, 0).fillna(25)).where(sp & (sg - need).notna())

    new = [c for c in big if c not in d]
    d = d.join(big[new])
    d.loc[(d.status == "CORE") & d.gap.isna(), "status"] = "Not enough growth history"
    d.loc[(d.status == "SPECULATIVE") & d.spec_score.isna(), "status"] = "Unprofitable, too little data to score"
    d = score(d, forecasts)
    d["spec_rank"] = d.spec_score.rank(ascending=False, method="first")
    topcap = d[~d.duplicate].market_cap.rank(ascending=False) <= C.TOP_N_FLAG
    F = [("Top 25 size", topcap.reindex(d.index, fill_value=False)), ("Foreign filer", d.foreign), ("One-time gain trimmed", d.gain_trimmed), ("Profit spike trimmed", d.spike_trimmed), ("One-time charge smoothed", d.charge_smoothed), ("Heavy investment", d.heavy), ("Cyclical", d.cyclical), ("High debt", d.high_debt), ("No analyst estimate", d.no_estimate & d.net_income.notna()), ("China or Hong Kong", d.country.isin(["CN", "HK"])), ("Share count unknown", d.share_growth.isna() & d.net_income.notna()),
         ("P/E from Robinhood", d.pe_from_robinhood & (d.currency == "USD") & (d.net_income > 0) & (d.pe_ratio > 0)), ("Few checklist answers", d.answered < C.MIN_ANSWERS), ("Merger filing", d.deal_filing.notna() if "deal_filing" in d else pd.Series(False, index=d.index))]
    d["alerts"] = ""
    for n, m in F:
        d["alerts"] = d["alerts"].where(~m.fillna(False).astype(bool), d["alerts"] + n + "|")
    d["alerts"] = d["alerts"].str.strip("|")
    return d
