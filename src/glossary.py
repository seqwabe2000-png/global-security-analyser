"""
Glossary of every metric, acronym and method used by the portfolio pages.

Each entry has
    name     full name
    abbr     the short label / acronym shown on screen ("" if none)
    group    section on the Risk Formulas page
    latex    the formula (rendered with st.latex)
    text     the same formula in plain text (used in hover tooltips)
    meaning  what it is, in one or two sentences
    read     how to interpret it: direction, typical ranges, caveats

Notation used throughout
    r_t      simple return in period t (base currency)      P   periods per year (252 / 52 / 12)
    w_i      weight of holding i (sums to 1)                 Σ   annualised covariance matrix
    μ_i      annualised mean return of i                     σ   annualised volatility (std dev)
    r_f      risk-free rate (3-month T-bill)                 m   benchmark (S&P 500, JSE Top 40 ...)
    h        horizon in trading days (VaR)                   c   confidence level (e.g. 95%)
"""

NOTATION = [
    ("r_t", "Simple return in period t, in the base currency: P_t·X_t / (P_{t−1}·X_{t−1}) − 1"),
    ("P", "Periods per year: 252 for daily, 52 for weekly, 12 for monthly returns"),
    ("w, wᵢ", "Portfolio weights (fractions that sum to 1); w is the vector of all weights"),
    ("μ, μᵢ", "Annualised arithmetic mean return (mean periodic return × P)"),
    ("σ, σᵢ, σp", "Annualised volatility = standard deviation of returns × √P (σp for the portfolio)"),
    ("Σ", "Annualised covariance matrix of holdings' returns"),
    ("ρ", "Correlation coefficient, between −1 and +1"),
    ("β", "Beta: sensitivity to a benchmark"),
    ("r_f", "Risk-free rate: SA 3-month T-bill (ZAR base) or US 3-month T-bill (USD base)"),
    ("m", "A benchmark (S&P 500, JSE Top 40 ...), converted to the base currency"),
    ("c, z_c", "Confidence level (e.g. 95%) and its standard-normal quantile (z₉₅ = 1.645, z₉₉ = 2.326)"),
    ("h", "Risk horizon in trading days (VaR); converted to periods of the chosen frequency"),
    ("X_t", "FX rate converting the asset's local currency into the base currency"),
    ("pp", "Percentage points: the arithmetic difference between two percentages (12% → 10% = −2 pp)"),
]

G = {}


def _e(key, name, abbr, group, latex, text, meaning, read):
    G[key] = dict(key=key, name=name, abbr=abbr, group=group, latex=latex, text=text, meaning=meaning, read=read)


# ---------------------------------------------------------------- Inputs & data
_e("returns", "Periodic return (base currency)", "r", "Inputs & data",
   r"r_{i,t} = \frac{P_{i,t}\,X_{t}}{P_{i,t-1}\,X_{t-1}} - 1",
   "r = (P_t × FX_t) / (P_t−1 × FX_t−1) − 1",
   "The percentage change of an asset over one period after converting its price into the base currency, so currency "
   "moves (e.g. the rand) are part of the return. Adjusted closes are used, so dividends are reinvested.",
   "Daily, weekly (Friday close) or monthly (month-end) per the sidebar. Weekly is the default because the JSE, US "
   "and crypto close at different times, which makes daily cross-market correlations look too low.")
_e("ann_return", "Annualised mean return", "μ / Ann. return", "Inputs & data",
   r"\mu = \bar r \times P", "μ = average periodic return × P",
   "The average periodic return scaled to a year (arithmetic). This is what the optimiser and Sharpe ratio use.",
   "Backward-looking, not a forecast. Arithmetic μ is always ≥ the compound rate (CAGR); the gap grows with volatility "
   "(roughly μ − CAGR ≈ σ²/2).")
_e("cagr", "Compound annual growth rate", "CAGR", "Inputs & data",
   r"\text{CAGR} = \Big(\prod_{t=1}^{N}(1+r_t)\Big)^{P/N} - 1", "CAGR = (Π(1 + r_t))^(P/N) − 1",
   "The constant yearly rate that turns the starting value into the ending value -- the growth you actually experienced.",
   "Use CAGR to compare realised performance; use μ for risk/return maths. Over N periods with P per year.")
_e("ann_vol", "Annualised volatility", "σ / Ann. vol", "Inputs & data",
   r"\sigma = s(r)\sqrt{P}, \qquad s(r)=\sqrt{\tfrac{1}{N-1}\textstyle\sum_t (r_t-\bar r)^2}",
   "σ = STDEV.S(returns) × √P",
   "How widely returns swing around their average, scaled to a year. The basic measure of risk.",
   "Rough guide: cash ≈ 0%, bonds 5–8%, global equity index 14–18%, single stocks 25–60%, crypto 60–100%. "
   "About two years in three should land within μ ± σ if returns were normal.")
_e("cov", "Covariance matrix", "Σ", "Inputs & data",
   r"\Sigma_{ij} = P\cdot\tfrac{1}{N-1}\sum_t (r_{i,t}-\bar r_i)(r_{j,t}-\bar r_j) = \rho_{ij}\,\sigma_i\,\sigma_j",
   "Σij = COVARIANCE.S(ri, rj) × P = ρij σi σj",
   "The table of how every pair of holdings moves together (diagonal = each holding's variance σ²). It is the engine "
   "behind portfolio volatility, risk contribution, VaR and the optimiser.",
   "Each pair uses its longest overlapping history; tiny negative eigenvalues caused by uneven histories are clipped "
   "so Σ is positive semi-definite (PSD), i.e. no portfolio can have negative variance.")
_e("rf", "Risk-free rate", "r_f / Rf", "Inputs & data",
   r"r_f^{\text{period}} = (1+r_f)^{1/P} - 1", "rf per period = (1 + rf)^(1/P) − 1",
   "The return on a riskless 3-month Treasury bill in the base currency (SA T-bill for ZAR, US T-bill for USD). "
   "Set in the sidebar. CASH holdings earn this rate with zero volatility.",
   "Every 'excess return' (Sharpe, Sortino, Treynor, Jensen's α) is measured above r_f.")
_e("fx", "FX conversion", "FX", "Inputs & data",
   r"P^{\text{base}}_t = P^{\text{local}}_t \times X^{\text{local}\rightarrow\text{base}}_t",
   "base price = local price × FX rate (e.g. USDZAR=X)",
   "Every price (and benchmark) is converted to the base currency before returns are computed.",
   "With ZAR base, a US share's risk includes the rand/dollar move; a weakening rand adds to its ZAR return. "
   "LOCAL base ignores FX entirely.")
_e("data_clean", "Price cleaning (cents/rands glitches)", "", "Inputs & data",
   r"|\log_{10}(P_t/P_{t-1})| > 1.5 \Rightarrow P_{s\ge t} \leftarrow P_s / 100^{k}",
   "jump of ~100× → rescale the rest of the series",
   "Yahoo quotes JSE shares in cents but sometimes switches to rands for a few days, creating fake 100× jumps (the cause "
   "of the 7,094% STX40 'volatility' in the old report). Such jumps and one-bar spikes that immediately reverse are removed.",
   "Every correction is listed under 'Data notes' on the page.")

# ---------------------------------------------------------------- Portfolio risk
_e("port_vol", "Portfolio volatility", "σp", "Portfolio risk",
   r"\sigma_p = \sqrt{\mathbf w^\top \Sigma\, \mathbf w} = \sqrt{\textstyle\sum_i\sum_j w_i w_j \Sigma_{ij}}",
   "σp = √(wᵀΣw)  (Excel: =SQRT(MMULT(MMULT(TRANSPOSE(w),Σ),w)))",
   "Ex-ante (forward-looking) volatility of today's weights, using historical covariances.",
   "Lower than the weighted average of holdings' volatilities whenever correlations are below 1 -- that gap is "
   "diversification.")
_e("weight", "Portfolio weight", "w / weight", "Portfolio risk",
   r"w_i = \frac{V_i}{\sum_j V_j}", "wᵢ = value of holding i / total portfolio value",
   "The share of the portfolio's value in each holding (cash included).",
   "Weights always sum to 100%. Compare with % risk to spot concentrations.")
_e("port_var", "Portfolio variance", "σp²", "Portfolio risk",
   r"\sigma_p^2 = \mathbf w^\top \Sigma\, \mathbf w", "σp² = wᵀΣw",
   "Volatility squared. Used internally; volatility is easier to read because it is in % per year.", "")
_e("exp_return", "Expected portfolio return", "μp", "Portfolio risk",
   r"\mu_p = \mathbf w^\top \boldsymbol\mu = \textstyle\sum_i w_i \mu_i", "μp = Σ wᵢ μᵢ",
   "Weighted average of holdings' historical annualised mean returns.",
   "Backward-looking: recent winners dominate it. Treat as a description of the lookback, not a forecast.")
_e("realised_vol", "Realised volatility", "", "Portfolio risk",
   r"\sigma^{\text{real}}_p = s(r_p)\sqrt{P}", "σ_real = STDEV.S(portfolio return series) × √P",
   "Volatility of the back-tested portfolio return series (today's weights held through the lookback).",
   "Usually close to σp; differs when histories are uneven or weights of not-yet-listed assets were re-spread.")
_e("mctr", "Marginal contribution to risk", "MCTR", "Portfolio risk",
   r"\text{MCTR}_i = \frac{\partial \sigma_p}{\partial w_i} = \frac{(\Sigma\mathbf w)_i}{\sigma_p}",
   "MCTRᵢ = (Σw)ᵢ / σp",
   "How much portfolio volatility would rise for a small increase in holding i's weight (per unit of weight).",
   "A holding with MCTR above σp raises total risk when you add to it; below σp (or negative) it diversifies.")
_e("ctr", "Contribution to risk", "CTR", "Portfolio risk",
   r"\text{CTR}_i = w_i \times \text{MCTR}_i, \qquad \textstyle\sum_i \text{CTR}_i = \sigma_p",
   "CTRᵢ = wᵢ × MCTRᵢ  (all CTRs add up to σp)",
   "The part of total portfolio volatility that holding i is responsible for, in volatility points.",
   "Example: σp = 16% and CTR = 4% means this holding accounts for 4 of the 16 points of risk (25%). A negative CTR is a hedge.")
_e("pct_risk", "Percentage contribution to risk", "% risk", "Portfolio risk",
   r"\%\text{Risk}_i = \frac{\text{CTR}_i}{\sigma_p} = \frac{w_i(\Sigma\mathbf w)_i}{\mathbf w^\top\Sigma\mathbf w}",
   "% riskᵢ = CTRᵢ / σp  (sums to 100%)",
   "The share of total portfolio risk coming from each holding.",
   "Compare with its weight: 10% of capital but 25% of risk = a risk concentration.")
_e("risk_weight", "Risk-to-weight ratio", "risk ÷ weight", "Portfolio risk",
   r"\frac{\%\text{Risk}_i}{w_i} = \frac{\text{MCTR}_i}{\sigma_p}", "% riskᵢ / wᵢ",
   "How much risk a holding brings per unit of capital.",
   ">1 = contributes more risk than capital (volatile and/or correlated with the rest); <1 = a diversifier.")
_e("top5", "Top-5 share of risk", "", "Portfolio risk",
   r"\textstyle\sum_{i \in \text{top 5}} \%\text{Risk}_i", "sum of the five largest % risk",
   "How concentrated risk is in the five riskiest holdings.", "Above ~60% means a few names drive almost all outcomes.")
_e("div_ratio", "Diversification ratio", "DR", "Portfolio risk",
   r"\text{DR} = \frac{\sum_i w_i\sigma_i}{\sigma_p}", "DR = Σ wᵢσᵢ / σp",
   "Weighted average volatility of the holdings divided by the portfolio's actual volatility.",
   "1.0 = no diversification (everything perfectly correlated). 1.5 means correlations cut risk by a third versus "
   "holding the pieces in isolation. Higher is better.")
_e("eff_n", "Effective number of holdings", "Eff. N", "Portfolio risk",
   r"N_{\text{eff}} = \frac{1}{\sum_i w_i^2}", "Eff. N = 1 / Σ wᵢ²",
   "How many equally-weighted positions your weights are equivalent to (inverse Herfindahl index).",
   "70 holdings but Eff. N = 9 means a handful of large positions dominate.")
_e("corr", "Correlation", "ρ", "Portfolio risk",
   r"\rho_{ij} = \frac{\Sigma_{ij}}{\sigma_i\sigma_j}", "ρ = CORREL(ri, rj)",
   "How consistently two return series move together, from −1 (opposite) through 0 (unrelated) to +1 (in lock-step).",
   "Below ~0.3 = good diversifier; above ~0.7 = adds little diversification. Correlations tend to rise in crises.")
_e("avg_corr_equal", "Average correlation (equal-weighted)", "Avg ρ (equal)", "Portfolio risk",
   r"\bar\rho = \frac{2}{n(n-1)}\sum_{i<j}\rho_{ij}", "average of all pairwise ρ (ignores weights)",
   "The plain average of every pair's correlation -- the 'Portfolio Correlation (Equal Weights)' in your TFSA sheet.",
   "Indicative only: it treats a 0.1% position the same as a 20% position. Correlation is time-independent, so not annualised.")
_e("avg_corr_weighted", "Average correlation (weight-implied)", "Avg ρ (weighted)", "Portfolio risk",
   r"\bar\rho_w = \frac{\sigma_p^2 - \sum_i w_i^2\sigma_i^2}{(\sum_i w_i\sigma_i)^2 - \sum_i w_i^2\sigma_i^2}",
   "ρ̄w = (σp² − Σwᵢ²σᵢ²) / ((Σwᵢσᵢ)² − Σwᵢ²σᵢ²)",
   "The single correlation that, applied to every pair, would reproduce your actual portfolio volatility given today's weights.",
   "The one that matters for your real mix; lower = more diversification benefit.")

# ---------------------------------------------------------------- Risk-adjusted return
_e("sharpe", "Sharpe ratio", "Sharpe", "Risk-adjusted return",
   r"\text{Sharpe} = \frac{\mu_p - r_f}{\sigma_p}", "Sharpe = (μp − rf) / σp",
   "Excess return earned per unit of total risk.",
   "<0 worse than cash; 0–0.5 weak; 0.5–1 decent; >1 strong (over a long period). Penalises upside and downside "
   "volatility equally.")
_e("sortino", "Sortino ratio", "Sortino", "Risk-adjusted return",
   r"\text{Sortino} = \frac{\mu_p - r_f}{\sigma_D}", "Sortino = (μp − rf) / downside deviation",
   "Like Sharpe, but only counts 'bad' volatility -- returns below the risk-free hurdle.",
   "Higher is better; Sortino > Sharpe means losses are smaller/rarer than gains (positive skew).")
_e("downside_dev", "Downside deviation", "σ_D", "Risk-adjusted return",
   r"\sigma_D = \sqrt{P}\,\sqrt{\tfrac{1}{N}\textstyle\sum_t \min(r_t - r_f/P,\,0)^2}",
   "σD = √P × √(mean of min(r − rf per period, 0)²)",
   "Volatility measured only from returns that fall short of the risk-free rate.", "Lower is better.")
_e("treynor", "Treynor ratio", "Treynor", "Risk-adjusted return",
   r"\text{Treynor} = \frac{\mu_p - r_f}{\beta_p}", "Treynor = (μp − rf) / βp",
   "Excess return per unit of market (systematic) risk instead of total risk.",
   "Useful when the portfolio is one part of a larger, already-diversified wealth pot. Compare only across "
   "portfolios measured against the same benchmark; meaningless when β is near zero.")
_e("calmar", "Calmar ratio", "Calmar", "Risk-adjusted return",
   r"\text{Calmar} = \frac{\text{CAGR}}{|\text{MDD}|}", "Calmar = CAGR / |maximum drawdown|",
   "Compound growth earned per unit of worst peak-to-trough loss.",
   ">1 = each year's growth exceeds the worst fall; <0.5 = deep drawdowns relative to growth. Sensitive to the lookback.")
_e("jensen", "Jensen's alpha", "α (Jensen)", "Risk-adjusted return",
   r"\alpha_J = \mu_p - \big[r_f + \beta_p(\mu_m - r_f)\big]", "α = μp − [rf + β(μm − rf)]",
   "Return above what the CAPM says you should have earned for the market risk (β) taken.",
   "Positive = outperformed after adjusting for beta. Uses the regression β of the portfolio series.")
_e("tracking_error", "Tracking error", "TE", "Risk-adjusted return",
   r"\text{TE} = s(r_p - r_m)\sqrt{P}", "TE = STDEV.S(rp − rm) × √P",
   "Volatility of the difference between your returns and the benchmark's -- 'active risk'.",
   "Index fund ≈ 0–1%; active fund 3–8%; a concentrated stock portfolio can exceed 20%.")
_e("info_ratio", "Information ratio", "IR", "Risk-adjusted return",
   r"\text{IR} = \frac{\mu_p - \mu_m}{\text{TE}}", "IR = (μp − μm) / TE",
   "Excess return over the benchmark per unit of active risk.",
   ">0.5 is good and >1 exceptional, sustained over years.")
_e("r2", "R-squared", "R²", "Risk-adjusted return",
   r"R^2 = \rho_{p,m}^2", "R² = ρ(portfolio, benchmark)²",
   "Share of the portfolio's return variance explained by the benchmark.",
   "R² = 0.15 means 85% of your ups and downs come from things other than that benchmark; beta and alpha are less "
   "reliable when R² is low.")
_e("capture", "Up / down capture", "Up / Down capture", "Risk-adjusted return",
   r"\text{Up} = \frac{\bar r_p\,|\,r_m>0}{\bar r_m\,|\,r_m>0}, \quad \text{Down} = \frac{\bar r_p\,|\,r_m<0}{\bar r_m\,|\,r_m<0}",
   "Up = avg rp in up periods / avg rm in up periods (Down likewise)",
   "How much of the benchmark's average gain (up) and loss (down) the portfolio captured.",
   "Up 0.9 / Down 0.6 = keeps 90% of rallies but only 60% of sell-offs (good). Down > 1 = falls more than the market.")
_e("mdd", "Maximum drawdown", "MDD / Max DD", "Risk-adjusted return",
   r"W_t=\prod_{s\le t}(1+r_s),\ \ \text{DD}_t=\frac{W_t}{\max_{s\le t}W_s}-1,\ \ \text{MDD}=\min_t \text{DD}_t",
   "MDD = worst (value / running peak − 1)",
   "The largest peak-to-trough fall of the constant-weight back-test over the lookback.",
   "Shows the pain you would have sat through. A −30% drawdown needs +43% to recover.")
_e("skew", "Skewness", "Skew", "Risk-adjusted return",
   r"S = \frac{\tfrac1N\sum (r_t-\bar r)^3}{s^3}", "S = mean((r − r̄)³) / s³",
   "Asymmetry of the return distribution.",
   "Negative = occasional large losses (left tail); positive = occasional large gains. Equity portfolios are usually slightly negative.")
_e("kurtosis", "Excess kurtosis", "Excess kurt.", "Risk-adjusted return",
   r"K = \frac{\tfrac1N\sum (r_t-\bar r)^4}{s^4} - 3", "K = mean((r − r̄)⁴) / s⁴ − 3",
   "How fat the tails are compared with a normal distribution (normal = 0).",
   ">0 = extreme moves happen more often than normal-distribution maths (parametric VaR) assumes.")

# ---------------------------------------------------------------- Market sensitivity
_e("beta", "Beta", "β", "Market sensitivity",
   r"\beta_i = \frac{\operatorname{Cov}(r_i, r_m)}{\operatorname{Var}(r_m)}", "βᵢ = COVARIANCE.S(ri, rm) / VAR.S(rm)",
   "How much a holding moves for a 1% move in the benchmark (measured in the base currency).",
   "β = 1 moves with the market; 1.5 amplifies it by half; 0.5 dampens it; negative moves against it. A USD stock's "
   "β to the S&P 500 in ZAR includes the rand, so it can differ from the β quoted on US websites.")
_e("beta_weighted", "Portfolio beta (weighted)", "β (Σwβ)", "Market sensitivity",
   r"\beta_p = \textstyle\sum_i w_i\beta_i", "βp = Σ wᵢ βᵢ",
   "Weighted average of each holding's beta -- the headline beta (as in the PORT_BETA sheet).",
   "Uses each holding's full history, so it reflects today's mix even if some holdings are recent.")
_e("beta_regression", "Portfolio beta (regression)", "β (regression)", "Market sensitivity",
   r"\beta_p^{\text{reg}} = \frac{\operatorname{Cov}(r_p, r_m)}{\operatorname{Var}(r_m)}", "β = slope of portfolio returns on benchmark returns",
   "Beta estimated directly from the back-tested portfolio return series.",
   "Should be close to Σwβ; a large gap means holdings' histories differ a lot in length.")
_e("rolling", "Rolling statistic", "Rolling", "Market sensitivity",
   r"\text{stat}_t = f\big(r_{t-n+1},\dots,r_t\big)", "the statistic recomputed over the last n periods at every date",
   "Volatility, beta or correlation recomputed over a moving window, to show how it changes through time.",
   "Short windows react fast but are noisy; long windows are smooth but slow.")
_e("beta_hedge", "Beta hedge notional", "", "Market sensitivity",
   r"H = \frac{(\beta_p - \beta^*)\,V}{\beta_H}", "H = (βp − β target) × portfolio value / β of hedge",
   "Amount to short (positive) or buy (negative) in a hedge instrument (e.g. a Top 40 future) to move the portfolio "
   "beta to a target.", "Hedges market risk only; stock-specific and FX risk remain.")
_e("factor_loading", "Factor loading", "b", "Market sensitivity",
   r"r_{i,t} = \alpha_i + \textstyle\sum_k b_{ik} f_{k,t} + \varepsilon_{i,t}", "OLS slope of the holding's return on each factor",
   "Sensitivity of a holding to each factor (S&P 500, JSE Top 40, USD/ZAR) when they are considered together.",
   "Unlike single betas, loadings separate overlapping effects (e.g. the rand vs the S&P).")

# ---------------------------------------------------------------- Value at Risk
_e("var", "Value at Risk", "VaR", "Value at Risk",
   r"\Pr\big(\text{loss over } h \text{ days} > \text{VaR}_{c,h}\big) = 1 - c", "P(loss > VaR) = 1 − c",
   "The loss that should not be exceeded over h trading days with confidence c.",
   "95% 10-day VaR of 5% (R6.3k): on 19 out of 20 ten-day periods you'd lose less than 5%; on the 20th you lose "
   "more -- VaR does not say how much more (see CVaR).")
_e("var_param", "Parametric VaR", "VaR (param.)", "Value at Risk",
   r"\text{VaR}_{c,h} = z_c\,\sigma_p\sqrt{h/252} - \mu_p\,h/252", "VaR = z_c × σp × √(h/252) − μp × h/252",
   "VaR assuming returns are normally distributed (variance–covariance method).",
   "Fast and smooth but understates risk when returns have fat tails (excess kurtosis > 0) or negative skew.")
_e("var_hist", "Historical VaR", "VaR (hist.)", "Value at Risk",
   r"\text{VaR}_{c,h} = -\,Q_{1-c}\big(R^{(h)}_p\big), \quad R^{(h)}_{p,t} = \prod_{k=0}^{h-1}(1+r_{p,t-k}) - 1",
   "VaR = −(1 − c) percentile of actual overlapping h-period portfolio returns",
   "VaR read straight from the portfolio's actual past returns over h-day windows -- no distribution assumed.",
   "Captures fat tails that occurred in the lookback, but cannot imagine a crisis worse than the sample. If h is shorter "
   "than one period (10 days on monthly data) the one-period percentile is scaled by √h.")
_e("cvar", "Conditional VaR / Expected Shortfall", "CVaR / ES", "Value at Risk",
   r"\text{ES}_c = -\,\mathbb E\big[R_p \mid R_p \le -\text{VaR}_c\big], \quad \text{ES}^{\text{normal}} = \sigma_h\frac{\varphi(z_c)}{1-c} - \mu_h",
   "ES = average loss in the worst (1 − c) of outcomes",
   "The average loss on the bad days that breach VaR.", "Always ≥ VaR. Regulators prefer it because it looks into the tail.")
_e("var_cf", "Cornish-Fisher (modified) VaR", "CF VaR", "Value at Risk",
   r"z_{cf} = z + \tfrac{(z^2-1)S}{6} + \tfrac{(z^3-3z)K}{24} - \tfrac{(2z^3-5z)S^2}{36}, \quad \text{VaR} = -(\bar r\,h + z_{cf}\,s\sqrt h)",
   "normal quantile z adjusted for skew S and excess kurtosis K",
   "Parametric VaR corrected for the portfolio's actual skew and fat tails.",
   "If CF VaR is well above parametric VaR, the normal assumption is understating your tail risk.")
_e("var_mc", "Monte Carlo VaR", "MC VaR", "Value at Risk",
   r"\mathbf r^{(k)} \sim \mathcal N\!\big(\boldsymbol\mu\tfrac{h}{252},\ \Sigma\tfrac{h}{252}\big),\ R^{(k)}_p = \mathbf w^\top \mathbf r^{(k)},\ \text{VaR} = -Q_{1-c}(R^{(k)}_p)",
   "simulate 20,000 correlated h-day scenarios; VaR = (1 − c) percentile of simulated portfolio returns",
   "VaR from thousands of simulated correlated scenarios (via the Cholesky factor of Σ).",
   "Matches parametric VaR when returns are normal; its value is in the full simulated distribution chart.")
_e("var_money", "VaR in money", "R at risk", "Value at Risk",
   r"\text{VaR}_{\text{R}} = \text{VaR}_{\%} \times V", "money VaR = VaR % × portfolio value",
   "The VaR percentage applied to the current portfolio value in the base currency.", "")
_e("var_backtest", "VaR back-test (breach rate)", "", "Value at Risk",
   r"\text{breach rate} = \frac{\#\{t: r_{p,t} < -\text{VaR}^{(1)}\}}{N}", "share of periods with a loss bigger than one-period VaR",
   "How often actual losses exceeded the one-period parametric VaR.",
   "Should be close to 1 − c (5% for 95%). Much higher = the model understates risk.")
_e("horizon", "VaR horizon conversion", "h", "Value at Risk",
   r"h_{\text{periods}} = h_{\text{days}} \times \frac{P}{252}", "periods = trading days × P / 252",
   "Converts the trading-day horizon to periods of the chosen frequency (10 days = 2 weeks on weekly data).", "")

# ---------------------------------------------------------------- Construction & scenarios
_e("w_ew", "Equal weight", "EW", "Construction & scenarios", r"w_i = \tfrac1n", "wᵢ = 1/n",
   "Every holding gets the same weight.", "Simple and robust, but ignores risk differences.")
_e("w_iv", "Inverse volatility", "IV", "Construction & scenarios", r"w_i \propto \tfrac{1}{\sigma_i}", "wᵢ ∝ 1/σᵢ",
   "Less volatile holdings get more weight ('naive risk parity').", "Ignores correlations.")
_e("w_ib", "Inverse beta (beta parity)", "IB", "Construction & scenarios", r"w_i \propto \tfrac{1}{\beta_i}", "wᵢ ∝ 1/βᵢ",
   "Lower-beta holdings get more weight -- the 'beta parity' column of the PORT_BETA sheet.",
   "Holdings with β ≤ 0.05 are excluded to avoid huge weights.")
_e("w_erc", "Equal risk contribution", "ERC", "Construction & scenarios",
   r"\text{CTR}_i = \tfrac{\sigma_p}{n}\ \ \forall i", "every holding contributes the same CTR",
   "Weights chosen so each holding contributes the same amount of risk (true risk parity, uses correlations).",
   "Solved numerically (minimise Σ(CTRᵢ − σp/n)²).")
_e("w_mv", "Minimum variance", "MV", "Construction & scenarios",
   r"\mathbf w^{MV} = \arg\min_{\mathbf w}\ \mathbf w^\top\Sigma\mathbf w \ \ \text{s.t. } \textstyle\sum w_i = 1,\ 0\le w_i\le w_{\max}",
   "the long-only weights with the lowest possible σp",
   "The least volatile long-only mix of the chosen holdings.", "Depends only on Σ, so it is stable; often concentrates in low-vol assets.")
_e("w_ms", "Maximum Sharpe (tangency)", "MS", "Construction & scenarios",
   r"\mathbf w^{MS} = \arg\max_{\mathbf w}\ \frac{\mathbf w^\top\boldsymbol\mu - r_f}{\sqrt{\mathbf w^\top\Sigma\mathbf w}}",
   "the long-only weights with the highest Sharpe ratio",
   "The mix with the best historical return per unit of risk.",
   "Very sensitive to historical means -- treat it as a sensitivity, not a recommendation.")
_e("frontier", "Efficient frontier", "", "Construction & scenarios",
   r"\min_{\mathbf w}\ \mathbf w^\top\Sigma\mathbf w \ \ \text{s.t. } \mathbf w^\top\boldsymbol\mu = \mu^*",
   "for each target return, the lowest-volatility portfolio",
   "The curve of portfolios with the lowest risk for each level of expected return.",
   "Portfolios below/right of the curve take more risk than necessary for their return (historically).")
_e("target_vol", "Target-volatility scaling", "", "Construction & scenarios",
   r"k = \min\!\Big(1, \tfrac{\sigma^*}{\sigma_p}\Big),\quad \mathbf w' = k\,\mathbf w,\quad \text{cash} = 1-k",
   "scale risky weights by σ target / σp, rest in cash (no leverage)",
   "Blends the portfolio with cash to reach a chosen volatility.", "")
_e("max_weight", "Maximum weight constraint", "Max weight", "Construction & scenarios",
   r"0 \le w_i \le w_{\max}", "0 ≤ wᵢ ≤ max weight",
   "Upper limit per holding in the optimiser, to stop it concentrating.", "")
_e("stress", "Historical stress test", "", "Construction & scenarios",
   r"R^{\text{stress}}_p = \frac{\sum_{i\in C} w_i R_i}{\sum_{i\in C} w_i},\quad R_i = \frac{P_{i,\text{end}}X_{\text{end}}}{P_{i,\text{start}}X_{\text{start}}} - 1",
   "today's weights × what each holding actually did in the window",
   "Replays a past crisis on today's weights. Holdings that did not exist use β × benchmark move; any still without "
   "data are assumed to behave like the covered set C.",
   "'Weight covered' shows how much of the portfolio had real data -- low coverage means a rough estimate.")
_e("factor_shock", "Factor shock", "", "Construction & scenarios",
   r"\hat R_p = \textstyle\sum_i w_i \sum_k b_{ik}\,\Delta f_k", "estimated return = Σ wᵢ × Σ (loading × factor move)",
   "A hypothetical move in the S&P 500, JSE Top 40 and USD/ZAR pushed through each holding's factor loadings.",
   "Linear: ignores the fact that correlations jump in a crash.")
_e("monte_carlo", "Monte Carlo projection", "", "Construction & scenarios",
   r"V_{t+1} = V_t(1+\tilde r_{t+1}) + C,\quad \tilde r \sim \text{bootstrap}\{r_p\}\ \text{or}\ \mathcal N(\mu_p/P,\ \sigma_p^2/P)",
   "simulate thousands of future paths; bootstrap = resample past returns",
   "Thousands of possible future value paths, with optional regular contributions C.",
   "The fan shows the 5th–95th and 25th–75th percentiles; P(loss) is the share of paths ending below the capital invested.")
_e("marginal_impact", "Marginal impact of a new position", "Δ", "Construction & scenarios",
   r"\mathbf w' = (1-a)\,\mathbf w + a\,\mathbf e_c,\qquad \Delta X = X(\mathbf w') - X(\mathbf w)",
   "add a% of candidate c, funded pro-rata; Δ = metric after − metric before",
   "What adding a position of size a would do to volatility, VaR, beta and Sharpe.",
   "Negative Δ vol / Δ VaR = the candidate diversifies your portfolio.")
_e("turnover", "Turnover", "", "Construction & scenarios",
   r"\text{Turnover} = \tfrac12\textstyle\sum_i |w^{\text{target}}_i - w^{\text{current}}_i|", "½ × Σ |Δ weight|",
   "The share of the portfolio that has to be traded to reach the target.", "Higher turnover = more costs and possible tax.")

# ---------------------------------------------------------------- Single-instrument stats
_e("dor_returns", "Return series (C-C, H-L, O-C, C-O)", "C-C / H-L / O-C / C-O", "Single-instrument stats",
   r"\text{C-C}=\tfrac{C_t}{C_{t-1}}-1,\ \text{H-L}=\tfrac{H_t-L_t}{L_t},\ \text{O-C}=\tfrac{C_t-O_t}{O_t},\ \text{C-O}=\tfrac{O_t-C_{t-1}}{C_{t-1}}",
   "Close-to-Close, High-to-Low range, Open-to-Close (intraday), Close-to-Open (overnight gap)",
   "Four ways of measuring a bar's move, as in DoR_Template.xlsx.",
   "C-C is the normal return; H-L is the range traded; O-C the intraday move; C-O the overnight gap.")
_e("std_error", "Standard error of the mean", "SE", "Single-instrument stats",
   r"\text{SE} = s/\sqrt N", "SE = std dev / √N",
   "Uncertainty of the average return estimate.", "If the mean is within ±2 SE of zero, it isn't statistically different from zero.")
_e("percentile", "Percentile", "P5, P95 ...", "Single-instrument stats",
   r"Q_p = \text{value below which } p\% \text{ of returns fall}", "Excel: PERCENTILE.INC(returns, p)",
   "The return level that p% of historical periods fell below.", "P5 is the one-period historical VaR at 95% (with a minus sign).")
_e("sigma_bands", "Actual vs normal σ bands", "±kσ", "Single-instrument stats",
   r"\Pr(|r-\bar r| \le k s):\ \ \text{normal} = 68.3\%,\ 95.4\%,\ 99.7\% \text{ for } k=1,2,3",
   "share of returns within mean ± 1/2/3 std devs vs the normal-distribution share",
   "Tests whether returns behave like a normal distribution.", "More inside ±1σ and fewer inside ±3σ than normal = fat tails.")
_e("tr", "True Range %", "TR%", "Single-instrument stats",
   r"\text{TR\%}_t = \frac{\max(H_t-L_t,\ |H_t-C_{t-1}|,\ |C_{t-1}-L_t|)}{O_t}", "TR% = MAX(H−L, |H−prev C|, |prev C−L|) / Open",
   "The full price range of a bar, including any gap from the previous close, as % of the open.", "")
_e("atr", "Average True Range %", "ATR%", "Single-instrument stats",
   r"\text{ATR\%}_n = \tfrac1n\textstyle\sum_{t} \text{TR\%}_t", "ATR% = average TR% over the last n bars",
   "Typical bar-to-bar range over a horizon -- a volatility measure used for stops and position sizing.",
   "An ATR% of 2% (daily) means a typical day spans about 2% from low to high.")
_e("vol_cone", "Volatility cone", "", "Single-instrument stats",
   r"\{\min,\ Q_{25},\ \text{median},\ Q_{75},\ \max\}\ \text{of } \sigma^{(n)}_t \text{ for each window } n",
   "distribution of rolling volatility for each window length",
   "Shows where current volatility sits relative to its own history for short and long windows.",
   "Current near the top of the cone = unusually volatile now; near the bottom = unusually calm.")
_e("vol_pct", "Percentile of current volatility", "", "Single-instrument stats",
   r"\Pr\big(\sigma^{(n)}_s \le \sigma^{(n)}_{\text{now}}\big)", "share of history with rolling vol ≤ today's",
   "How today's rolling volatility ranks against its own past.", "90% = higher than 90% of the time.")
_e("range52", "52-week range position", "52w range pos.", "Single-instrument stats",
   r"\frac{P_{\text{now}} - \min_{52w}P}{\max_{52w}P - \min_{52w}P}", "(price − 52w low) / (52w high − 52w low)",
   "Where the price sits within its last-year range.", "0% = at the 52-week low, 100% = at the high.")
_e("period_returns", "Period returns", "1D, MTD, YTD, 1Y", "Single-instrument stats",
   r"R = \frac{P_{\text{now}}}{P_{\text{start}}} - 1", "price now / price at start − 1",
   "Price change over the last day, month-to-date, year-to-date and one year (local currency).", "")
_e("obs", "Observations / since", "obs", "Single-instrument stats",
   r"N", "number of return periods with data",
   "How many periods of data the statistics use and when the history starts.",
   "Short histories (e.g. recent listings) make every statistic less reliable.")

GROUPS = ["Inputs & data", "Portfolio risk", "Risk-adjusted return", "Market sensitivity", "Value at Risk",
          "Construction & scenarios", "Single-instrument stats"]

# Column / label -> glossary key, used to attach hover help to table headers.
COLUMN_HELP = {
    "weight": "weight", "current weight": "weight", "target weight": "weight", "MCTR": "mctr", "CTR": "ctr", "% risk": "pct_risk", "pct_risk": "pct_risk",
    "% of port. risk": "pct_risk", "% of total risk": "pct_risk", "ann. vol": "ann_vol", "ann_vol": "ann_vol",
    "ann. return": "ann_return", "ann_return": "ann_return", "cagr": "cagr", "CAGR": "cagr",
    "sharpe": "sharpe", "Sharpe": "sharpe", "sortino": "sortino", "Sortino": "sortino",
    "max_dd": "mdd", "max DD": "mdd", "Max DD": "mdd", "var_param": "var_param", "var_hist": "var_hist",
    "VaR (param)": "var_param", "VaR hist": "var_hist", "CVaR / ES": "cvar", "VaR": "var", "obs": "obs", "since": "obs",
    "skew": "skew", "excess kurt.": "kurtosis", "corr to portfolio": "corr", "ρ": "corr",
    "stand-alone vol": "ann_vol", "exp return": "exp_return", "risk ÷ weight": "risk_weight",
    "Beta (Σwβ)": "beta_weighted", "Beta (regression)": "beta_regression", "Correlation": "corr", "R²": "r2",
    "Tracking error": "tracking_error", "Info ratio": "info_ratio", "Jensen's α": "jensen", "Treynor": "treynor",
    "Up capture": "capture", "Down capture": "capture", "Bench vol": "ann_vol", "Bench return": "ann_return",
    "beta": "beta", "Ann. return": "ann_return", "Ann. vol": "ann_vol", "Holdings": "eff_n", "weighted beta (w·β)": "beta_weighted", "52w range pos.": "range52",
    "1D": "period_returns", "MTD": "period_returns", "YTD": "period_returns", "1Y": "period_returns",
    "Min variance": "w_mv", "Max Sharpe": "w_ms", "Equal risk contribution": "w_erc", "Inverse volatility": "w_iv",
    "Equal weight": "w_ew", "Δ weight": "turnover", "contribution": "stress", "est. return": "factor_shock",
    "R²_factor": "factor_loading", "alpha": "jensen", "Avg True Range %": "atr", "percentile of current": "vol_pct",
}


def lookup(label: str):
    """Glossary entry for a column/metric label (exact, then prefix rules like 'β S&P 500', 'Δ vol (+5%)')."""
    if label in COLUMN_HELP:
        return G[COLUMN_HELP[label]]
    l = str(label)
    if "VaR" in l and "CVaR" not in l:
        if "hist" in l:
            return G["var_hist"]
        if "param" in l:
            return G["var_param"]
        if "money" in l:
            return G["var_money"]
    rules = [("beta_", "beta"), ("β ", "beta"), ("Beta ", "beta"), ("corr_", "corr"), ("Correlation vs", "corr"), ("ρ ", "corr"), ("CVaR", "cvar"),
             ("Δ", "marginal_impact"), ("Tracking error", "tracking_error"), ("VaR", "var"), ("CVaR", "cvar"),
             ("Avg correlation", "avg_corr_weighted"), ("Portfolio correlation", "avg_corr_weighted"),
             ("Diversification", "div_ratio"), ("Effective N", "eff_n"), ("weight covered", "stress")]
    for pre, key in rules:
        if l.startswith(pre):
            return G[key]
    return None


def tooltip(key_or_label: str) -> str:
    """Plain-text hover help: what it is, formula, how to read it."""
    e = G.get(key_or_label) or lookup(key_or_label)
    if not e:
        return ""
    head = f"{e['name']}" + (f" ({e['abbr']})" if e["abbr"] else "")
    parts = [f"**{head}** — {e['meaning']}"]
    if e["text"]:
        parts.append(f"Formula: {e['text']}")
    if e["read"]:
        parts.append(f"How to read: {e['read']}")
    return "\n\n".join(parts)
