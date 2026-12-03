# QMIM-Project
# Do Position Limits Improve Minimum-Variance Portfolios?

**Quantitative Methods in Investment Management (QMIM)**  
Columbia University | Fall 2026  
Team Prussian Blue

**Team Members:** Oliver Zhang, Xiyuan (Bella) Zhu, Griffin Carey, Eva Chen, Ian Chen

**Project Status:** Results final (December 2026)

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



## 3. Repository Contents

| File | What it does |
|---|---|
| `Qmim_project_cleaned_2010_2025_stocks.ipynb` | Cleans the raw CRSP extract and builds the company-level daily returns file. |
| `Data Dictionary` | Description of every variable in the CRSP data. |
| `build_monthly_eligibility.py` | Builds `QMIM_Monthly_Company_Eligibility.csv` (which companies are tradable at each month-end). |
| `QMIM_Monthly_Company_Eligibility.csv` | Output of the script above. Input to all notebooks below. |
| `QMIM_Optimization_OZ.ipynb` | Monthly minimum-variance optimization, uncapped and 10% capped. Weights and diagnostics. |
| `QMIM_Backtest_V2.ipynb` | **Main backtest.** Four portfolios, January 2013 to December 2025. Produces the main results table. |
| `QMIM_Backtest with risk and performance analysis.ipynb` | The same backtest followed by the risk analysis: concentration (A1), covariance estimation risk (A2), risk redistribution (A3) and performance evaluation (B). |
| `QMIM_Robustness.ipynb` | Robustness checks: cap level (12.5%, 10%, 7.5%) and transaction cost (5, 15, 30 bps). |
| `robustness_supporting_outputs/` | Tables and charts saved by `QMIM_Robustness.ipynb`. |
| `Risk and Performance Analysis.ipynb` | Written framework and formulas for the risk analysis (text only, no code to run). |
| `project_QMIM_additional.ipynb` | Earlier exploratory work on allocation stability. Not needed to reproduce the main results. |

## 4. Data

| File | Needed for | Where to get it |
|---|---|---|
| `2010_2025_Company_Returns.csv` | Every notebook (required) | Google Drive folder below |
| `QMIM_Monthly_Company_Eligibility.csv` | Every notebook (required) | This repository |
| `2010_2025_Top100_Cleaned.csv` | Company names in the attribution tables (optional) | Google Drive folder below |

The CRSP files are too large for GitHub and are stored in the team's Google Drive folder:

https://drive.google.com/drive/folders/18DFjSa6rkmcVczVr2GyfM2s7KNvI6QU3

Download `2010_2025_Company_Returns.csv` (about 20 MB) to your computer. That file and `QMIM_Monthly_Company_Eligibility.csv` from this repository are all you need to reproduce the main results and the robustness checks. `2010_2025_Top100_Cleaned.csv` (about 140 MB) is only used to show company names instead of ID numbers.

To rebuild the data from the raw CRSP extract instead (the raw file is in the `data` subfolder of the Drive folder):

1. Run `Qmim_project_cleaned_2010_2025_stocks.ipynb`. It selects the 100 largest U.S. companies on 4 January 2010 and writes `2010_2025_Top100_Cleaned.csv` and `2010_2025_Company_Returns.csv`.
2. Run `python build_monthly_eligibility.py` in the same folder to rebuild `QMIM_Monthly_Company_Eligibility.csv`.

The risk-free rate (3-month Treasury bill, FRED series `DTB3`) is downloaded automatically when a notebook runs. Without an internet connection the notebooks use a risk-free rate of zero, which changes the Sharpe and Sortino ratios slightly.

## 5. Setup

Python 3.12 with:

```
pip install numpy pandas scipy scikit-learn matplotlib statsmodels jupyter
```

The results were produced with numpy 2.5.5, pandas 3.1.1, scipy 1.18.1, scikit-learn 1.9.1 and matplotlib 3.11.2. The notebooks also run in Google Colab without any installation.

## 6. How to Run the Analysis

Each notebook is self-contained: it does not import code from the other notebooks. Open it and choose **Run All**.

The first code cell asks you to choose the data files. On a computer a file window opens; in Colab an upload button appears. Choose the files in the order the prompts ask for them.

| Step | Notebook | Files to choose | What you get |
|---|---|---|---|
| 1 | `QMIM_Backtest_V2.ipynb` | Returns, Eligibility, (optional) Top100 Cleaned | Main results table, sub-period results, charts. Tables are saved to `outputs/backtest/`. |
| 2 | `QMIM_Robustness.ipynb` | Returns, Eligibility | Robustness tables and charts, saved to `robustness_supporting_outputs/`. |
| 3 | `QMIM_Backtest with risk and performance analysis.ipynb` | See note below | Risk analysis A1 to A3 and performance evaluation B. |
| Optional | `QMIM_Optimization_OZ.ipynb` | Returns, Eligibility | Monthly target weights and optimization diagnostics. |

Note on step 3: Section 1 of this notebook reads the data files from this GitHub repository by file name instead of asking you to choose them. Because the CRSP files are stored in Google Drive, change the two `pd.read_csv(github_csv_url(...))` lines for `2010_2025_Company_Returns.csv` and `2010_2025_Top100_Cleaned.csv.gz` so that they read your downloaded copies. Its Sections 1 to 10 are the same backtest as `QMIM_Backtest_V2.ipynb`.

**Method, identical in every notebook:**

- Universe: the 100 largest U.S. companies on 4 January 2010, held as a fixed group. A company is eligible at a month-end if it is still trading and has a complete 3-year return history.
- Covariance: Ledoit–Wolf shrinkage on the trailing 3 years of daily returns.
- Optimization: long-only, fully invested minimum variance, solved with SciPy SLSQP. The capped portfolio adds a 10% limit per company.
- Rebalancing: monthly. 156 formation dates from December 2012 to November 2025; holding period January 2013 to December 2025.
- Delistings: the delisting return is earned, then the position moves to cash at the Treasury bill rate until the next rebalance.
- Transaction cost: 15 basis points per dollar traded.

The optimization has no random component, so a rerun with the same data gives the same numbers.

## 7. Main Results to Reproduce

Full period, January 2013 to December 2025, net of 15 bps transaction costs. Source: `QMIM_Backtest_V2.ipynb`, Section 6.

| Portfolio | Annualized return | Realized volatility | Sharpe ratio | Max drawdown |
|---|---|---|---|---|
| Uncapped minimum variance | 8.74% | 13.51% | 0.563 | -35.81% |
| 10% capped minimum variance | 10.24% | 13.41% | 0.669 | -34.84% |
| Market-cap weight | 15.22% | 16.52% | 0.839 | -31.19% |
| Equal weight | 14.02% | 16.76% | 0.766 | -37.12% |

Realized volatility is the primary metric. The 10% cap changes it by 0.10 percentage points; the tracking error between the capped and uncapped portfolios is 1.98%.

**Robustness.** Source: `QMIM_Robustness.ipynb`, Sections 6, 7 and 11. The uncapped and 10% columns reproduce the main backtest exactly.

| Cap level | No cap | 12.5% | 10% | 7.5% |
|---|---|---|---|---|
| Realized volatility | 13.51% | 13.46% | 13.41% | 13.39% |
| Predicted volatility | 11.50% | 11.59% | 11.65% | 11.77% |
| Effective holdings | 10.0 | 12.8 | 14.3 | 17.1 |
| Sharpe ratio | 0.563 | 0.651 | 0.669 | 0.681 |

| Transaction cost | 5 bps | 15 bps | 30 bps |
|---|---|---|---|
| Net return, uncapped | 8.91% | 8.74% | 8.47% |
| Net return, 10% capped | 10.41% | 10.24% | 9.98% |
| Return gap (percentage points) | +1.50 | +1.50 | +1.51 |
| Volatility gap (percentage points) | -0.09 | -0.10 | -0.10 |


---

*This repository is developed for academic research purposes as part of the QMIM course at Columbia University. The analysis does not constitute investment advice.*
