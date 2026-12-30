"""Research: how much of a company's past growth actually lasted over the next 5 years? Uses every company in the SEC file, including ones that later vanished."""
import json, os, sys, zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
import financials as F

_z = {}


def work(job):
    path, name = job
    z = _z.get(path) or _z.setdefault(path, zipfile.ZipFile(path))
    try:
        us = (json.loads(z.read(name)).get("facts") or {}).get("us-gaap") or {}
        if not us:
            return []
        Y = {}
        for f in ("revenue", "ebit", "net_income", "gross_profit"):
            rule, tags, _ = F.FLOW[f]
            Y[f] = {int(e[:4]) if e[5:] > "03-31" else int(e[:4]) - 1: v[0] for e, v in F.flows(us, tags, rule, "USD")[1].items()}
        S = {}
        for f in ("equity", "debt", "cash"):
            m = {}
            for tag in F.STOCKS[f][0][::-1]:
                for x in (us.get(tag) or {}).get("units", {}).get("USD", []):
                    if str(x.get("form", "")).startswith("10-K") and "start" not in x:
                        m[int(x["end"][:4]) if x["end"][5:] > "03-31" else int(x["end"][:4]) - 1] = x["val"]
            S[f] = m
        R, out = Y["revenue"], []
        for t in range(2012, 2021):
            r0, r3 = R.get(t), R.get(t - 3)
            if not r0 or not r3 or r0 < 2e8 or r3 < 5e7:
                continue
            e0, e3, e5 = (Y["ebit"].get(k, Y["net_income"].get(k)) for k in (t, t - 3, t + 5))
            eq = S["equity"].get(t)
            cap = eq + S["debt"].get(t, 0) - S["cash"].get(t, 0) if eq is not None else None
            seen = [R[k] for k in range(t - 7, t + 1) if R.get(k)]
            out.append(dict(t=t, g3=(r0 / r3) ** (1 / 3) - 1, g1=r0 / R[t - 1] - 1 if R.get(t - 1) else None, f5=(R[t + 5] / r0) ** .2 - 1 if R.get(t + 5) and R[t + 5] > 0 else None,
                            m0=e0 / r0 if e0 is not None else None, m3=e3 / r3 if e3 is not None else None, m5=e5 / R[t + 5] if e5 is not None and R.get(t + 5) else None,
                            gm=Y["gross_profit"][t] / r0 if t in Y["gross_profit"] else None, roic=e0 * .79 / cap if cap and cap > 0 and e0 is not None else None,
                            drop=any(b < .85 * a for a, b in zip(seen, seen[1:])), size=r0))
        return out
    except Exception:
        return []


def main(path):
    names = [n for n in zipfile.ZipFile(path).namelist() if n.startswith("CIK")]
    with ProcessPoolExecutor(os.cpu_count()) as ex:
        d = pd.DataFrame([r for x in ex.map(work, [(str(path), n) for n in names], chunksize=100) for r in x])
    d = d[(d.g3 > -.6) & (d.g3 < 2)]
    d["bin"] = pd.cut(d.g3, [-1, 0, .08, .15, .2, .3, .5, 2], labels=["<0", "0-8%", "8-15%", "15-20%", "20-30%", "30-50%", "50%+"])
    d["quality"] = np.where((d.roic >= .15) | (d.gm >= .5), "high", "other")
    L = ["# How long does growth last?", "", f"{len(d):,} company-years, 2012-2020, sales over $200M, each followed 5 years. {d.f5.notna().mean():.0%} still reported 5 years later.", ""]
    p = lambda x: "n/a" if pd.isna(x) else f"{x:.1%}"

    def tab(x, title):
        L.extend([f"## {title}", "", "| Past 3-yr growth | Cases | Still reporting | Past middle | Next 5 yrs: 25th | Middle | 75th |", "|---|---|---|---|---|---|---|"])
        for b, g in x.groupby("bin", observed=True):
            f = g.f5.dropna()
            L.append(f"| {b} | {len(g):,} | {g.f5.notna().mean():.0%} | {p(g.g3.median())} | {p(f.quantile(.25))} | {p(f.median())} | {p(f.quantile(.75))} |")
        L.append("")
    tab(d, "All"); tab(d[d.quality == "high"], "High quality: return on capital 15%+ or gross margin 50%+"); tab(d[d.quality == "other"], "Other"); tab(d[d["drop"]], "Sales had dropped 15%+ (cyclical)")
    tab(d[~d["drop"] & (d.quality == "high") & (d.t <= 2016)], "High quality, not cyclical, 2012-16"); tab(d[~d["drop"] & (d.quality == "high") & (d.t >= 2017)], "High quality, not cyclical, 2017-20")
    L += ["## Share of growth above 8% that lasted (middle case, past growth 15%+)", "", "| Group | 2012-16 | 2017-20 |", "|---|---|---|"]
    k = lambda x: "n/a" if len(x) < 30 else f"{((x.f5 - .08) / (x.g3.clip(upper=.6) - .08)).median():.2f} ({len(x):,})"
    fast = d[(d.g3 >= .15) & d.f5.notna()]
    for n, m in {"High quality, not cyclical": (fast.quality == "high") & ~fast["drop"], "Other, not cyclical": (fast.quality == "other") & ~fast["drop"], "Cyclical": fast["drop"]}.items():
        L.append(f"| {n} | {k(fast[m & (fast.t <= 2016)])} | {k(fast[m & (fast.t >= 2017)])} |")
    q = d[d.f5.notna() & (d.g3 >= .15) & (d.m0 > 0) & d.m5.notna() & ~d["drop"]].copy()
    q["profit5"] = np.where(q.m5 > 0, ((1 + q.f5) * (q.m5 / q.m0) ** .2 - 1), -1.0)
    q["state"] = np.select([q.m3 <= 0, q.m0 < .05, q.m0 - q.m3 > .03], ["Newly profitable", "Thin margin (under 5%)", "Margin rising 3+ pts"], "Steady margin")
    L += ["", "## Profit growth vs. sales growth, next 5 years (past sales growth 15%+)", "", "| Starting point | Cases | Sales growth, middle | Profit growth, middle | Margin then | Margin 5 yrs later | Lost money 5 yrs later |", "|---|---|---|---|---|---|---|"]
    for s, g in q.groupby("state"):
        L.append(f"| {s} | {len(g):,} | {p(g.f5.median())} | {p(g.profit5.median())} | {p(g.m0.median())} | {p(g.m5.median())} | {(g.m5 <= 0).mean():.0%} |")
    Path("reports").mkdir(exist_ok=True)
    Path("reports/growth_study.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    import sources as S
    main(S.sec_facts("/tmp/companyfacts.zip"))
