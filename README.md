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


---

*This repository is developed for academic research purposes as part of the QMIM course at Columbia University. The analysis does not constitute investment advice.*

*This README is a working document and will be updated as the project progresses.*
