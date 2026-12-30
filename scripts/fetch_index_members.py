"""
Download index constituent lists (run on a machine with internet) into
data/seed/index_members/<Index name>.csv, then rebuild the universe:

    python3 scripts/fetch_index_members.py
    python3 scripts/build_global_universe.py

Source: the daily holdings CSV that iShares publishes for each index ETF
(free, no key). Russell 2000 (IWM) is included by default; S&P 500 / S&P 400 /
Nasdaq 100 / Dow 30 already ship in data/seed/us_equities_seed.csv, but you can
refresh or add more by extending ISHARES below.
"""
import io
import os
import sys

import pandas as pd
import requests

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "data", "seed", "index_members")
os.makedirs(OUT, exist_ok=True)

# label -> iShares holdings CSV URL
ISHARES = {
    "Russell 2000": "https://www.ishares.com/us/products/239710/ishares-russell-2000-etf/1467271812596.ajax?fileType=csv&fileName=IWM_holdings&dataType=fund",
    "Russell 1000": "https://www.ishares.com/us/products/239707/ishares-russell-1000-etf/1467271812596.ajax?fileType=csv&fileName=IWB_holdings&dataType=fund",
}
ONLY = sys.argv[1:] or ["Russell 2000"]


def parse_ishares(text: str) -> pd.DataFrame:
    lines = text.splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("Ticker,"))
    df = pd.read_csv(io.StringIO("\n".join(lines[start:])), on_bad_lines="skip")
    df = df[df.get("Asset Class", "Equity") == "Equity"]
    df = df[df["Ticker"].astype(str).str.match(r"^[A-Z][A-Z0-9 .\-]*$")]
    return pd.DataFrame({
        "yf_ticker": df["Ticker"].astype(str).str.strip().str.replace(" ", "-").str.replace(".", "-", regex=False),
        "name": df["Name"].astype(str).str.title(),
        "gics_sector": df.get("Sector", ""),
        "industry": "",
    }).drop_duplicates("yf_ticker")


for label in ONLY:
    url = ISHARES[label]
    try:
        r = requests.get(url, timeout=60, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        members = parse_ishares(r.text)
        path = os.path.join(OUT, f"{label}.csv")
        members.to_csv(path, index=False)
        print(f"{label}: {len(members)} constituents -> {path}")
    except Exception as e:
        print(f"{label}: download failed ({e}) -- keeping any existing file.")
