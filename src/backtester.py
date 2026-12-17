import pandas as pd
import numpy as np
from config import BacktestConfig
from .execution_model import ExecutionModel
from .position_sizing import quantity_for_risk

def run_backtest(data: pd.DataFrame, signals: pd.Series, config: BacktestConfig) -> dict:
    if len(data) != len(signals):
        raise ValueError("Signals must align one-to-one with OHLCV rows.")
    if config.market_type == "options":
        raise NotImplementedError("Options need contract-specific multiplier, expiry, and payoff modeling.")
    exec_model = ExecutionModel(config.fee_rate, config.slippage_rate)
    cash = float(config.initial_capital)
    positions, trades, equity_rows = [], [], []
    # Signals formed at close i are executed at open i+1, avoiding same-bar look-ahead.
    for i in range(len(data)):
        bar = data.iloc[i]
        # Exit positions first; conservative stop-first if SL and TP both touched.
        still_open = []
        for pos in positions:
            exit_price, reason = None, None
            if pos["side"] == 1:
                sl_hit, tp_hit = bar["low"] <= pos["sl"], bar["high"] >= pos["tp"]
            else:
                sl_hit, tp_hit = bar["high"] >= pos["sl"], bar["low"] <= pos["tp"]
            if sl_hit and tp_hit:
                exit_price, reason = pos["sl"], "SL (both touched; conservative)"
            elif sl_hit:
                exit_price, reason = pos["sl"], "SL"
            elif tp_hit:
                exit_price, reason = pos["tp"], "TP"
            if exit_price is not None:
                fill = exec_model.fill_price(float(exit_price), pos["side"], False)
                pnl = (fill - pos["entry"]) * pos["side"] * pos["qty"]
                fee = exec_model.fee(fill * pos["qty"])
                cash += pnl - fee
                trades.append({**pos, "exit_time": bar["timestamp"], "exit_price": fill,
                              "exit_reason": reason, "gross_pnl": pnl, "exit_fee": fee,
                              "net_pnl": pnl - pos["entry_fee"] - fee,
                              "bars_held": i - pos["entry_index"]})
            else:
                still_open.append(pos)
        positions = still_open
        # Open at current candle open using signal from previous candle close.
        if i > 0:
            sig = int(signals.iloc[i-1])
            if sig and (config.allow_overlap or not positions) and len(positions) < config.max_positions:
                side = sig
                entry = exec_model.fill_price(float(bar["open"]), side, True)
                sl = float(data.iloc[i-1]["low"] if side == 1 else data.iloc[i-1]["high"])
                if abs(entry-sl) > 0:
                    tp = entry + side * abs(entry-sl) * config.risk_reward
                    qty = quantity_for_risk(cash, entry, sl, config.risk_fraction, config.fixed_quantity)
                    if qty > 0:
                        fee = exec_model.fee(entry * qty)
                        cash -= fee
                        positions.append({"side": side, "entry_time": bar["timestamp"], "entry": entry,
                            "sl": sl, "tp": tp, "qty": qty, "entry_fee": fee, "entry_index": i})
        unrealized = sum((float(bar["close"])-p["entry"])*p["side"]*p["qty"] for p in positions)
        equity_rows.append({"timestamp":bar["timestamp"], "equity":cash+unrealized,
                            "cash":cash, "open_positions":len(positions)})
    # Close remaining positions on final close; no unreported open inventory.
    if positions:
        last = data.iloc[-1]
        for pos in positions:
            fill = exec_model.fill_price(float(last["close"]), pos["side"], False)
            pnl = (fill-pos["entry"])*pos["side"]*pos["qty"]
            fee = exec_model.fee(fill*pos["qty"])
            cash += pnl-fee
            trades.append({**pos, "exit_time":last["timestamp"], "exit_price":fill,
                "exit_reason":"End of data", "gross_pnl":pnl, "exit_fee":fee,
                "net_pnl":pnl-pos["entry_fee"]-fee, "bars_held":len(data)-1-pos["entry_index"]})
        equity_rows[-1]["equity"] = cash
        equity_rows[-1]["cash"] = cash
        equity_rows[-1]["open_positions"] = 0
    return {"trades":pd.DataFrame(trades), "equity":pd.DataFrame(equity_rows)}
