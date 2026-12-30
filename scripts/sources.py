"""Downloads: Robinhood (stock list, sector, market cap) and the SEC (financial filings)."""
import json, os, re, sys, time
from pathlib import Path
import pandas as pd, requests

RH = "https://api.robinhood.com"
DATA = Path("data")
CONTACT = os.environ.get("SEC_CONTACT", "").strip()          # the SEC requires a real contact email and refuses GitHub's noreply ones
UA_SEC = {"User-Agent": f"GameplanRanker {CONTACT}", "Accept-Encoding": "gzip, deflate"}
FACTS_URL = "https://www.sec.gov/Archives/edgar/daily-index/xbrl/companyfacts.zip"


def stop(msg):
    print(f"::error::STOPPED: {msg}")
    sys.exit(1)


def get_json(url, headers=None, tries=5, pause=2.0):
    for k in range(tries):
        try:
            r = requests.get(url, headers=headers, timeout=60)
            if r.ok:
                return r.json()
            title = re.search(r"<title>(.*?)</title>", r.text[:5000], re.S | re.I)
            print(f"  {r.status_code} from {url[:90]}" + (f" ({title.group(1).strip()[:90]})" if title else ""), flush=True)
            if r.status_code in (400, 401, 403, 404) and k >= 1:
                return None
        except (requests.RequestException, ValueError) as e:
            print(f"  {type(e).__name__} from {url[:90]}", flush=True)
        time.sleep(pause * (k + 1))
    return None


def robinhood_list():
    url, rows, seen = f"{RH}/instruments/?active_instruments_only=true", [], set()
    while url:
        if url in seen:
            break
        seen.add(url)
        js = get_json(url)
        if js is None:
            return None
        for x in js.get("results") or []:
            if not x:
                continue
            rows.append(dict(symbol=x.get("symbol"), name=x.get("simple_name") or x.get("name"), url=x.get("url"),
                             type=(x.get("type") or "unknown").lower(), country=x.get("country"), list_date=x.get("list_date"),
                             market=(x.get("market") or "").rstrip("/").split("/")[-1], is_spac=bool(x.get("is_spac")),
                             tradable=x.get("tradability") == "tradable" and bool(x.get("tradeable")) and x.get("state") == "active"))
        url = js.get("next")
        time.sleep(0.15)
    return pd.DataFrame(rows).drop_duplicates("url") if rows else None


FUND = ["market_cap", "shares_outstanding", "pe_ratio", "pb_ratio", "dividend_yield", "average_volume_30_days", "average_volume",
        "high_52_weeks", "low_52_weeks"]


def robinhood_fundamentals(symbols):
    out, failed = [], 0
    for i in range(0, len(symbols), 50):
        js = get_json(f"{RH}/fundamentals/?symbols={','.join(symbols[i:i + 50])}", tries=3)
        if js is None:
            failed += 1
            if failed >= 5 and not out:
                return None, failed
            continue
        for x in js.get("results") or []:
            if x:
                out.append({"url": x.get("instrument"), "sector": x.get("sector"), "industry": x.get("industry"), "about": x.get("description"), **{k: x.get(k) for k in FUND}})
        time.sleep(0.25)
    if not out:
        return None, failed
    f = pd.DataFrame(out).drop_duplicates("url")
    for c in FUND:
        f[c] = pd.to_numeric(f[c], errors="coerce")
    return f, failed


def check_contact():
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", CONTACT) or "github" in CONTACT.lower():
        stop("the SEC_CONTACT secret is missing or isn't a normal email address (README step 5).")


def sec_tickers():
    js = get_json("https://www.sec.gov/files/company_tickers_exchange.json", UA_SEC)
    if not js:
        return None
    t = pd.DataFrame(js["data"], columns=js["fields"])
    t["key"] = t.ticker.map(norm)
    return t.drop_duplicates("key")[["key", "cik"]]


def norm(s):
    return str(s or "").upper().replace(".", "-").replace("/", "-").replace(" ", "-")


def sec_facts(path):
    """One bulk file holding every company's filed numbers. Resumes if the download drops."""
    path = Path(path)
    for k in range(6):
        have = path.stat().st_size if path.exists() else 0
        try:
            h = dict(UA_SEC, **({"Range": f"bytes={have}-"} if have else {}))
            with requests.get(FACTS_URL, headers=h, stream=True, timeout=120) as r:
                if r.status_code == 416:
                    return path
                if not r.ok:
                    print(f"  {r.status_code} from the SEC bulk file", flush=True)
                    time.sleep(10 * (k + 1))
                    continue
                with open(path, "ab" if r.status_code == 206 else "wb") as f:
                    for chunk in r.iter_content(1 << 20):
                        f.write(chunk)
                return path
        except requests.RequestException as e:
            print(f"  {type(e).__name__} on the SEC bulk file, retrying", flush=True)
            time.sleep(10 * (k + 1))
    return None


def spy_price():
    js = get_json(f"{RH}/quotes/?symbols=SPY", tries=3)
    try:
        return float(js["results"][0]["last_trade_price"])
    except (TypeError, KeyError, IndexError, ValueError):
        return None
