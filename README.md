# Quant Strategy Autopsy
## Multi-market strategy robustness and failure analysis

This is an enhancement of the supplied project, not a replacement concept. It retains the Streamlit research terminal, configurable strategies, execution-cost inputs, risk settings, reporting and multi-market intent. The missing `src/` package has been implemented so the supplied app and CLI can run.

> Research software only. Backtests are assumption-sensitive and are not evidence of future profitability. Synthetic data is only for software smoke tests.

## Windows / VS Code setup

1. Install Python 3.11 or newer.
2. Extract this ZIP and open the `quant_strategy_autopsy_updated` folder in VS Code.
3. Open Terminal > New Terminal and run:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process Bypass` in that terminal, then activate again.

## Run the dashboard

```powershell
streamlit run app.py
```

Upload one Excel workbook with columns `timestamp, open, high, low, close, volume`. The first worksheet is read. CSV is accepted by the CLI.

## CLI example

```powershell
python data/sample/generate_sample.py
python main.py --data data/sample/sample_btcusdt_1h.csv --timeframe 1h --market BTCUSDT --strategy ema --capital 100000 --output reports/ema_btc
```

The generated dataset is synthetic and must not be described as historical market performance.

## Run tests

```powershell
pytest -q
```

## Important changes and current assumptions

- Implemented missing `src/` modules referenced by the supplied `app.py` and `main.py`.
- Annualisation is now market/timeframe-aware rather than a universal `252*24`: continuous crypto uses 365-day trading; NIFTY uses an approximate 252-session calendar; XAU uses a documented approximation. Exchange calendars and daylight-saving/session exceptions are not modeled.
- Signals are calculated on candle close and acted on at the next candle open to reduce look-ahead bias.
- Stops/targets are ATR-based. If both are touched within one candle, stop-first is the conservative default. Gaps through stops are filled at the worse opening price.
- Position sizing uses a risk budget and an ATR stop distance, subject to a configurable leverage cap (default 1x). This is a simplified cash/spot model, not a broker margin engine.
- Fees are charged on entry and exit; slippage is applied to fills.
- Open positions are liquidated at the final candle close.
- Monte Carlo resamples closed trade P&L independently (IID). It does not preserve serial dependence, regimes, volatility clustering, or changing execution costs.
- SMC and Order Flow are transparent OHLCV heuristics, not genuine order-book/institutional-flow data. Order-block and premium/discount features from the original UI description are not fully modeled.
- Futures funding, liquidation, borrow, corporate actions, options Greeks/expiry, contract multipliers, tick/lot rules, and exchange calendars are not modeled.
- The app does not automatically perform nested walk-forward optimisation or prove a statistical edge. Do not optimize and report on the same sample as if it were out-of-sample.

## Dataset format

CSV/XLSX columns required: `timestamp,open,high,low,close,volume`. Timestamps are normalized to UTC. Use consistent vendor timestamps and do not mix spot, futures and options in one series.

## Project layout

```text
app.py
main.py
config.py
src/
  annualization.py
  backtester.py
  data_loader.py
  monte_carlo.py
  performance_metrics.py
  regime_analysis.py
  report_generator.py
  strategies.py
  ui_theme.py
  visualization.py
tests/
data/sample/
reports/
```
