# QUANT STRATEGY AUTOPSY
### A Multi-Market Quantitative Research, Strategy Robustness & Failure Detection Engine

**QUANT STRATEGY AUTOPSY** is a Python-based quantitative research project designed to investigate trading strategies beyond simple backtesting.

Instead of focusing only on historical profitability, the engine aims to analyze strategy performance, risk exposure, market behavior, robustness, and potential weaknesses across multiple financial markets.

The project combines algorithmic strategy testing, historical market data analysis, performance analytics, and robustness evaluation through an interactive Streamlit dashboard.

> **Core objective:** Determine whether a trading strategy demonstrates meaningful historical performance and robustness—or whether its results may be driven by overfitting, market conditions, or fragile assumptions.

---

## Project Overview

Traditional backtesting often focuses on metrics such as net profit, win rate, and risk-to-reward ratio.

However, a strategy can appear profitable historically while remaining vulnerable to drawdowns, changing market conditions, parameter sensitivity, or unrealistic execution assumptions.

QUANT STRATEGY AUTOPSY is designed to explore these weaknesses through a structured quantitative research workflow.

### Key Features

- Multi-market historical data analysis
- OHLCV CSV and Excel data import
- Historical candle data validation
- Strategy backtesting
- Technical strategy testing
- Smart Money Concepts (SMC) research
- Strategy combination testing
- Performance and risk analytics
- Parameter sensitivity analysis
- Market regime analysis
- Monte Carlo robustness testing
- Walk-forward evaluation
- Strategy weakness and failure investigation
- Interactive Streamlit dashboard
- Excel-based research report export

---

## Supported Markets

The research engine is designed to support historical data analysis across multiple asset classes.

| Market | Instrument |
|---|---|
| Cryptocurrency | BTCUSDT |
| Cryptocurrency | ETHUSDT |
| Gold | XAUUSD |
| Indian Equity Index | NIFTY 50 |

The engine can be extended to additional markets by supplying compatible historical candle data.

---

## Strategy Research Modules

### 1. EMA Crossover Strategy
A trend-following strategy based on the relationship between fast and slow Exponential Moving Averages.

Features:
- Adjustable fast EMA
- Adjustable slow EMA
- Bullish and bearish crossover signals
- Historical performance evaluation

### 2. Momentum Strategy
A strategy designed to investigate whether directional price momentum can generate exploitable trading signals.

### 3. Mean Reversion Strategy
A strategy that investigates whether prices deviate from their average and subsequently revert toward it.

### 4. Breakout Strategy
A strategy designed to evaluate price movements beyond previously established ranges.

### 5. Smart Money Concepts (SMC)

The SMC research module investigates price-action structures and liquidity-related trading concepts.

Potential components include:

- Break of Structure (BOS)
- Change of Character (CHOCH)
- Order Blocks
- Fair Value Gaps (FVG)
- Liquidity Sweeps

**Important:** OHLCV-based SMC signals are approximations derived from candle data. They do not represent institutional order placement or actual hidden market liquidity.

### 6. Order Flow Research

The project includes an order-flow research direction for studying market pressure and directional behavior.

True order-flow analysis requires suitable trade-level or bid/ask data. Candle-based proxies should not be interpreted as equivalent to actual order-book or transaction-level order flow.

---

## Quantitative Research & Robustness

The project is designed to investigate more than a strategy's final account balance.

### Performance Analytics

Research metrics may include:

- Net Profit
- Total Return
- Win Rate
- Profit Factor
- Maximum Drawdown
- Average Trade Return
- Number of Trades
- Risk-Reward Statistics
- Equity Curve Analysis

### Parameter Sensitivity

Evaluate how strategy performance changes when parameters are modified.

The purpose is to investigate whether a strategy performs consistently across reasonable parameter choices or depends heavily on a narrow configuration.

### Market Regime Analysis

Investigate strategy behavior under different market conditions, such as:

- Trending markets
- Sideways markets
- High-volatility periods
- Low-volatility periods

### Monte Carlo Simulation

Use randomized trade-sequence analysis to investigate the potential variability of strategy outcomes.

This can help assess possible drawdown behavior and the sensitivity of results to the sequence of trades.

### Walk-Forward Evaluation

Evaluate strategies across sequential historical periods to investigate whether performance persists beyond the period used for initial strategy development.

### Strategy Autopsy

The central research objective is to investigate potential strategy weaknesses, including:

- Excessive drawdown
- Parameter instability
- Dependence on specific market conditions
- Limited trade sample size
- Performance deterioration across periods
- Potential overfitting
- Weaknesses in risk-adjusted performance

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core research and backtesting engine |
| Pandas | Historical data processing |
| NumPy | Numerical analysis |
| Streamlit | Interactive research dashboard |
| Excel | Historical data input and research report output |
| Git & GitHub | Version control and project development |

---

## Project Workflow

```text
Historical Market Data
        |
        v
Data Import & Validation
        |
        v
Strategy Selection
        |
        v
Signal Generation
        |
        v
Historical Backtesting
        |
        v
Performance & Risk Analytics
        |
        v
Robustness Testing
        |
        v
Market Regime Analysis
        |
        v
Strategy Autopsy
        |
        v
Research Dashboard & Excel Report
```

---

## Installation

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project

```bash
cd quant-strategy-autopsy
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Launch the Dashboard

```bash
python -m streamlit run app.py
```

The dashboard should open in your browser.

---

## Historical Data Requirements

The project requires historical candle data to perform backtesting.

Recommended data format:

| Column | Description |
|---|---|
| Open | Opening price |
| High | Highest price |
| Low | Lowest price |
| Close | Closing price |
| Volume | Traded volume |
| Timestamp | Optional candle date and time |

The data should be chronologically ordered and use consistent candle intervals.

When timestamps are absent, the data can be treated as sequential candles, but calendar-based analysis and missing-candle detection may not be available.

---

## Research Limitations

This project is a quantitative research and strategy evaluation tool, not a guarantee of future trading performance.

Backtest results can be affected by:

- Historical data quality
- Transaction costs
- Slippage
- Funding rates
- Liquidity
- Market impact
- Execution assumptions
- Strategy parameter selection
- Overfitting
- Changes in market structure

A strategy that performs well historically may fail in live markets.

SMC and order-flow modules based only on OHLCV data are approximations and should not be treated as substitutes for granular market data.

---

## Project Goals

The long-term goal is to build a modular quantitative research framework capable of evaluating trading strategies across markets and identifying weaknesses before strategies are considered for live deployment.

The project emphasizes:

- Quantitative thinking
- Algorithmic strategy development
- Risk analysis
- Research methodology
- Strategy robustness
- Multi-market evaluation
- Data-driven decision making

---

## Disclaimer

This project is intended for educational, quantitative research, and strategy testing purposes only.

It does not provide investment advice or guarantee profitability. Historical backtesting is not a reliable predictor of future performance.

---
