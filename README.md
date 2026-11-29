# QMIM-Project
# Do Position Limits Improve Minimum-Variance Portfolios?

**Quantitative Methods in Investment Management (QMIM)**  
Columbia University | Fall 2026  
Team Prussian Blue

**Team Members:** Oliver Zhang, Xiyuan (Bella) Zhu, Griffin Carey, Eva Chen, Ian Chen

**Project Status:** Work in Progress

---

## 1. Project Overview

This project investigates whether imposing a 10% individual-company position limit improves the out-of-sample risk characteristics, diversification, and risk-adjusted performance of a fully invested, long-only U.S. equity minimum-variance portfolio.

Minimum-variance optimization relies on estimated asset covariances. Estimation errors may lead to excessive portfolio concentration, unstable allocations, and suboptimal out-of-sample performance.

A position limit may serve as a practical form of portfolio regularization by restricting extreme allocations. However, it may also prevent the optimizer from allocating sufficient capital to genuinely low-risk assets.

Our objective is to evaluate this trade-off through portfolio optimization, historical backtesting, quantitative risk analysis, and robustness testing.

## 2. Research Questions

The project addresses three primary research questions:

1. **Concentration Risk:** Does imposing a position limit reduce capital concentration and portfolio risk concentration?

2. **Covariance Estimation Risk:** Does imposing a position limit reduce portfolio sensitivity to covariance estimation errors and improve out-of-sample risk performance?

3. **Risk Redistribution:** Does imposing a position limit reduce overall portfolio risk or redistribute risk toward other companies, sectors, and systematic factors?

The primary evaluation metric is **out-of-sample annualized realized volatility**, consistent with the minimum-variance investment mandate.

Secondary objectives include evaluating risk-adjusted returns, downside protection, transaction costs, and implementation feasibility.

## 3. Data

### Data Source

Historical U.S. equity data are obtained from the Center for Research in Security Prices (CRSP) through Wharton Research Data Services (WRDS).

### Dataset Overview

| Characteristic | Description |
|---|---|
| Sample Period | January 4, 2010 – December 31, 2025 |
| Data Frequency | Daily |
| Initial Investment Universe | Top 100 U.S. companies by market capitalization in January 2010 |
| Unique Companies | 100 |
| Unique Securities | 104 |
| Trading Days | 4,024 |
| Return Matrix Dimensions | 4,024 × 100 |
| Company Identifier | PERMCO |
| Security Identifier | PERMNO |
| Return Convention | Total returns, including distributions |

### Data Preparation

- Construct the initial investment universe using historical market capitalization rather than current market capitalization.
- Aggregate multiple share classes at the company level using previous-day market capitalization weights.
- Retain historical returns of delisted companies.
- Preserve post-delisting missing observations as `NaN` rather than replacing them with zero.
- Use permanent company identifiers instead of ticker symbols.
- Maintain historical price, volume, market capitalization, industry classification, and delisting information for subsequent risk and implementation analysis.

**Universe Design Note:** The current dataset uses a fixed initial universe selected in January 2010, rather than the annual reconstitution approach described in the earlier research proposal. Portfolio eligibility must be determined using information available at each rebalancing date.

## 4. Portfolio Construction

Four portfolios are considered:

| Portfolio | Construction Method | Research Role |
|---|---|---|
| Uncapped Minimum Variance | Long-only minimum-variance optimization without an individual position cap | Primary Baseline |
| 10% Capped Minimum Variance | Identical optimization with a 10% maximum company weight | Primary Treatment |
| Equal Weight | Equal allocation across eligible companies | Diversification Benchmark |
| Market-Cap Weight | Allocation proportional to historical market capitalization | Market Representation Benchmark |

### Optimization Framework

Both minimum-variance portfolios minimize estimated portfolio variance:

$$
\min_w w^\top \hat{\Sigma}_t w
$$

Subject to the full-investment and long-only constraints:

$$
\mathbf{1}^\top w=1,\qquad w_i\geq0
$$

The capped portfolio introduces the additional constraint:

$$
w_i\leq0.10
$$

Both portfolios use identical covariance estimates and investment universe eligibility rules to isolate the incremental effect of the position limit.

### Proposed Backtesting Configuration

| Parameter | Specification |
|---|---|
| Covariance Estimation | Ledoit–Wolf shrinkage |
| Estimation Window | Rolling 3-year daily returns |
| Rebalancing Frequency | Monthly |
| Primary Position Limit | 10% |
| Alternative Position Limit | 7.5% |
| Short Selling | Not Permitted |
| Leverage | Not Permitted |
| Transaction Cost | 15 bps per dollar traded |
| Annualization Factor | 252 trading days |

The final backtesting configuration will be confirmed against the completed implementation.

## 5. Research Workflow

The project consists of six main stages:

1. **Data Collection and Cleaning**  
   Historical universe construction, company-level return aggregation, missing-data treatment, and data validation.

2. **Portfolio Optimization**  
   Covariance estimation and construction of capped, uncapped, equal-weighted, and market-cap-weighted portfolios.

3. **Historical Backtesting**  
   Monthly rebalancing, portfolio weight drift, return calculation, turnover, and transaction-cost accounting.

4. **Risk Analysis**  
   Capital concentration, covariance estimation sensitivity, risk attribution, systematic exposure, and stress testing.

5. **Performance Evaluation**  
   Comparison of realized risk, risk-adjusted returns, downside protection, and net portfolio performance.

6. **Robustness Testing and Investment Implications**  
   Alternative position limits, transaction cost sensitivity, statistical inference, and market regime analysis.

## 6. Quantitative Risk Analysis

The risk analysis evaluates both the mathematical implications and empirical effectiveness of position limits.

| Risk Dimension | Quantitative Methods |
|---|---|
| Structural and Data Risk | Universe attrition, issuer-level aggregation, delisting diagnostics |
| Capital Concentration | Maximum weight, top-five weight, HHI, effective holdings |
| Risk Concentration | Marginal, component, and relative risk contributions |
| Covariance Estimation Risk | Matrix norm bounds, KKT conditions, covariance perturbation, volatility forecast errors |
| Risk Redistribution | Portfolio variance decomposition, sector attribution, systematic and residual risk |
| Systematic Risk | Market beta and factor exposure |
| Tail and Downside Risk | VaR, Expected Shortfall, maximum drawdown, skewness, kurtosis |
| Stress Risk | Individual-company shocks and correlation stress testing |
| Liquidity Risk | Average daily dollar volume, days to trade, days to liquidate |
| Implementation Risk | Portfolio turnover, transaction costs, weight drift |
| Active Risk | Tracking error and information ratio |
| Statistical Robustness | Paired block bootstrap and confidence intervals |
| Market Regime Robustness | Conditional volatility, conditional tail risk, historical stress events |

The analysis distinguishes between **risk reduction**, **risk redistribution**, and **risk trade-offs**.

## 7. Performance Evaluation

All four portfolios will be evaluated under consistent backtesting assumptions.

### Primary Metric

- Out-of-sample annualized realized volatility.

### Secondary Metrics

- Annualized and cumulative returns.
- Sharpe ratio and Sortino ratio.
- Maximum drawdown.
- Value at Risk and Expected Shortfall.
- Market beta and tracking error.
- Portfolio concentration and effective holdings.
- Turnover and transaction costs.
- Transaction-cost-adjusted returns.

The evaluation prioritizes realized risk rather than raw return maximization.

## 8. Robustness Testing

The robustness framework examines whether the findings depend on specific modeling assumptions or market conditions.

Proposed tests include:

- Alternative individual-company position limits.
- Transaction cost sensitivity.
- Covariance matrix perturbation.
- Individual-company and correlation stress testing.
- Paired block bootstrap confidence intervals.
- Low-, normal-, and high-volatility market regimes.
- Historical market stress periods, including the 2020 COVID-19 shock and the 2022 equity market decline, where covered by the out-of-sample backtest.

Alternative specifications should not be selected retrospectively based on final test-period performance.

## 9. Key Project Files

| File | Description |
|---|---|
| `README.md` | Project overview, methodology, and documentation |
| `Data Dictionary.txt` | Variable definitions and data-cleaning methodology |
| `2010_Top100_US_Equities.csv` | Initial historical investment universe |
| `2010_2025_Top100_Cleaned.csv.gz` | Compressed security-level historical dataset |
| `2010_2025_Company_Returns.csv` | Company-level daily returns in long format |
| `2010_2025_Return_Matrix.csv` | Company-level daily return matrix |
| `Qmim_project_cleaned_2010_2025_stocks.ipynb` | Data collection, cleaning, aggregation, and diagnostics |
| `project_QMIM (2).ipynb` | Preliminary portfolio optimization and rebalancing analysis |

Additional backtesting, risk analysis, performance evaluation, and presentation files will be documented as the project progresses.

## 10. Getting Started

### Suggested Python Environment

The project uses Python and Jupyter Notebook.

Suggested core dependencies:

- `pandas`
- `numpy`
- `scipy`
- `scikit-learn`
- `matplotlib`
- `jupyter`

Install the suggested dependencies:

```bash
pip install pandas numpy scipy scikit-learn matplotlib jupyter
```

Additional optimization libraries may be required by the final implementation.

### Load the Historical Dataset

The security-level dataset is compressed to accommodate GitHub file size restrictions. It can be loaded directly without manual decompression.

```python
import pandas as pd

df = pd.read_csv(
    "2010_2025_Top100_Cleaned.csv.gz",
    low_memory=False
)
```

### Load the Company-Level Return Matrix

```python
returns = pd.read_csv(
    "2010_2025_Return_Matrix.csv",
    index_col=0,
    parse_dates=True
)

print(returns.shape)
returns.head()
```

### Recommended Execution Order

1. Run the data-cleaning and universe construction notebook.
2. Load the company-level return matrix.
3. Estimate rolling covariance matrices.
4. Construct the four portfolios.
5. Execute the historical backtest.
6. Evaluate risk and performance.
7. Conduct robustness tests and generate final visualizations.

## 11. Current Project Status

| Component | Status |
|---|---|
| Research Proposal | Completed |
| Historical Data Collection | Completed |
| Data Cleaning and Company-Level Aggregation | Completed |
| Preliminary Portfolio Optimization | Available |
| Preliminary Rebalancing Analysis | Available |
| Quantitative Risk Analysis Framework | Documented |
| Full Historical Backtest | Pending Final Integration |
| Empirical Risk Attribution | Pending |
| Performance Evaluation | Pending Final Integration |
| Statistical and Regime Robustness Testing | Pending |
| Final Investment Recommendation | Pending |
| Final Presentation | In Progress |

Preliminary optimization results are treated as feasibility evidence rather than final out-of-sample findings.

## 12. Expected Contribution

This project aims to establish a quantitative framework for evaluating position limits as a practical portfolio risk-management mechanism.

Rather than assuming that lower capital concentration necessarily improves portfolio performance, we examine whether position limits:

- Improve diversification.
- Reduce sensitivity to covariance estimation errors.
- Limit individual-company tail exposure.
- Introduce unintended systematic or sector risk.
- Improve realized risk after transaction costs.
- Remain effective across different market environments.

The ultimate objective is to determine whether the benefits of imposing a position limit justify the associated loss of optimization flexibility.

## 13. Limitations

- The fixed historical investment universe may become less representative of the broader U.S. equity market over time.
- Universe attrition may reduce diversification opportunities.
- Covariance estimates remain subject to estimation error and changing market conditions.
- Monthly rebalancing allows portfolio weights to drift between rebalancing dates.
- Transaction cost assumptions simplify actual execution costs and market impact.
- Historical backtesting does not guarantee future investment performance.
- Preliminary results from earlier optimization exercises may not be directly comparable with the latest company-level dataset.

Final conclusions remain conditional on consistent out-of-sample backtesting and empirical validation.

## 14. Data Sources and Project Documentation

- CRSP Daily Stock Data, accessed through WRDS.
- Team Prussian Blue — Letter of Intent.
- Team Prussian Blue — Research Proposal.
- Project Data Dictionary.
- QMIM Course Materials, Columbia University, Fall 2026.

---

*This repository is developed for academic research purposes as part of the QMIM course at Columbia University. The analysis does not constitute investment advice.*

*This README is a working document and will be updated as the project progresses.*
