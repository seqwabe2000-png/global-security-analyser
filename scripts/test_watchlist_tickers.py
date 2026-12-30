"""
Run on a machine with internet: checks every ticker from data/seed/watchlists
resolves on Yahoo Finance and prints any that return no data (fix them in
WATCHLIST_SYMBOL_MAP in scripts/build_global_universe.py, then rebuild).
Run: python3 scripts/test_watchlist_tickers.py
"""
import os
import sys

import pandas as pd
import yfinance as yf

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "scripts"))
from build_global_universe import load_watchlist_seeds  # noqa: E402

rows = pd.DataFrame(load_watchlist_seeds()).drop_duplicates("yf_ticker")
tickers = rows["yf_ticker"].tolist()
data = yf.download(tickers, period="1mo", progress=False, group_by="ticker", auto_adjust=False, threads=True)
bad = []
for t in tickers:
    try:
        ok = not data[t]["Close"].dropna().empty
    except Exception:
        ok = False
    if not ok:
        bad.append(t)
print(f"{len(tickers) - len(bad)}/{len(tickers)} watchlist tickers returned data.")
if bad:
    print("No data for:", ", ".join(bad))
