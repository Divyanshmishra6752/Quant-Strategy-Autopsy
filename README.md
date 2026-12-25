<img width="1917" height="922" alt="image" src="https://github.com/user-attachments/assets/af41a515-3c4f-4bc8-b3f4-2c2fecf82f6e" />


# Quant Strategy Autopsy
### Quantitative Trading Research | Strategy Robustness | Risk & Performance Analysis

**Quant Strategy Autopsy** is a quantitative trading research platform designed to evaluate trading strategies, analyze historical performance, measure risk exposure, and investigate potential strategy weaknesses across different market conditions.

The project focuses on understanding not just how profitable a strategy appears, but also how consistently it performs, how much risk it takes, and how sensitive its results are to changing market conditions.

---

## 1. Project Overview

A profitable backtest does not necessarily indicate a robust trading strategy.

Strategies can produce misleading results due to transaction costs, execution assumptions, market volatility, overfitting, and changing market regimes.

Quant Strategy Autopsy provides a research environment to investigate these factors through:

- Historical strategy backtesting.
- Transaction fee and slippage modelling.
- Risk-adjusted performance evaluation.
- Market regime classification.
- Monte Carlo trade-outcome simulation.
- Trade-level performance analysis.

The objective is to develop a structured framework for evaluating strategy reliability rather than relying exclusively on headline returns.

## 2. Key Features

### A. Multi-Strategy Backtesting

The platform supports multiple trading strategy implementations:

| Strategy | Approach |
|---|---|
| EMA Crossover | Moving-average trend signals |
| Momentum | Price momentum-based signals |
| Mean Reversion | RSI and statistical deviation |
| Breakout | Price range breakout signals |
| SMC | Simplified OHLC-based market structure heuristics |
| Order Flow | Candle-position and relative-volume proxy |
| Buy & Hold | Passive benchmark strategy |

### B. Execution and Cost Modelling

The backtesting engine incorporates:

- Brokerage/transaction fee assumptions.
- Slippage on trade execution.
- Next-bar-open execution after signal generation.
- ATR-based stop-loss and target levels.
- Risk-based position sizing.
- Leverage constraints.
- Conservative stop-first handling when stop-loss and target are both reached within a candle.

### C. Performance and Risk Metrics

The platform evaluates strategy performance using:

| Metric | Purpose |
|---|---|
| Total Return | Overall strategy profitability |
| CAGR | Annualized growth rate |
| Sharpe Ratio | Return relative to volatility |
| Sortino Ratio | Return relative to downside volatility |
| Maximum Drawdown | Largest observed peak-to-trough decline |
| Calmar Ratio | CAGR relative to maximum drawdown |
| Profit Factor | Gross profit relative to gross loss |
| Win Rate | Percentage of profitable trades |
| Expectancy | Average outcome per trade |
| Annualized Volatility | Annualized return variability |

### D. Market Regime Analysis

The regime-analysis module classifies market conditions using rolling return and volatility characteristics.

It helps investigate how strategy performance behaves under different market environments.

### E. Monte Carlo Simulation

The Monte Carlo module uses bootstrap resampling of historical trade outcomes to explore alternative sequences of trades.

It provides estimates of:

- Final equity distribution.
- Median simulated equity.
- Lower and upper outcome percentiles.
- Probability of ending below initial capital.
- Probability of severe drawdown.

**Note:** The current implementation uses independent trade-outcome resampling. It does not model serial dependence or simulate changing market regimes and execution conditions.

### F. Trade-Level Analysis

The platform provides trade-level information to examine:

- Entry and exit prices.
- Trade direction.
- Profit and loss.
- Holding duration.
- Stop-loss and target outcomes.

---

## 3. Technology Stack

| Technology | Application |
|---|---|
| Python | Core implementation |
| Pandas | Market data processing |
| NumPy | Numerical computations |
| SciPy | Statistical calculations |
| Plotly | Interactive financial visualizations |
| Streamlit | Research dashboard |
| OpenPyXL | Excel report generation |
| Pytest | Testing |

---

## 4. Project Architecture

```text
Quant-Strategy-Autopsy/
│
├── app.py
│
├── config.py
│
├── main.py
│
├── requirements.txt
│
├── README.md
│
├── src/
│   ├── annualization.py
│   ├── data_loader.py
│   ├── strategies.py
│   ├── backtester.py
│   ├── performance_metrics.py
│   ├── regime_analysis.py
│   ├── monte_carlo.py
│   ├── visualization.py
│   ├── report_generator.py
│   └── ui_theme.py
│
├── data/
│   └── sample/
│
├── reports/
│
├── docs/
│
└── tests/
    └── test_core.py
```

### Core Modules

- **data_loader.py:** Loads and validates historical OHLCV data.
- **strategies.py:** Implements the available trading strategies.
- **backtester.py:** Simulates trades, position sizing, execution costs and exits.
- **performance_metrics.py:** Calculates performance and risk statistics.
- **regime_analysis.py:** Classifies market conditions.
- **monte_carlo.py:** Performs bootstrap simulations.
- **visualization.py:** Generates performance and risk charts.
- **report_generator.py:** Exports research results into CSV and Excel reports.
- **annualization.py:** Estimates annualization factors based on market and timeframe.
- **ui_theme.py:** Defines the Streamlit dashboard appearance.

---

## 5. Supported Markets and Data

The dashboard includes market selections for:

- BTCUSDT
- ETHUSDT
- XAUUSD
- NIFTY50

Supported timeframes:

- 15 Minutes
- 1 Hour
- 4 Hours
- 1 Day

Historical OHLCV data can be uploaded using CSV or Excel files.

### Expected Data Format

| Timestamp | Open | High | Low | Close | Volume |
|---|---:|---:|---:|---:|---:|
| 2026-01-01 09:15 | 100 | 105 | 98 | 103 | 1500 |
| 2026-01-01 09:30 | 103 | 108 | 101 | 106 | 1800 |

The data loader validates timestamps, OHLC consistency, duplicate records, missing values and volume.

---

## 6. Installation and Setup

### Prerequisites

- Python 3.11 or compatible version.
- Git.
- Visual Studio Code (recommended).

### Step 1: Clone the repository

```bash
git clone https://github.com/Divyanshmishra6752/Quant-Strategy-Autopsy.git
```

### Step 2: Navigate to the project

```bash
cd Quant-Strategy-Autopsy
```

### Step 3: Create a virtual environment

Windows:

```powershell
python -m venv .venv
```

### Step 4: Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Launch the dashboard

```bash
python -m streamlit run app.py
```

The application should become available at:

`http://localhost:8501`

---

## 7. Running Tests

Execute the test suite using:

```bash
pytest -q
```

The tests cover selected core functionality, including data processing, backtesting and report generation.

---

## 8. Research Limitations

The current platform is a research and educational backtesting tool, not a production-grade trading or execution system.

Important limitations include:

1. The backtesting engine uses a simplified spot-style accounting model.
2. Futures funding, options pricing, margin liquidation, contract multipliers and exchange-specific lot/tick rules are not implemented.
3. SMC and order-flow strategies use OHLCV-based proxies rather than actual order-book or institutional transaction data.
4. Monte Carlo simulation uses independent bootstrap resampling of trade outcomes.
5. Annualization factors are approximations and do not incorporate complete exchange holiday calendars.
6. Historical backtest performance does not guarantee future trading results.
7. Robustness testing still requires additional out-of-sample, walk-forward and parameter-sensitivity validation.

---

## 9. Future Development Roadmap

Potential research extensions include:

- In-sample and out-of-sample performance comparison.
- Walk-forward optimization.
- Parameter sensitivity analysis.
- Strategy degradation analysis.
- Advanced market regime classification.
- Serial-dependence-aware Monte Carlo simulation.
- More realistic exchange-specific execution and transaction-cost modelling.
- Portfolio-level risk assessment.
- Benchmark comparison across multiple market environments.

---

## 10. Project Objective

The central research question behind Quant Strategy Autopsy is:

**Does a trading strategy demonstrate repeatable performance under different market conditions, or is its historical profitability driven by assumptions that may not survive real-world trading?**

The project aims to develop a systematic approach to strategy evaluation, risk measurement and quantitative trading research.

---
