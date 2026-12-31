"""Runs the whole data check on made-up companies with known answers. No internet needed."""
import json, os, sys, tempfile, zipfile
from datetime import date, timedelta
from pathlib import Path
import numpy as np, pandas as pd
R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / "scripts"))
import config as C, sources as S, financials as F, data_check as DC, rank as RK, run as RUN

Y = date.today().year
def fx(v, s, e, form, filed, accn): return dict(val=v, start=s, end=e, form=form, filed=filed, accn=accn)
def company(ni=1e9, rev=1e10, shares=1e8, g=1.1, share_mult=1.0, unit="USD", tax="us-gaap", split=False, cash_ok=True):
    """Fiscal year = calendar year, newest 10-K is Y-2 or Y-1, plus 9 months of the year after."""
    last = Y - 2 if date.today() < date(Y, 6, 1) else Y - 1
    T = dict(revenue="Revenues", ni="NetIncomeLoss", ocf="NetCashProvidedByUsedInOperatingActivities", sh="WeightedAverageNumberOfDilutedSharesOutstanding", eq="StockholdersEquity") if tax == "us-gaap" else \
        dict(revenue="Revenue", ni="ProfitLossAttributableToOwnersOfParent", ocf="CashFlowsFromUsedInOperatingActivities", sh="AdjustedWeightedAverageShares", eq="EquityAttributableToOwnersOfParent")
    form = "10-K" if tax == "us-gaap" else "20-F"
    out = {k: [] for k in T}
    for fy in range(last - 4, last + 1):
        for y in range(fy - 2, fy + 1):
            k = y - last
            for f, base in (("revenue", rev), ("ni", ni), ("ocf", ni if cash_ok else -ni)):
                out[f].append(fx(base * g ** k, f"{y}-01-01", f"{y}-12-31", form, f"{fy + 1}-02-15", f"A{fy}"))
            n = shares * share_mult ** k * (0.25 if split and fy < last else 1)          # 4-for-1 split in the last year
            out["sh"].append(fx(n, f"{y}-01-01", f"{y}-12-31", form, f"{fy + 1}-02-15", f"A{fy}"))
    for y, m in ((last, .75), (last + 1, .75 * g)):
        for f, base in (("revenue", rev), ("ni", ni), ("ocf", ni if cash_ok else -ni)):
            out[f].append(fx(base * m, f"{y}-01-01", f"{y}-09-30", "10-Q", f"{last + 1}-11-01", "Q"))
    # trap: a 12-month figure inside a 10-Q must not be read as a fiscal year
    out["revenue"].append(fx(9e99, f"{last}-10-01", f"{last + 1}-09-30", "10-Q", f"{last + 1}-11-01", "Q"))
    d = {T[k]: {"units": {"shares" if k == "sh" else unit: v}} for k, v in out.items() if k != "eq"}
    d[T["eq"]] = {"units": {unit: [dict(val=5e9, end=f"{last + 1}-09-30", filed=f"{last + 1}-11-01", form="10-Q")]}}
    d["Assets"] = {"units": {unit: [dict(val=2e10, end=f"{last + 1}-09-30", filed=f"{last + 1}-11-01", form="10-Q")]}}
    return {"facts": {tax: d}}

def near(a, b, t=1e-6): assert abs(a - b) <= t * max(1, abs(b)), (a, b)

a = F.extract(1, company()["facts"])
near(a["net_income"], 1e9 * (1 + .75 * 1.1 - .75)); near(a["revenue"], 1e10 * 1.075); near(a["share_growth"], 0)
near(a["revenue_growth_3y"], .1, 1e-3); assert a["years"] >= 4 and a["data_through"].endswith("09-30")
near(F.extract(1, company(split=True, share_mult=1.02)["facts"])["share_growth"], .02, 1e-3)               # split ignored
b = F.extract(1, company(tax="ifrs-full", unit="EUR")["facts"]); assert b["currency"] == "EUR" and b["standard"] == "IFRS"
# predecessor: old filings under one number, nothing under the new one; bank revenue = interest + fees; turning profitable isn't dilution
m = F.merge(company()["facts"], {"us-gaap": {"Assets": {"units": {"USD": [dict(val=1, end="2020-01-01")]}}}}); assert len(m["us-gaap"]["Assets"]["units"]["USD"]) == 2
bk = company()["facts"]["us-gaap"]; bk["InterestIncomeExpenseNet"] = bk.pop("Revenues"); bk["NoninterestIncome"] = bk["NetIncomeLoss"]
near(F.extract(1, {"us-gaap": bk})["revenue"], 1.1e10 * 1.075)
near(DC.needed_growth(15, 15, 0, 0), .15997, 1e-3); near(DC.needed_growth(40, 25, .02, 0), .2998, 1e-3); near(DC.needed_growth(15, 15, -.03, 0), .1252, 1e-3)
assert [DC.kind(x) for x in ("Investment Banks/Brokers", "Major Banks", "Property/Casualty Insurance", "Insurance Brokers/Services", "Real Estate Investment Trusts", None)] == ["Lender/Broker", "Bank", "Insurer", "Regular", "REIT", "Regular"]
assert S.norm("BRK.B") == S.norm("BRK-B")

# negative free cash flow: kept only if operations make cash and capital earns 10%+; REITs may issue up to 10% a year
def row(**k): return dict(dict(url="u", symbol="S", type="stock", kind="Regular", industry="I", currency="USD", market_cap=1e10, pe_ratio=20., net_income=5e8, net_income_3y_avg=4.5e8, ebit=7e8, da=1e8, fcf=-1e8, ocf=9e8, roic=.2,
    revenue_growth_3y=.1, revenue_recent_growth=.1, share_growth=0., dividend_yield=0., duplicate=False, sector="Tech", share_growth_1y=np.nan, forward_pe=20., eps_run=1., no_estimate=False, forward_eps_growth=.2, revenue=5e9, sales_drop=None, usual_margin=.1, debt=0., cash=0., st_inv=0., equity=4e9, gross_profit=2e9, dollar_volume=1e8, years=5, age=90, foreign=False), **k)
z = DC.screen(pd.DataFrame([row(), row(roic=.05), row(ocf=-1e8), row(kind="REIT", share_growth=.08), row(kind="REIT", share_growth=.12), row(fcf=4e8, share_growth=.08)]))
assert z.status.tolist() == ["CORE", "Negative free cash flow", "Negative free cash flow", "CORE", "Diluting too fast", "Diluting too fast"], z.status.tolist()
assert z.heavy.tolist() == [True, False, False, False, False, False]

# cyclical boom (Micron-like): margin 50% vs. usual 10% -> profit judged at 30%
z = DC.screen(pd.DataFrame([row(net_income=2.5e9, ebit=3e9, net_income_3y_avg=2.5e9, fcf=1e9, pe_ratio=4., sales_drop=sd) for sd in (None, .5)]))
near(z.pe[0], 4); near(z.pe[1], 1e10 / 1.5e9); assert z.cyclical.tolist() == [False, True]
z = DC.screen(pd.DataFrame([row(pe_ratio=10., fcf=4e8), row(pe_ratio=30., fcf=4e8), row(share_growth=-.18, fcf=4e8), row(debt=5e9, fcf=4e8)]))
near(z.pe[0], 10); near(z.pe[1], 30); near(z.share_growth_used[2], -.05); assert z.high_debt.tolist() == [False, False, False, True]
g = RK.growth_shown(pd.DataFrame(dict(cyclical=[True, True, True, False], revenue_growth_3y=[1.0, .47, .27, .3], growth_from_peak=[.35, -.01, None, None], revenue_growth_5y=[.3, .2, .12, .3], revenue_recent_growth=[3.6, .06, .37, 3.0])))
for a_, b_ in zip(g, (.20, .08, .12, (.3 * .5 + .45 * .3) / .8)): near(a_, b_)
v = company()["facts"]; xs = v["us-gaap"]["Revenues"]["units"]["USD"]; yrs = sorted({x["end"] for x in xs if x["form"] == "10-K"})
for x in xs:
    if x["form"] == "10-K": x["val"] = {-1: 200., -2: 150., -3: 60., -4: 100.}.get(yrs.index(x["end"]) - len(yrs), 90.)
o = F.extract(1, v); near(o["sales_drop"], .4); near(o["growth_from_peak"], 2 ** (1 / 3) - 1, 2e-3)
assert F.recent_filings({"dei": {"X": {"units": {"USD": [dict(accn="A", filed="2026-04-16")]}}}, "ifrs-full": {"Assets": {"units": {"USD": [dict(accn="A", filed="2026-04-16")]}}}}, "2026-01-01") == []

# Sandisk-like boom with no past drop; NVIDIA-like growth isn't one; Turkish lira isn't ranked; a 15% dividend counts as 6%
z = DC.screen(pd.DataFrame([row(net_income=2.5e9, ebit=3e9, net_income_3y_avg=2.5e9, fcf=1e9, pe_ratio=4., revenue_recent_growth=3.8), row(net_income=3e9, ebit=4e9, net_income_3y_avg=2.5e9, fcf=2e9, pe_ratio=3.4, usual_margin=.49, revenue_recent_growth=.99),
    row(fcf=4e8, currency="TRY"), row(fcf=4e8, dividend_yield=15.), row(fcf=4e8, dividend_yield=6.)]))
assert z.boom_year.tolist() == [True, False, False, False, False] and z.status[2] == "High-inflation currency"; near(z.pe[0], 1e10 / 1.5e9); near(z.needed_growth[3], z.needed_growth[4])

# Toast-like: newly profitable and growing fast keeps its real P/E; a strong grower keeps part of its premium; the same jump without sales growth is still trimmed
z = DC.screen(pd.DataFrame([row(market_cap=2e10, net_income=5.5e8, net_income_3y_avg=8e7, ebit=5.4e8, fcf=6e8, pe_ratio=36., revenue_growth_3y=.31, revenue_recent_growth=.22, roic=.37, usual_margin=0.),
    row(market_cap=2e10, net_income=5.5e8, net_income_3y_avg=8e7, ebit=6e8, fcf=6e8, pe_ratio=36., revenue_growth_3y=.03, revenue_recent_growth=.02, roic=.37)]))
near(z.pe[0], 2e10 / 5.4e8, .02); assert z.pe[1] > 100 and z.quality[0] and 25 < z.exit_pe[0] <= 35

# odds: needing the middle outcome = 50%, the 75th percentile = 25%; more needed growth = lower odds; strong beats ordinary
one = lambda n, g_, q_: float(RK.odds(pd.Series([n]), pd.Series([g_]), pd.Series([q_]), pd.Series([False]))[0])
near(one(.161, .37, True), .5); near(one(.243, .37, True), .25, 1e-3); assert one(.10, .37, True) > one(.20, .37, True) and one(.12, .24, True) > one(.12, .24, False)

# newest quarter vs. a year earlier; one-year share growth from a single filing
v = company(share_mult=1.02)["facts"]["us-gaap"]; r_ = v["Revenues"]["units"]["USD"]; ly = max(x["end"][:4] for x in r_ if x["form"] == "10-K")
for y, n in ((int(ly), 100.), (int(ly) + 1, 130.)): r_.append(fx(n, f"{y}-07-01", f"{y}-09-30", "10-Q", f"{int(ly) + 1}-11-01", "Q"))
o = F.extract(1, {"us-gaap": v}); near(o["revenue_quarter_growth"], .3); near(o["share_growth_1y"], .02, 1e-3)

# forward numbers: NU's real figures give a forward P/E near 13; a jump in estimates counts; missing estimates are flagged
z = DC.forward(pd.DataFrame(dict(symbol=["NU", "NONE"], market_cap=[6.198e10, 1e10], shares_outstanding=[4.83e9, 1e8], revenue_quarter_growth=[np.nan, .2], revenue_recent_growth=[.37, .2], revenue_growth_3y=[.49, .2])),
    {"NU": [[2025, 3, .15, .17], [2025, 4, .18, .181], [2026, 1, .19, .178], [2026, 2, .19, .216], [2026, 3, .22, .22], [2026, 4, .24, None]]})
assert 12 < z.forward_pe[0] < 14 and z.no_estimate.tolist() == [False, True]; near(z.eps_growth_next[0], .24 / .181 - 1); near(z.forward_growth[1], .16)

# full run
co = {1: company(), 2: company(ni=-1e9), 3: company(share_mult=1.12), 4: company(cash_ok=False), 5: company(tax="ifrs-full", unit="EUR"), 6: company(), 7: company(), 8: {"facts": {"us-gaap": {"Assets": {"units": {"USD": [{"val": 1}]}}}}}}
U = [("GOOD", "stock", 1, 15e9), ("GOOD.B", "stock", 1, 15e9), ("LOSS", "stock", 2, 9e9), ("DILU", "stock", 3, 15e9), ("BURN", "stock", 4, 15e9), ("EURO", "adr", 5, 20e9), ("TINY", "stock", 6, 1e9),
     ("RICH", "stock", 7, 900e9), ("NOFIL", "adr", None, 30e9), ("ODD", "stock", 8, 5e9), ("FUND", "etp", None, 9e9), ("SPAC", "stock", None, 3e9), ("HALT", "stock", None, 3e9)]
def fake(url, headers=None, tries=5, pause=2):
    if "instruments/" in url:
        p2 = "cursor" in url
        rows = [dict(symbol=s, simple_name=s, url=f"u/{s}", type=t, market="https://x/markets/XNYS/", is_spac=s == "SPAC", tradability="untradable" if s == "HALT" else "tradable", tradeable=True, state="active") for s, t, _, _ in (U[6:] if p2 else U[:6])]
        return {"results": rows, "next": None if p2 else "https://api.robinhood.com/instruments/?cursor=1"}
    if "fundamentals" in url:
        want = url.split("symbols=")[1].split(",")
        return {"results": [None] + [dict(instrument=f"u/{s}", sector="Tech", industry="Software", market_cap=str(m), shares_outstanding="100000000", pe_ratio=str(m / 1.075e9), dividend_yield=None, average_volume_30_days="2000000" if s != "GOOD.B" else "900000", average_volume="1") for s, _, _, m in U if s in want]}
    return {"fields": ["cik", "name", "ticker", "exchange"], "data": [[c, s, s.replace(".", "-"), "NYSE"] for s, _, c, _ in U if c]}
XML = """<xbrl xmlns="http://www.xbrl.org/2003/instance" xmlns:us-gaap="http://fasb.org/us-gaap/2026" xmlns:iso4217="http://www.xbrl.org/2003/iso4217">
<context id="a"><entity><identifier scheme="s">0000000007</identifier></entity><period><startDate>2026-01-01</startDate><endDate>2026-09-30</endDate></period></context>
<context id="b"><entity><identifier scheme="s">0000000007</identifier><segment><x/></segment></entity><period><startDate>2026-01-01</startDate><endDate>2026-09-30</endDate></period></context>
<context id="i"><entity><identifier scheme="s">0000000007</identifier></entity><period><instant>2026-09-30</instant></period></context>
<unit id="u"><measure>iso4217:USD</measure></unit><unit id="e"><divide><unitNumerator><measure>iso4217:USD</measure></unitNumerator><unitDenominator><measure>shares</measure></unitDenominator></divide></unit>
<us-gaap:NetIncomeLoss contextRef="a" unitRef="u" decimals="-6">123</us-gaap:NetIncomeLoss><us-gaap:NetIncomeLoss contextRef="b" unitRef="u">55</us-gaap:NetIncomeLoss><us-gaap:Assets contextRef="i" unitRef="u">900</us-gaap:Assets><us-gaap:Other contextRef="a" unitRef="u">1</us-gaap:Other></xbrl>"""
class Page:
    def __init__(self, js=None, content=b""): self.js, self.content = js, content
    def json(self): return self.js
ASKED = []
def fake_sec(url, tries=4):
    ASKED.append(url)
    if "submissions" in url:
        miss = "0000000007" in url
        return Page({"filings": {"recent": {"form": ["8-K", "10-Q"] if miss else ["SC 14D9", "SC 14D9"] if "0000000001" in url else [], "accessionNumber": ["X-1", "X-2"], "filingDate": [str(date.today())] * 2, "isXBRL": [1, 1], "primaryDocument": ["a.htm", "x-2026.htm"]}}})
    return Page(content=XML.encode()) if url.endswith("/7/X2/x-2026_htm.xml") else None

if __name__ == "__main__":
    f = F.instance(XML.encode(), 7, "10-Q", "2026-11-01", "X-2")
    assert f == {"us-gaap": {"NetIncomeLoss": {"units": {"USD": [dict(val=123.0, end="2026-09-30", form="10-Q", filed="2026-11-01", accn="X-2", start="2026-01-01")]}}, "Assets": {"units": {"USD": [dict(val=900.0, end="2026-09-30", form="10-Q", filed="2026-11-01", accn="X-2")]}}}}, f
    os.chdir(tempfile.mkdtemp())
    with zipfile.ZipFile("f.zip", "w") as z:
        for c, js in co.items(): z.writestr(f"CIK{c:010d}.json", json.dumps(js))
    S.sec_get = fake_sec
    S.eps_estimates = lambda syms: ({s: [[2025, 4, 2.4, 2.4], [2026, 1, 2.5, 2.5], [2026, 2, 2.5, 2.5], [2026, 3, 2.6, 2.6], [2026, 4, 2.7, None]] for s in syms}, 0)
    S.get_json, S.sec_facts, S.time.sleep = fake, lambda p: Path("f.zip"), lambda s: None
    S.CONTACT = "123+me@users.noreply.github.com"
    try: S.check_contact(); raise AssertionError("noreply address accepted")
    except SystemExit: S.CONTACT = "me@example.com"
    S.check_contact()
    C.MIN_UNIVERSE, S.spy_price = 5, lambda: 600.0
    RUN.main()
    r = pd.read_csv("data/rankings.csv").set_index("symbol")
    want = {"GOOD": "CORE", "GOOD.B": "Second share class", "LOSS": "SPECULATIVE", "DILU": "Diluting too fast", "BURN": "Negative free cash flow", "EURO": "CORE", "TINY": "Under $2B market cap",
            "RICH": "Forward P/E over 60", "NOFIL": "No SEC financials", "ODD": "No SEC financials"}
    got = r.status.to_dict(); assert got == want, {k: (got.get(k), v) for k, v in want.items() if got.get(k) != v}
    assert "Read directly: 1." in Path("reports/data_check.md").read_text() and list(json.loads(Path("data/filled.json").read_text())) == ["X-2"]
    g = r.loc["GOOD"]
    near(g.growth_shown, .1, 2e-3); near(g.expected_growth, np.interp(.1, C.PAST, C.NEXT_OTHER), 2e-3)
    pe = 15e9 / 1.075e9; near(g.pe, pe, 1e-4); near(g.needed_growth, .16, 2e-3)                     # flat P/E and share count
    near(g.est_multiple, 2.1 * ((1 + g.expected_growth) / 1.16) ** 5, 5e-3)
    assert r["rank"].notna().sum() == 2 and r.spec_rank.notna().sum() == 1 and "Foreign filer" in r.loc["EURO"].alerts
    qd = pd.read_csv("data/value_queue.csv"); assert len(qd) == 0        # neither made-up stock is a candidate
    # a checked stock isn't repeated until earnings or 30 days
    t = date.today(); vc = pd.DataFrame([dict(symbol="A", date=str(t), data_through="x", rules=C.VALUE_RULES), dict(symbol="B", date=str(t), data_through="old", rules=C.VALUE_RULES), dict(symbol="E", date=str(t - timedelta(31)), data_through="x", rules=C.VALUE_RULES), dict(symbol="R", date=str(t), data_through="x", rules="")])
    z = RUN.queue(pd.DataFrame([dict(rank=i + 1, symbol=k, name=k, data_through="x", candidate=k != "Z", forecast_date=None if k == "U" else str(t)) for i, k in enumerate("AZBENRU")]), vc, t)
    assert z.needs_check.tolist() == ["no", "yes", "yes", "yes", "yes"] and not {"Z", "U"} & set(z.symbol) and z.reason.iloc[-1] == "rating rules changed", z
    # lasting edge, mostly the last 12 months: an old loss barely hurts, a recent fall hurts more than the same fall years ago, too little history isn't scored
    def co_(now, years, kind="Regular", ni=None):
        n = len(years)
        return dict(kind=kind, industry="I", sector="T", revenue=100., ebit=now, net_income=ni or now * .8, equity=80., gross_profit=40., fy_offset=1., revenue_recent_growth=.2,
                    **{f"revenue_y{i}": 100. for i in range(n)}, **{f"ebit_y{i}": y for i, y in enumerate(years)}, **{f"net_income_y{i}": y * .8 for i, y in enumerate(years)}, **{f"equity_y{i}": 80. for i in range(n)}, **{f"cost_y{i}": 60. for i in range(n)})
    dd = pd.DataFrame([co_(25., [25.] * 5), co_(25., [22., 5., -10., -20.]), co_(10., [25.] * 5), co_(10., [10., 10., 25., 25., 25.]), co_(25., [25.] * 3), co_(4., [30., 4., 4., 4., 4.], "Lender/Broker", 40.), co_(4., [4.] * 5, "Lender/Broker", 3.2), co_(18., [50., 48., 45., 40., 35.], "Lender/Broker", 40.)])          # sixth: tax gain; last: steady lender whose operating profit is reported low
    dd.loc[5, "ebit_y0"] = 4.
    u_ = RK.durability(dd, RK.Peers(dd)); assert u_[0] - u_[1] < 20 and u_[2] < u_[3] < u_[0] and pd.isna(u_[4]) and u_[5] < u_[7] - 20, u_.tolist()
    near(RK.weighted([pd.Series([1.]), pd.Series([0.]), pd.Series([0.])])[0], .60); near(RK.weighted([pd.Series([1.]), pd.Series([0.]), pd.Series([np.nan])])[0], .6 / .85)
    near(RK.by_year(pd.DataFrame(dict(fy_offset=[.75])), pd.Series([9.]), [pd.Series([v_]) for v_ in (4., 8., 8., 8.)])[1][0], 5.)          # months 13-24: 75% newest full year, 25% the one before
    near(F.extract(1, company()["facts"])["fy_offset"], .75, 1e-2)
    # real forecasts: replace the estimate, move PEG, fail the growth gate when too low, expire, and can be redone without a download
    import rerank
    sc = pd.DataFrame([dict(symbol=k, status="CORE", market_cap=1e10, net_income=1e9, sector="T", industry="I", kind="Regular", type="stock", returns=.3, fcf=1e9, revenue_growth_3y=.2, forward_growth=.3, forward_eps_growth=.25, forward_pe=20., answered=11, yes=8, checklist=c_, durability=60., odds=.3, **{q_: 70. for q_ in RK.QTEXT}) for k, c_ in (("HI", 60.), ("LOW", 90.), ("OLD", 50.))])
    fc = pd.DataFrame([dict(symbol="HI", sales_growth=.5, eps_growth=.4, date=str(t)), dict(symbol="LOW", sales_growth=.04, eps_growth=None, date=str(t)), dict(symbol="OLD", sales_growth=.01, eps_growth=None, date=str(t - timedelta(200)))])
    s0, s1 = RK.score(sc).set_index("symbol"), RK.score(sc, fc).set_index("symbol")
    assert s0["rank"]["LOW"] == 1 and s1["rank"]["HI"] == 1 and s1.missed["LOW"] == "sales growth" and s1.candidate["OLD"] and pd.isna(s1.forecast_date["OLD"])
    s2 = RK.score(sc, fc.assign(forward_pe=[30., None, None], market_cap_b=[8., None, None])).set_index("symbol")
    near(s2.forward_pe["HI"], 37.5); near(s2.forward_pe["LOW"], 20.); near(s2.peg["HI"], 37.5 / 40); near(RK.score(s2.reset_index()).forward_pe[0], 20.)          # P/E follows the price; without forecasts the estimate returns
    near(s1.peg["HI"], .5); near(s1.forward_growth["OLD"], .3); near(RK.score(s1.reset_index()).forward_growth[0], .3); near(sum(C.WEIGHTS.values()), 1)
    fc0 = pd.DataFrame([dict(symbol="GOOD", date=str(t), data_through="x", sales_growth=.2, eps_growth=.2, source="s"), dict(symbol="EURO", date=str(t), data_through="x", sales_growth=.02, eps_growth=.2, source="s")])
    fc0.to_csv("data/forecasts.csv", index=False); rerank.main(); r2 = pd.read_csv("data/rankings.csv").set_index("symbol")
    near(r2.forward_growth["GOOD"], .2); assert r2["rank"]["GOOD"] == 1 and list(r2.columns) == list(r.columns) and r2.forecast_date["GOOD"] == str(t)
    before_ = Path("data/rankings.csv").read_text(); rerank.main(); assert Path("data/rankings.csv").read_text() == before_          # running it twice changes nothing
    pd.concat([fc0, pd.DataFrame([dict(symbol="BAD", date=str(t), data_through="x", sales_growth=24.)])]).to_csv("data/forecasts.csv", index=False)
    try: rerank.main(); raise AssertionError("24 accepted as a growth rate")
    except SystemExit: pass
    fc0.to_csv("data/forecasts.csv", index=False)
    # merger filing noticed and sent to Claude; a confirmed buyout can't be a candidate; the watchlist is checked whatever its rank; estimates logged before the check
    assert r.deal_filing["GOOD"].startswith("SC 14D9") and "Merger filing" in r.loc["GOOD"].alerts and pd.isna(r.deal_filing["EURO"])
    s3 = RK.score(sc.assign(buyout=[True, False, False])).set_index("symbol"); assert not s3.candidate["HI"] and s3.missed["HI"] == "being bought out" and s3.candidate["LOW"]
    near(RK.five_year(pd.DataFrame(dict(forward_eps_growth=[.08, .08], forward_pe=[18., 36.], dividend_yield=[0., 2.])))[0], 1.08 ** 4); near(RK.five_year(pd.DataFrame(dict(forward_eps_growth=[.08], forward_pe=[36.], dividend_yield=[2.])))[0], 1.08 ** 4 * .75 + .1)
    Path("data/watchlist.csv").write_text("symbol,added,note\neuro,2026-12-31,\nNOPE,,\n"); Path("data/buyouts.csv").write_text(f"symbol,pending,date,price,source,note\nGOOD,yes,{t},1,s,\nOLDD,yes,2020-01-01,1,s,\nFAIL,no,{t},,s,\n")
    assert RUN.buyouts(t) == ({"GOOD"}, {"GOOD", "OLDD", "FAIL"}); rerank.main(); wq, fq = pd.read_csv("data/value_queue.csv"), pd.read_csv("data/forecast_queue.csv")
    assert wq.symbol.tolist() == ["EURO"] and wq.list[0] == "Watchlist" and wq.reason[0] == "new on the watchlist" and "GOOD" not in set(fq.symbol) and pd.read_csv("data/estimate_log.csv").used_to_design.eq("no").all()
    z = RUN.queue(pd.DataFrame([dict(rank=1, symbol="A", name="A", data_through="x", candidate=True, forecast_date=str(t)), dict(rank=None, symbol="W", name="W", data_through="x", candidate=False, forecast_date=None)]), pd.DataFrame([dict(symbol="W", date=str(t - timedelta(45)), data_through="x", rules=C.VALUE_RULES)]), t, ["W", "A"])
    assert z.symbol.tolist() == ["A", "W"] and z.needs_check.tolist() == ["yes", "no"]          # watchlist: 60 days, no duplicate
    S.robinhood_list = lambda: None                                    # Robinhood down: backup list is used
    RUN.main(); assert "saved backup" in Path("reports/data_check.md").read_text() and json.loads(Path("data/last_run.json").read_text())["backup"]
    os.environ["EVENT"] = "schedule"; before = Path("data/last_run.json").stat().st_mtime_ns; RUN.main()
    assert Path("data/last_run.json").stat().st_mtime_ns == before     # backup start does nothing the same day
    print("\nALL TESTS PASSED")
