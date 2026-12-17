# Research Methodology

- Signals are computed from candle data and shifted one bar before execution at the next candle open.
- Entry and exit fills include configurable adverse slippage; fees are charged on both sides.
- If one candle touches stop and target, stop is assumed first. OHLC bars cannot reveal intrabar order.
- Position sizing risks a configured fraction of current cash based on entry-to-stop distance; fixed quantity can override.
- Parameter grids are exploratory. Select parameters using training data only, then freeze them before evaluation.
- Walk-forward windows are chronological. The current implementation evaluates fixed parameters on successive out-of-sample windows; it does not optimize parameters automatically.
- Monte Carlo bootstraps closed-trade P&L with replacement. It assumes trade outcomes are exchangeable and does not model changing regimes, serial correlation, market impact, or liquidity.
- Robustness score is a documented heuristic and not a forecast, confidence level, or probability of profit.
- Futures funding, liquidation, contract multipliers, borrow, and options payoff/expiry require instrument-specific extensions. The generic engine is not a venue simulator.
- Session-aware data gaps are reported cautiously; exchange calendars and holiday schedules are not bundled.
