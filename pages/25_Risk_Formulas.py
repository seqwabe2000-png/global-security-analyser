import pandas as pd
import streamlit as st

from src import glossary as gl
from src import portfolio as pf
from src import portfolio_ui as pui
from src.common import bootstrap

bootstrap("Risk Formulas & Glossary", "📐")
cfg = pui.settings_sidebar()

st.title("📐 Risk formulas & glossary")
st.caption("Every number, acronym and method used on the portfolio pages: what it is, the formula, and how to read it. "
           "The same explanations appear under each chart (📖 expanders) and when you hover ⓘ on a metric or a table header.")

P = pf.PERIODS_PER_YEAR[cfg["frequency"]]
st.info(f"**Current settings** — base currency **{cfg['base']}** · **{cfg['frequency']}** returns (P = {P} per year) · "
        f"lookback **{cfg['lookback']}** · risk-free rate **{cfg['rf']:.2%}** · VaR **{cfg['conf']:.1%}** confidence over "
        f"**{cfg['h']}** trading days (= {pf.horizon_periods(cfg['h'], P):.2f} {cfg['frequency'].lower()} periods).")

tab_az, tab_groups, tab_notation, tab_data = st.tabs(["🔤 A–Z acronyms", "📚 By topic (with formulas)", "✏️ Notation",
                                                     "🧹 Data handling"])

entries = sorted(gl.G.values(), key=lambda e: (e["abbr"] or e["name"]).lower())

with tab_az:
    q = st.text_input("Search (name, acronym or words in the explanation)", key="gl_q", placeholder="e.g. CTR, drawdown, tail")
    rows = [{"Acronym / label": e["abbr"] or "—", "Full name": e["name"], "What it is": e["meaning"],
             "Formula": e["text"], "How to read it": e["read"], "Topic": e["group"]} for e in entries]
    df = pd.DataFrame(rows)
    if q:
        ql = q.lower()
        df = df[df.apply(lambda r: ql in " ".join(map(str, r.values)).lower(), axis=1)]
    st.caption(f"{len(df)} of {len(entries)} terms — click a term to open its explanation and formula.")
    keep = set(df["Full name"])
    for e in entries:
        if e["name"] not in keep:
            continue
        with st.expander(f"**{e['abbr'] or '—'}**  ·  {e['name']}", expanded=bool(q) and len(df) <= 3):
            st.markdown(e["meaning"])
            if e["latex"]:
                st.latex(e["latex"])
            if e["text"]:
                st.caption(f"In words / Excel: {e['text']}")
            if e["read"]:
                st.markdown(f"**How to read it:** {e['read']}")
            st.caption(f"Topic: {e['group']}")
    st.download_button("⬇️ Download the glossary (CSV)", pd.DataFrame(rows).to_csv(index=False).encode(),
                       "risk_glossary.csv")

with tab_groups:
    pick = st.multiselect("Topics", gl.GROUPS, default=gl.GROUPS, key="gl_groups")
    for g in pick:
        st.subheader(g)
        for e in [x for x in gl.G.values() if x["group"] == g]:
            with st.container(border=True):
                st.markdown(f"**{e['name']}**" + (f"  ·  `{e['abbr']}`" if e["abbr"] else ""))
                st.markdown(e["meaning"])
                if e["latex"]:
                    st.latex(e["latex"])
                if e["text"]:
                    st.caption(f"In words / Excel: {e['text']}")
                if e["read"]:
                    st.markdown(f"<span style='color:#8B93A7'><b>How to read it:</b> {e['read']}</span>", unsafe_allow_html=True)

with tab_notation:
    st.dataframe(pd.DataFrame(gl.NOTATION, columns=["Symbol", "Meaning"]), hide_index=True, width="stretch")
    st.markdown("""
**Worked example (two assets).** Weights w = (60%, 40%), volatilities σ = (20%, 10%), correlation ρ = 0.3.
Σ₁₂ = 0.3 × 0.20 × 0.10 = 0.006, so σp² = 0.6²·0.04 + 0.4²·0.01 + 2·0.6·0.4·0.006 = 0.01888 → **σp = 13.7%**,
versus 16% weighted-average volatility → diversification ratio 16 / 13.74 = **1.16**.
MCTR₁ = (0.04·0.6 + 0.006·0.4) / 0.1374 = 0.192 → CTR₁ = 0.6 × 0.192 = 11.5 pts of the 13.7 (**84% of risk** from 60% of capital).
""")

with tab_data:
    st.markdown("""
- **Prices**: Yahoo Finance adjusted closes (dividends reinvested), cached on disk for 6 hours; *Refresh prices* in the sidebar forces a re-download.
- **JSE cents/rands glitches**: JSE shares are quoted in cents; if a bar jumps by ~100× (a unit flip) the rest of the series is rescaled, and one-bar spikes that immediately reverse are removed. Every correction is listed under *Data notes* on each page.
- **FX**: each asset is converted to the base currency with Yahoo's `CCYBASE=X` daily rate (e.g. `USDZAR=X`). Benchmarks are converted too, so betas are measured consistently.
- **Mixed histories**: covariances use each pair's full overlapping history; the constant-weight back-test re-spreads the weight of a not-yet-listed asset over the others until it has data.
- **Cash** (`CASH` ticker): zero volatility, earns the risk-free rate.
- **Frequencies**: weekly = Friday close, monthly = month-end close. Daily data drops weekends (crypto) and forward-fills holidays up to 5 days.
- **Check against your workbook**: using the TFSA_WEEKLY_VOL sheet's own weekly returns and allocations, this engine reproduces its portfolio volatility (9.7639%) and equal-weight average correlation (0.2819) exactly.
""")
