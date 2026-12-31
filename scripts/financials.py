"""Turns one company's raw SEC facts into clean yearly and trailing-12-month numbers."""
import json, zipfile
import xml.etree.ElementTree as ET
from datetime import date
import config as C

FLOW = {  # field: (rule, US tags, foreign (IFRS) tags)
    "revenue": ("max", ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet", "RevenuesNetOfInterestExpense",
                        "RevenueFromContractWithCustomerIncludingAssessedTax"], ["Revenue", "RevenueFromContractsWithCustomers"]),
    "gross_profit": ("first", ["GrossProfit"], ["GrossProfit"]),
    "cost": ("first", ["CostOfRevenue", "CostOfGoodsAndServicesSold", "CostOfGoodsSold"], ["CostOfSales"]),
    "ebit": ("first", ["OperatingIncomeLoss"], ["ProfitLossFromOperatingActivities"]),
    "net_income": ("first", ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic", "ProfitLoss"], ["ProfitLossAttributableToOwnersOfParent", "ProfitLoss"]),
    "ocf": ("first", ["NetCashProvidedByUsedInOperatingActivities", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"],
            ["CashFlowsFromUsedInOperatingActivities"]),
    "capex": ("first", ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets", "PaymentsToAcquireOtherPropertyPlantAndEquipment"],
              ["PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities"]),
    "rnd": ("first", ["ResearchAndDevelopmentExpense", "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost"], ["ResearchAndDevelopmentExpense"]),
    "sbc": ("first", ["ShareBasedCompensation", "AllocatedShareBasedCompensationExpense"], ["AdjustmentsForSharebasedPayments"]),
    "da": ("first", ["DepreciationDepletionAndAmortization", "DepreciationAndAmortization", "DepreciationAmortizationAndAccretionNet"], ["DepreciationAndAmortisationExpense"]),
}
STOCKS = {
    "equity": (["StockholdersEquity", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"], ["EquityAttributableToOwnersOfParent", "Equity"]),
    "assets": (["Assets"], ["Assets"]),
    "cash": (["CashAndCashEquivalentsAtCarryingValue", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"], ["CashAndCashEquivalents"]),
    "debt": (["LongTermDebt", "LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations"], ["Borrowings", "NoncurrentPortionOfNoncurrentBorrowings"]),
    "st_inv": (["ShortTermInvestments", "MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent"], ["CurrentInvestments"]),
    "goodwill": (["Goodwill"], ["Goodwill"]),
    "intangibles": (["IntangibleAssetsNetExcludingGoodwill", "FiniteLivedIntangibleAssetsNet"], ["IntangibleAssetsOtherThanGoodwill"]),
}
# Basic shares: the diluted count jumps when a company turns profitable, which looked like dilution (Palantir)
SHARES = (["WeightedAverageNumberOfSharesOutstandingBasic", "WeightedAverageNumberOfShareOutstandingBasicAndDiluted", "WeightedAverageNumberOfDilutedSharesOutstanding"],
          ["WeightedAverageShares", "AdjustedWeightedAverageShares"])
BANK_REV = (["InterestIncomeExpenseNet"], ["NoninterestIncome"])      # added together when a bank files no total revenue
ANNUAL = ("10-K", "20-F", "40-F")


def D(s):
    return date.fromisoformat(s)


def days(a, b):
    return (D(b) - D(a)).days


def is_year(s, e):
    return 340 <= days(s, e) <= 385


def currency(tax):
    """The company's reporting currency: whichever unit has the most recent balance sheet or income numbers."""
    best = ("", "")
    for tag in ("Assets", "NetIncomeLoss", "ProfitLoss", "Revenues", "Revenue"):
        for u, xs in (tax.get(tag) or {}).get("units", {}).items():
            if len(u) == 3 and xs:
                last = max(x["end"] for x in xs)
                if last > best[0] or (last == best[0] and u == "USD"):
                    best = (last, u)
    return best[1] or "USD"


def flows(tax, tags, rule, unit):
    """{(start, end): value} for all filings, and the same for yearly filings only. The latest filing of a period wins."""
    every, yearly = {}, {}
    for tag in tags:
        a, y = {}, {}
        for x in (tax.get(tag) or {}).get("units", {}).get(unit, []):
            if "start" not in x or x.get("val") is None:
                continue
            k, f = (x["start"], x["end"]), x.get("filed", "")
            if k not in a or f >= a[k][1]:
                a[k] = (x["val"], f)
            if str(x.get("form", "")).startswith(ANNUAL) and is_year(*k) and (x["end"] not in y or f >= y[x["end"]][1]):
                y[x["end"]] = (x["val"], f, x["start"])
        for src, dst in ((a, every), (y, yearly)):
            for k, v in src.items():
                if k not in dst or (rule == "max" and v[0] > dst[k][0]):
                    dst[k] = v
    return every, yearly


def trailing(every, yearly):
    """Last 12 months = last full year + this year so far - the same stretch last year."""
    if not yearly:
        return None, None, None
    e = max(yearly)
    v, _, s = yearly[e]
    now = [(k, x[0]) for k, x in every.items() if abs(days(e, k[0]) - 1) <= 10 and k[1] > e and days(*k) < 340]
    before = [x[0] for k, x in yearly.items() if 340 <= days(k, e) <= 385]
    annual = v / before[0] - 1 if before and before[0] > 0 else None
    if not now:
        return v, e, annual
    (ns, ne), nv = max(now, key=lambda z: z[0][1])
    prior = [(abs(days(*k) - days(ns, ne)), x[0]) for k, x in every.items() if abs(days(s, k[0])) <= 10 and abs(days(*k) - days(ns, ne)) <= 10]
    if not prior:
        return v, e, annual
    p = min(prior)[1]
    return v + nv - p, ne, (nv / p - 1 if p > 0 else None)


def share_growth(tax, tags):
    """Yearly share growth over up to 3 years. Each step compares two years inside ONE filing, so stock splits can't distort it."""
    best = {}
    for tag in tags:
        by = {}
        for x in (tax.get(tag) or {}).get("units", {}).get("shares", []):
            if "start" in x and x.get("val") and str(x.get("form", "")).startswith(ANNUAL) and is_year(x["start"], x["end"]):
                by.setdefault((x.get("filed", ""), x.get("accn")), {}).setdefault(x["end"], x["val"])
        if by and max(e for v in by.values() for e in v) > max((e for v in best.values() for e in v), default=""):
            best = by
    by = best
    step = {}
    for key in sorted(by):
        ends = sorted(by[key])
        for a, b in zip(ends, ends[1:]):
            if 340 <= days(a, b) <= 385:
                step[b] = by[key][b] / by[key][a]
    last = [step[k] for k in sorted(step)[-3:]]
    if not last or not all(0.05 < x < 20 for x in last):
        return None
    p = 1.0
    for x in last:
        p *= x
    return p ** (1 / len(last)) - 1


def share_growth_1y(tax, tags):
    """Newest filing's average share count against the same period a year earlier, taken inside that one filing so splits don't matter."""
    best = None
    for tag in tags:
        by = {}
        for x in (tax.get(tag) or {}).get("units", {}).get("shares", []):
            if "start" in x and x.get("val"):
                by.setdefault((x.get("filed", ""), x.get("accn")), {})[(x["start"], x["end"])] = x["val"]
        for key in sorted(by, reverse=True)[:3]:
            f = by[key]
            now = max(f, key=lambda k: (k[1], k[0]))                       # latest end, shortest period
            then = [k for k in f if abs(days(k[1], now[1]) - 365) <= 12 and abs(days(*k) - days(*now)) <= 12]
            if then and 0.05 < f[now] / f[then[0]] < 20 and (best is None or now[1] > best[0]):
                best = (now[1], f[now] / f[then[0]] - 1)
                break
    return best[1] if best else None


def extract(cik, facts):
    us, foreign = facts.get("us-gaap") or {}, facts.get("ifrs-full") or {}

    def newest(t):
        return max((x["end"] for g in ("Assets", "ProfitLoss", "NetIncomeLoss") for xs in (t.get(g) or {}).get("units", {}).values() for x in xs), default="")
    ix = 1 if newest(foreign) > newest(us) else 0
    tax = foreign if ix else us
    if not tax:
        return None
    unit = currency(tax)
    o = {"cik": cik, "standard": "IFRS" if ix else "US", "currency": unit}
    yr = {}
    for f, (rule, *tags) in FLOW.items():
        every, yearly = flows(tax, tags[ix], rule, unit)
        if f == "revenue" and not ix:
            (ea, ya), (eb, yb) = (flows(tax, t, "first", unit) for t in BANK_REV)
            for dst, a, b in ((every, ea, eb), (yearly, ya, yb)):
                for k in set(a) & set(b) - set(dst):
                    dst[k] = (a[k][0] + b[k][0], *a[k][1:])
        o[f], o[f + "_asof"], o[f + "_recent_growth"] = trailing(every, yearly)
        yr[f] = {k: v[0] for k, v in yearly.items()}
        for i, e in enumerate(sorted(yr[f], reverse=True)[:6]):
            o[f"{f}_y{i}"] = yr[f][e]
    if o["gross_profit"] is None and o["revenue"] is not None and o["cost"] is not None and o["revenue_asof"] == o["cost_asof"]:
        o["gross_profit"] = o["revenue"] - o["cost"]
    fy = sorted(yr["revenue"] or yr["net_income"], reverse=True)[:6]
    for f, tags in STOCKS.items():
        best, at = None, {}
        for tag in tags[ix]:
            xs = [x for x in (tax.get(tag) or {}).get("units", {}).get(unit, []) if "start" not in x]
            for x in sorted(xs, key=lambda z: z.get("filed", "")):
                at.setdefault(x["end"], {})[tag] = x["val"]
            if xs:
                x = max(xs, key=lambda z: (z["end"], z.get("filed", "")))
                if best is None or x["end"] > best["end"]:
                    best = x
        o[f] = best["val"] if best else None
        for i, e in enumerate(fy):
            near = [x for x in at if abs(days(e, x)) <= 7]
            if near:
                v = at[min(near, key=lambda x: abs(days(e, x)))]
                o[f"{f}_y{i}"] = next(v[t] for t in tags[ix] if t in v)
    # Newest quarter against the same quarter a year earlier, and share count over the last year (both straight from one filing where possible)
    ev = flows(tax, FLOW["revenue"][1 + ix], "max", unit)[0]
    qs = sorted((k for k in ev if 80 <= days(*k) <= 100), key=lambda k: k[1])
    if qs:
        last = qs[-1]
        prior = [k for k in qs if abs(days(k[1], last[1]) - 365) <= 12 and ev[k][0] > 0]
        o["revenue_quarter_growth"] = ev[last][0] / ev[prior[-1]][0] - 1 if prior else None
    o["share_growth_1y"] = share_growth_1y(tax, SHARES[ix])
    forms = [(x["end"], str(x.get("form", ""))) for g in ("Assets", "ProfitLoss", "NetIncomeLoss") for xs in (tax.get(g) or {}).get("units", {}).values() for x in xs if str(x.get("form", "")).startswith(ANNUAL)]
    o["files_abroad"] = float(bool(forms) and max(forms)[1].startswith(("20-F", "40-F")))      # yearly filers get the longer deadline
    o["years"] = max(len(yr["revenue"]), len(yr["net_income"]))
    o["data_through"] = max((o[f + "_asof"] for f in ("revenue", "net_income") if o[f + "_asof"]), default=None)
    o["share_growth"] = share_growth(tax, SHARES[ix])
    o["fy_offset"] = min(1, max(0, days(fy[0], o["data_through"]) / 365.25)) if fy and o["data_through"] else None      # how far the last 12 months run past the newest full year
    ends = sorted(yr["revenue"])
    first = ends[-min(4, len(ends))] if len(ends) >= 3 else None
    if first and yr["revenue"][first] > 0 and yr["revenue"][ends[-1]] > 0:
        o["revenue_growth_3y"] = (yr["revenue"][ends[-1]] / yr["revenue"][first]) ** (365.25 / days(first, ends[-1])) - 1
    ni = [yr["net_income"][k] for k in sorted(yr["net_income"])[-3:]]
    # Cycle: did sales ever drop hard in the last 8 years, and where was the peak just before the latest drop?
    s = [(e, yr["revenue"][e]) for e in ends if yr["revenue"][e] > 0][-8:]
    drops = [i for i in range(1, len(s)) if s[i][1] < (1 - C.CYCLE_DROP) * s[i - 1][1]]
    o["sales_drop"] = 1 - s[drops[-1]][1] / s[drops[-1] - 1][1] if drops else None
    if drops and days(s[drops[-1] - 1][0], s[-1][0]) > 300:
        pe, pv = s[drops[-1] - 1]
        o["growth_from_peak"] = (s[-1][1] / pv) ** (365.25 / days(pe, s[-1][0])) - 1
    if len(s) >= 2:
        i = max(0, len(s) - 6)
        o["revenue_growth_5y"] = (s[-1][1] / s[i][1]) ** (365.25 / days(s[i][0], s[-1][0])) - 1
    mg = sorted(yr["net_income"][e] / yr["revenue"][e] for e in ends[-5:] if yr["revenue"][e] > 0 and e in yr["net_income"])
    o["usual_margin"] = (mg[(len(mg) - 1) // 2] + mg[len(mg) // 2]) / 2 if len(mg) >= 3 else None
    o["net_income_3y_avg"] = sum(ni) / len(ni) if ni else None
    if o["ocf"] is not None:
        o["fcf"] = o["ocf"] - (o["capex"] or 0)
    if o["ebit"] is not None and o["equity"] is not None:
        cap = o["equity"] + (o["debt"] or 0) - (o["cash"] or 0)
        o["roic"] = o["ebit"] * 0.79 / cap if cap > 0 else None
    return o


KEEP = {t for v in FLOW.values() for g in v[1:] for t in g} | {t for v in STOCKS.values() for g in v for t in g} | {t for g in (*SHARES, *BANK_REV) for t in g}


def merge(*many):
    out = {}
    for facts in many:
        for tax, tags in (facts or {}).items():
            for tag, body in tags.items():
                for unit, xs in body.get("units", {}).items():
                    out.setdefault(tax, {}).setdefault(tag, {"units": {}})["units"].setdefault(unit, []).extend(xs)
    return out


REPORTED = {t for f in ("net_income", "revenue") for g in FLOW[f][1:] for t in g}


def recent_filings(facts, since):
    """Filing numbers whose sales or profit are already in the bulk file. (TSMC's 2025 report was there with only its cover page.)"""
    return sorted({x["accn"] for name, tax in facts.items() if name != "dei" for tag, body in tax.items() if tag in REPORTED for xs in body["units"].values() for x in xs if x.get("filed", "") >= since and x.get("accn")})


def instance(xml, cik, form, filed, accn):
    """Reads one filing's own data file into the same shape as the bulk file. Segment-level numbers are skipped."""
    root = ET.fromstring(xml)
    name = lambda e: e.tag.rsplit("}", 1)[-1]
    ctx, who, unit = {}, {}, {}
    for e in root:
        if name(e) == "context":
            p, seg, ident = {}, False, ""
            for x in e.iter():
                n = name(x)
                if n in ("segment", "scenario"):
                    seg = True
                elif n == "identifier":
                    ident = (x.text or "").strip()
                elif n in ("instant", "startDate", "endDate"):
                    p[n] = (x.text or "").strip()[:10]
            if not seg:
                ctx[e.get("id")], who[e.get("id")] = p, int(ident) if ident.isdigit() else 0
        elif name(e) == "unit":
            m = [(x.text or "").strip().split(":")[-1] for x in e.iter() if name(x) == "measure"]
            if len(m) == 1:
                unit[e.get("id")] = m[0]
    mine = {k for k, v in who.items() if v == cik} or set(who)
    out = {}
    for e in root:
        c = e.get("contextRef")
        if c not in mine or name(e) not in KEEP or e.get("unitRef") not in unit:
            continue
        ns = e.tag.lower()
        tax = "us-gaap" if "us-gaap" in ns else "ifrs-full" if "ifrs" in ns else None
        try:
            v = float(e.text)
        except (TypeError, ValueError):
            continue
        p = ctx[c]
        if tax and ("instant" in p or ("startDate" in p and "endDate" in p)):
            f = dict(val=v, end=p.get("instant") or p["endDate"], form=form, filed=filed, accn=accn)
            if "startDate" in p:
                f["start"] = p["startDate"]
            out.setdefault(tax, {}).setdefault(name(e), {"units": {}})["units"].setdefault(unit[e.get("unitRef")], []).append(f)
    return out


_zip = {}


def one(job):
    path, cik, since, extra = job
    z = _zip.get(path) or _zip.setdefault(path, zipfile.ZipFile(path))

    def read(c):
        try:
            return json.loads(z.read(f"CIK{c:010d}.json")).get("facts") or {}
        except KeyError:
            return {}
    try:
        facts = merge(read(cik), read(C.PREDECESSOR[cik]) if cik in C.PREDECESSOR else {}, extra)
        o = extract(cik, facts) or {"cik": cik}
        o["filings"] = "|".join(recent_filings(facts, since))
        return o
    except Exception as e:                      # one odd filing must not stop the run, but it is counted in the report
        return {"cik": cik, "error": f"{type(e).__name__}: {e}"[:120]}
