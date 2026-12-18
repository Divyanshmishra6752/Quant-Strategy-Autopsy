"""Annualisation helpers. Session assumptions are explicit and approximate."""
def periods_per_year(timeframe: str, market: str = "BTCUSDT") -> int:
    tf = timeframe.strip().lower()
    minutes = {"15min": 15, "15m": 15, "1h": 60, "4h": 240, "1d": 1440,
               "1day": 1440}.get(tf)
    if minutes is None:
        raise ValueError(f"Unsupported timeframe for annualisation: {timeframe}")
    market = market.upper()
    if minutes == 1440:
        return 252 if market in {"NIFTY50", "XAUUSD"} else 365
    if market == "NIFTY50":
        # NSE regular session: 6h15m. 4h candles yield roughly two bars/session.
        bars_per_session = {15: 25, 60: 6, 240: 2}[minutes]
        return 252 * bars_per_session
    if market == "XAUUSD":
        # Approximation: 23 tradable hours/day, 252 active trading days.
        return int(252 * (23 * 60 / minutes))
    # Crypto trades continuously, including weekends.
    return int(365 * 24 * 60 / minutes)
