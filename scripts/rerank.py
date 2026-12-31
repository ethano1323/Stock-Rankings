"""Re-ranks the saved results with the real analyst forecasts in data/forecasts.csv. Takes seconds and downloads nothing."""
import json, sys
from datetime import datetime
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
import config as C, sources as S, rank as R, run as RUN


def main():
    today = datetime.now(RUN.CT).date()
    p, fc = S.DATA / "rankings.csv", RUN.read_forecasts()
    d = pd.read_csv(p, keep_default_na=False, na_values=[""])
    if fc is None or not len(fc):
        S.stop("data/forecasts.csv is missing or empty.")
    bad = [r.symbol for r in fc.itertuples() if pd.notna(r.sales_growth) and not -0.9 < float(r.sales_growth) < 5]          # 24% must be written 0.24
    if bad:
        S.stop("these sales growth figures look wrong (write 24% as 0.24): " + ", ".join(bad))
    if "forward_pe" in fc:
        bad = [r.symbol for r in fc.itertuples() if pd.notna(r.forward_pe) and not (1 < float(r.forward_pe) < 1000 and float(r.market_cap_b) > 0)]
        if bad:
            S.stop("these forward P/Es look wrong or have no market_cap_b: " + ", ".join(bad))
    for c in ("missed", "trends", "alerts"):
        d[c] = d[c].fillna("")
    d = R.score(d, fc, pd.Timestamp(today)).sort_values(["rank", "spec_rank", "market_cap"], ascending=[True, True, False], na_position="last")
    d.reindex(columns=RUN.OUT).to_csv(p, index=False, float_format="%.6g")
    q = RUN.queue(d, pd.read_csv(S.DATA / "value_checks.csv", keep_default_na=False), today)
    q.to_csv(S.DATA / "value_queue.csv", index=False)
    left = RUN.forecast_queue(d, fc, today)
    left.to_csv(S.DATA / "forecast_queue.csv", index=False)
    h = S.DATA / "history" / f"{json.loads((S.DATA / 'last_run.json').read_text())['date']}.csv"          # the track record should show the final ranking
    if h.exists():
        old = pd.read_csv(h, keep_default_na=False, na_values=[""])
        top = d[d["rank"] <= 100].assign(list="core", spy=old.spy.iloc[0])
        pd.concat([top[list(old.columns)], old[old.list == "spec"]]).to_csv(h, index=False, float_format="%.8g")
    top = d[d.candidate].head(C.VALUE_CHECKS)
    print(f"{int(d.candidate.sum())} candidates. Top {C.VALUE_CHECKS}: {int(top.forecast_date.notna().sum())} have a real forecast. Lookups left: {len(left)}. Checklists waiting: {int((q.needs_check == 'yes').sum())}.")
    print("In the top 50 without a real forecast: " + (", ".join(top[top.forecast_date.isna()].symbol) or "none"))


if __name__ == "__main__":
    main()
