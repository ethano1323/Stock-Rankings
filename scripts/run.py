"""The whole process: download, check, screen, rank, save. Used by the schedule and the Run now button."""
import json, os, sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np, pandas as pd, requests
sys.path.insert(0, str(Path(__file__).parent))
import config as C, sources as S, data_check as DC, rank as R

CT = ZoneInfo("America/Chicago")
OUT = ["rank", "spec_rank", "symbol", "name", "status", "score", "spec_score", "five_year", "est_multiple", "needed_growth", "expected_growth", "growth_shown", "gap", "odds", "candidate", "missed", "forward_growth", "forward_pe", "peg", "forward_eps_growth", "forward_growth_est", "forward_eps_growth_est", "forward_pe_est", "forecast_date", "eps_growth_next", "returns", "s_checklist", "s_forward", "s_peg", "s_durability", "s_returns", "s_growth", "s_odds", "durability", "growth_recent", "quality", "checklist", "yes", "answered", "price_score",
       "pe", "exit_pe", "industry_pe", "market_cap", "price", "shares_outstanding", "dividend_yield", "share_growth", "revenue", "net_income", "fcf", "roic", "revenue_growth_3y", "revenue_recent_growth", "revenue_quarter_growth", "share_growth_1y", "gross_profit", "ebit", "equity", "usual_margin", "cyclical", "heavy", "sector", "industry", "kind", "type", "market", "foreign",
       "trends", "alerts", "why", "data_through", "deal_filing", "buyout", "sales_growth_needed", "sales_growth_est", "margin_change", "cash_years", "old_rank"] + list(R.QTEXT)


def read_forecasts():
    p = S.DATA / "forecasts.csv"
    return pd.read_csv(p, dtype=dict(symbol=str, data_through=str, date=str), keep_default_na=False, na_values=[""]) if p.exists() else None


def read_list(name, *cols):
    """A small hand-kept table in data/, empty if it doesn't exist yet."""
    p = S.DATA / name
    x = pd.read_csv(p, dtype=str, keep_default_na=False) if p.exists() else pd.DataFrame(columns=cols)
    x["symbol"] = x.symbol.str.strip().str.upper()
    return x[x.symbol != ""].drop_duplicates("symbol", keep="last")


def buyouts(today):
    """Stocks Claude confirmed are being bought for cash (data/buyouts.csv, pending = yes)."""
    b = read_list("buyouts.csv", "symbol", "pending", "date", "price", "source", "note")
    old = (pd.Timestamp(today) - pd.to_datetime(b.date, errors="coerce")).dt.days > C.BUYOUT_DAYS
    return set(b[(b.pending.str.lower() == "yes") & ~old].symbol), set(b.symbol)


def forecast_queue(d, fc, today, watch=(), known=frozenset()):
    """Stocks Claude must look up: real forecasts for the top 75, anything that would be there on the ranker's own estimate, and the watchlist. Also merger filings to confirm."""
    best = lambda x: x[x.candidate & x["rank"].notna()].sort_values("rank").head(C.FORECASTS)
    a, b = best(d), best(R.score(d))
    x = pd.concat([a, b[~b.symbol.isin(a.symbol)]])
    x = pd.concat([x, d[d.symbol.isin(watch) & ~d.symbol.isin(x.symbol)]])
    old = {r.symbol: r for r in fc.itertuples()} if fc is not None else {}
    rows = []
    for r in x.itertuples():
        f = old.get(r.symbol)
        need = "never looked up" if f is None else "new earnings" if str(f.data_through) != str(r.data_through) else \
            f"over {C.FORECAST_REFRESH} days old" if (today - date.fromisoformat(str(f.date))).days > C.FORECAST_REFRESH else ""
        deal = r.deal_filing if isinstance(getattr(r, "deal_filing", None), str) and r.symbol not in known else ""
        if need or deal:
            rows.append(dict(symbol=r.symbol, name=r.name, data_through=r.data_through, estimate=round(r.forward_growth_est, 3), reason=need or "confirm merger only", merger_filing=deal))
    return pd.DataFrame(rows, columns=["symbol", "name", "data_through", "estimate", "reason", "merger_filing"])


def queue(d, checks, today, watch=()):
    """Which of the top 50 and the watchlist need a fresh /value run, and why. Only stocks whose real forecast has been looked up can take a top 50 spot."""
    top = d[d["rank"].notna() & d.candidate & d.forecast_date.notna()].sort_values("rank").head(C.VALUE_CHECKS)
    more = d[d.symbol.isin(watch) & ~d.symbol.isin(top.symbol)]
    old = {r.symbol: r for r in checks.itertuples()} if len(checks) else {}
    rows = []
    for r in pd.concat([top, more]).itertuples():
        mine = len(rows) >= len(top)
        c, days = old.get(r.symbol), C.RECHECK_DAYS if len(rows) < C.VALUE_TOP and not mine else C.RECHECK_DAYS_LOWER
        need = ("new on the watchlist" if mine else "new to the top 50") if c is None else "rating rules changed" if (pd.to_numeric(getattr(c, "rules", 0), errors="coerce") or 0) != C.VALUE_RULES else "new earnings" if str(c.data_through) != str(r.data_through) else \
            f"over {days} days old" if (today - date.fromisoformat(str(c.date))).days > days else ""
        rows.append(dict(rank=int(r.rank) if pd.notna(r.rank) else None, symbol=r.symbol, name=r.name, data_through=r.data_through, needs_check="yes" if need else "no", reason=need, list="Watchlist" if mine else "Top 50"))
    q = pd.DataFrame(rows, columns=["rank", "symbol", "name", "data_through", "needs_check", "reason", "list"])
    q["rank"] = q["rank"].astype("Int64")
    return q


def save_queues(d, fc, today):
    """Writes the two to-do lists, and logs what the 5-year estimate said before each check so it can be judged fairly later."""
    watch = read_list("watchlist.csv", "symbol", "added", "note").symbol.tolist()
    lost = [s for s in watch if s not in set(d.symbol)]
    if lost:
        print("::warning::On the watchlist but not found on Robinhood: " + ", ".join(lost))
    q = queue(d, pd.read_csv(S.DATA / "value_checks.csv", keep_default_na=False), today, watch)
    left = forecast_queue(d, fc, today, watch, buyouts(today)[1])
    q.to_csv(S.DATA / "value_queue.csv", index=False)
    left.to_csv(S.DATA / "forecast_queue.csv", index=False)
    p = S.DATA / "estimate_log.csv"
    log = pd.read_csv(p) if p.exists() else pd.DataFrame(columns=["symbol", "date", "five_year", "score", "used_to_design"])
    x = d[d.symbol.isin(q[q.needs_check == "yes"].symbol) & d.five_year.notna()]
    x = pd.DataFrame(dict(symbol=x.symbol, date=str(today), five_year=x.five_year.round(3), score=x.score.round(2), used_to_design=x.symbol.isin(log[log.used_to_design == "yes"].symbol).map({True: "yes", False: "no"})))
    if len(x):
        (pd.concat([log, x]) if len(log) else x).drop_duplicates(["symbol", "date"], keep="last").to_csv(p, index=False)
    return q, left


def discord(new, d):
    hook = os.environ.get("DISCORD_WEBHOOK")
    if not hook or not new:
        return
    x = d[d.symbol.isin(new)].sort_values("rank")
    msg = "**New in the top 20**\n" + "\n".join(f"{int(r['rank'])}. **{r.symbol}** {r['name']}: {r.why}" for _, r in x.iterrows())
    try:
        requests.post(hook, json={"content": msg[:1900]}, timeout=20)
    except requests.RequestException as e:
        print(f"::warning::Discord alert failed: {type(e).__name__}")


def main():
    now = datetime.now(CT)
    last = S.DATA / "last_run.json"
    if os.environ.get("EVENT") == "schedule" and last.exists() and json.loads(last.read_text())["date"] == str(now.date()):
        print("Already ran today; this was the backup start.")
        return
    S.DATA.mkdir(exist_ok=True); (S.DATA / "history").mkdir(exist_ok=True); Path("reports").mkdir(exist_ok=True)
    S.check_contact()
    print("Checking the SEC lets us in", flush=True)
    tick = S.sec_tickers()
    if tick is None:
        S.stop("The SEC refused the ticker list. Send Claude this step.")
    print("1/5 Robinhood stock list", flush=True)
    keep, backup = S.DATA / "robinhood_list.csv", False
    rows = S.robinhood_list()
    if rows is None or len(rows) < C.MIN_UNIVERSE:
        if not keep.exists():
            S.stop("Robinhood's stock list didn't load. Run it again in an hour; if it repeats, send Claude this step.")
        rows, backup = pd.read_csv(keep, keep_default_na=False, na_values=[""]), True
    else:
        rows.to_csv(keep, index=False)
    u = rows[rows.tradable & rows.type.isin(C.STOCK_TYPES) & ~rows.is_spac & rows.symbol.notna()]
    print(f"   {len(rows):,} listed, {len(u):,} tradable stocks\n2/5 Sector, market cap and volume", flush=True)
    f, failed = S.robinhood_fundamentals(u.symbol.tolist())
    if f is None:
        S.stop("Robinhood's market caps didn't load. Send Claude this step.")
    print("3/5 SEC filings (large download)", flush=True)
    path = S.sec_facts(os.environ.get("FACTS_ZIP", "/tmp/companyfacts.zip"))
    if path is None:
        S.stop("The SEC bulk file didn't download. Run it again in an hour.")
    print("4/5 Reading financials", flush=True)
    d = DC.build(u, f, tick, path)
    want = d[(d.market_cap >= C.MIN_MARKET_CAP) & (d.dollar_volume >= C.MIN_DOLLAR_VOLUME) & ~d.duplicate]
    est, bad = S.eps_estimates(want.symbol.tolist())
    print(f"   estimates for {len(est):,} of {len(want):,}; {bad} failed", flush=True)
    old_est = S.DATA / "eps_estimates.json"
    if len(est) < 0.5 * len(want) and old_est.exists():
        print("::warning::Analyst estimates didn't load, so the last saved ones were used.")
        est = json.loads(old_est.read_text())
    elif est:
        (S.DATA / "eps_estimates.json").write_text(json.dumps(est, separators=(",", ":")))
    d = DC.screen(DC.forward(d, est))
    txt, good = DC.report(rows, d, failed, backup)
    Path("reports/data_check.md").write_text(txt)
    print("5/5 Ranking", flush=True)
    fc = read_forecasts()
    d["buyout"] = d.symbol.isin(buyouts(now.date())[0])
    d = R.rank(d, fc)
    n = int(d["rank"].notna().sum())
    pc = lambda x: "n/a" if pd.isna(x) else f"{x:.0%}"
    txt += f"\n**Candidates that pass every gate: {int(d.candidate.sum())} of {n:,} ranked. Analyst estimates: {int((~d.no_estimate & d["rank"].notna()).sum()):,}.**\n"
    m = d[d["rank"].notna() & ~d.candidate].missed.str.split("|").explode().value_counts()
    txt += "\n" + "\n".join(DC.table([[k, v] for k, v in m.items()], ["Gate missed", "Stocks"]))
    top = d[d["rank"] <= 40].sort_values("rank")
    txt += "\n".join(["", "## 8. Top 40", ""] + DC.table([[int(r["rank"]), r.symbol, r["name"][:30], f"{r.score:.0f}", pc(r.forward_growth), pc(r.revenue_growth_3y), f"{r.forward_pe:.0f}", f"{r.peg:.1f}", pc(r.returns), pc(r.share_growth_1y), pc(r.odds), f"{int(r.yes)}/{int(r.answered)}", r.industry, r["alerts"].replace("|", ", ")] for _, r in top.iterrows()],
                     ["Rank", "Ticker", "Company", "Score", "Fwd growth", "Sales 3y", "Fwd P/E", "PEG", "ROIC/ROE", "Shares 1y", "Odds", "Checklist", "Industry", "Flags"]))
    sp = d[d.spec_rank <= 15].sort_values("spec_rank")
    txt += "\n".join(["", "## 9. Speculative top 15", ""] + DC.table([[int(r.spec_rank), r.symbol, r["name"], f"{r.spec_score:.0f}", pc(r.sales_growth_needed), pc(r.sales_growth_est), f"{r.cash_years:.1f}", pc(r.share_growth), r.industry, r["alerts"].replace("|", ", ")] for _, r in sp.iterrows()],
                     ["Rank", "Ticker", "Company", "Score", "Sales growth needed", "Est.", "Cash years", "Shares", "Industry", "Flags"]))
    Path("reports/data_check.md").write_text(txt)
    if n == 0:
        S.stop("no stock could be ranked, so the last ranking was kept. Send Claude reports/data_check.md.")
    old = sorted(p for p in (S.DATA / "history").glob("*.csv") if p.stem < str(now.date()))
    prev = pd.read_csv(old[-1], keep_default_na=False, na_values=[""]) if old else None
    d["old_rank"] = d.symbol.map(prev[prev.list == "core"].set_index("symbol")["rank"]) if prev is not None else np.nan
    d = d.sort_values(["rank", "spec_rank", "market_cap"], ascending=[True, True, False], na_position="last")
    d.reindex(columns=OUT).to_csv(S.DATA / "rankings.csv", index=False, float_format="%.6g")
    h = pd.concat([d[d["rank"] <= 100].assign(list="core"), d[d.spec_rank <= 50].assign(list="spec", rank=lambda x: x.spec_rank, score=lambda x: x.spec_score)])
    h["spy"] = S.spy_price()
    h[["list", "rank", "symbol", "score", "price", "market_cap", "shares_outstanding", "spy"]].to_csv(S.DATA / "history" / f"{now.date()}.csv", index=False, float_format="%.8g")
    vc = S.DATA / "value_checks.csv"
    if not vc.exists():
        vc.write_text("symbol,date,data_through,rating,yes_count,base,bull,conviction,summary,rules\n")
    save_queues(d, fc, now.date())
    if prev is not None:
        was = set(prev[(prev.list == "core") & (prev["rank"] <= 20)].symbol)
        discord([s for s in d[d["rank"] <= 20].symbol if s not in was], d)
    last.write_text(json.dumps(dict(date=str(now.date()), time=now.strftime("%a %b %-d, %-I:%M %p Central"), data_ok=bool(good), ranked=n, speculative=int(d.spec_rank.notna().sum()), checked=len(u), backup=backup)))
    print(txt)
    print(d[d["rank"] <= 20][["rank", "symbol", "score", "why"]].to_string(index=False))


if __name__ == "__main__":
    main()
