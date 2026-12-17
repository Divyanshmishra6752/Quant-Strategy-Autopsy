# QUANT STRATEGY AUTOPSY
## Multi-Market Strategy Robustness and Failure Detection Engine

A modular Python research framework for evaluating strategy fragility, out-of-sample behavior, execution costs, drawdowns, parameter sensitivity, market regimes, and Monte Carlo downside. Built as a quantitative research portfolio project.

> Research software only. Not investment advice. Results depend on data quality and modeling assumptions. Synthetic sample data is not real market history.

## Features
- Common OHLCV CSV interface for BTCUSDT, ETHUSDT, XAUUSD, and NIFTY50.
- Timestamp parsing, sorting, duplicate and OHLC validation, gap reporting.
- EMA crossover, momentum, RSI/z-score mean reversion, rolling breakout, buy-and-hold.
- Next-bar-open execution, long/short positions, stop/target, risk-based or fixed size, fees, slippage, equity and trade logs.
- Performance metrics, parameter grid, regime labels, trade bootstrap Monte Carlo, chronological walk-forward utility.
- Heuristic strategy autopsy, Excel/CSV exports, Plotly charts, Streamlit UI, pytest tests.

## Architecture
See `docs/architecture.md`. Research assumptions and limitations: `docs/methodology.md`.

## Windows / VS Code installation
Install Python 3.11+ and Git. Open this folder in VS Code, then in PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python data/sample/generate_sample.py
```

If PowerShell blocks activation, use `Set-ExecutionPolicy -Scope Process Bypass` in that terminal, then activate again.

## Dataset format
Each market/timeframe can have its own CSV. Required headers:

`timestamp,open,high,low,close,volume`

Timestamp should be ISO-8601, ideally timezone-aware UTC. For NIFTY or XAU session-based data, choose a consistent vendor/session convention and use `session_aware=True` in code. Holidays and session gaps are not automatically reconstructed. Do not combine spot, futures, and options into one price series without contract metadata.

## Run CLI backtest
```powershell
python main.py --data data/sample/sample_btcusdt_1h.csv --timeframe 1h --market BTCUSDT --strategy ema --capital 100000 --output reports/ema_btc
```
Strategies: `ema`, `momentum`, `mean_reversion`, `breakout`, `buy_hold`. Reports include `trade_log.csv`, `equity_curve.csv`, and `research_report.xlsx`.

## Launch dashboard
```powershell
streamlit run app.py
```
Select dataset, market, timeframe, strategy and execution assumptions in the sidebar.

## Run tests
```powershell
pytest -q
```

## Research workflow
1. Inspect and document source, timezone, market type, survivorship and missing-data concerns.
2. Validate data and review the quality report.
3. Define a hypothesis and strategy parameters before testing.
4. Use training data for exploratory parameter sensitivity only.
5. Freeze parameters and evaluate chronologically out-of-sample.
6. Stress fees, slippage, sample size, regime exposure and bootstrap downside.
7. Read the autopsy as a collection of warnings—not a guarantee or a pass/fail certification.

## Metrics
Total return, net profit, win rate, average win/loss, expectancy, profit factor, Sharpe, Sortino, maximum drawdown, recovery, Calmar, annualized volatility, trade count, exposure, streaks and average holding bars.

## Important limitations
- The initial engine uses generic OHLCV, not exchange-specific matching engines.
- No funding history, liquidation engine, options greeks/expiry, borrow fees, corporate actions, or market-specific lot/tick rules are built in.
- Market calendars are not bundled; session gaps are treated as informational.
- Candle-based stops/targets use conservative stop-first when both are hit.
- Strategy signals are simple baselines, not claims of alpha.
- Walk-forward currently tests supplied frozen parameters; automated train-window parameter selection should be added with careful nested validation.
- Monte Carlo bootstrap is not a market-regime or execution simulator.
- Robustness score is a transparent heuristic, not a probability of future profitability.

## Example report
Run the CLI against the included synthetic dataset to generate a reproducible software demonstration. It is intentionally not presented as real historical performance.

## Roadmap
- Exchange-specific calendars and instrument metadata.
- Funding, borrow, liquidation and futures contract simulation.
- Multi-asset portfolio accounting and correlated exposure.
- Nested walk-forward parameter selection and purged time-series validation.
- More detailed cost models and lower-timeframe intrabar execution.
- Report cards with data provenance and reproducibility metadata.

## GitHub publishing
```powershell
git init
git add .
git commit -m "Build Quant Strategy Autopsy research engine"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/quant-strategy-autopsy.git
git push -u origin main
```

## Excel candle upload and currency display

The dashboard now requires a user-provided `.xlsx` or `.xls` historical candle workbook (or a valid local Excel path) before a backtest can run. It reads the first worksheet and requires columns named `timestamp`, `open`, `high`, `low`, `close`, and `volume`. Use one candle per row and timestamps in a consistent timezone. CSV is no longer accepted by the dashboard uploader.

Currency display is configured separately from backtest calculations. BTCUSDT, ETHUSDT, and XAUUSD are treated as USD-quoted instruments for this display convention; NIFTY50 is treated as INR. Enter a manual conversion rate to display estimated P&L in another report currency. This is a user-supplied display conversion, not a live FX feed, and does not change fills, fees, or the instrument-currency backtest ledger. Futures, options, contract multipliers, margin, and funding need instrument-specific specifications before being modeled realistically.

SMC options expose BOS/structure break, liquidity sweep, Fair Value Gap and Order Block confirmation separately. These are transparent OHLC rule-based approximations; they cannot infer true institutional order flow or subjective SMC annotations from candle data alone.
