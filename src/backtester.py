import numpy as np
import pandas as pd

def _atr(data, period):
    prev = data.close.shift(1)
    tr = pd.concat([(data.high-data.low),(data.high-prev).abs(),(data.low-prev).abs()],axis=1).max(axis=1)
    return tr.rolling(period, min_periods=1).mean()

def run_backtest(data, signals, config):
    """Close-generated signals execute at next candle open; one position at a time."""
    if len(data) < 2: raise ValueError("At least two candles are required.")
    signals = pd.Series(signals, index=data.index).fillna(0).astype(int).clip(-1,1)
    if config.initial_capital <= 0: raise ValueError("Initial capital must be positive.")
    if not 0 <= config.fee_rate < 1 or not 0 <= config.slippage_rate < 1:
        raise ValueError("Fee and slippage rates must be between 0 and 1.")
    if not 0 < config.risk_fraction <= 1: raise ValueError("Risk fraction must be in (0, 1].")
    cash = float(config.initial_capital)
    position = None
    trades, rows = [], []
    atr = _atr(data, config.atr_period)
    equity_peak = cash
    for i in range(len(data)):
        ts = data.index[i]
        bar = data.iloc[i]
        # Mark-to-market existing position at this bar close.
        if position:
            side = position["side"]
            unreal = side * (float(bar.close)-position["entry_price"]) * position["qty"]
            equity_now = cash + unreal
        else:
            equity_now = cash
        # Check stop/target against current candle. Conservative stop-first if both touched.
        if position:
            side = position["side"]
            stop_hit = (bar.low <= position["stop"]) if side == 1 else (bar.high >= position["stop"])
            target_hit = (bar.high >= position["target"]) if side == 1 else (bar.low <= position["target"])
            exit_reason = "stop" if stop_hit and (target_hit or config.conservative_stop_first) else ("target" if target_hit else None)
            if exit_reason:
                raw_exit = position["stop"] if exit_reason=="stop" else position["target"]
                # Gap-through stop: fill no better than the opening price.
                if exit_reason=="stop":
                    if side == 1 and bar.open < raw_exit: raw_exit = float(bar.open)
                    if side == -1 and bar.open > raw_exit: raw_exit = float(bar.open)
                fill = raw_exit * (1 - side*config.slippage_rate)
                gross = side*(fill-position["entry_price"])*position["qty"]
                exit_fee = abs(fill*position["qty"])*config.fee_rate
                net = gross - exit_fee - position["entry_fee"]
                cash += gross - exit_fee
                trades.append({**position,"exit_time":ts,"exit_price":fill,"gross_pnl":gross,
                               "fees":position["entry_fee"]+exit_fee,"net_pnl":net,
                               "return_on_risk": net/max(position["risk_amount"],1e-12),
                               "bars_held":i-position["entry_i"],"exit_reason":exit_reason})
                position = None
        # A signal formed on previous candle is acted on at current open.
        desired = int(signals.iloc[i-1]) if i > 0 else 0
        if position and desired and desired != position["side"]:
            side=position["side"]; fill=float(bar.open)*(1-side*config.slippage_rate)
            gross=side*(fill-position["entry_price"])*position["qty"]
            fee=abs(fill*position["qty"])*config.fee_rate
            net=gross-fee-position["entry_fee"]; cash += gross-fee
            trades.append({**position,"exit_time":ts,"exit_price":fill,"gross_pnl":gross,
                           "fees":position["entry_fee"]+fee,"net_pnl":net,
                           "return_on_risk":net/max(position["risk_amount"],1e-12),
                           "bars_held":i-position["entry_i"],"exit_reason":"signal_reversal"})
            position=None
        if position is None and desired != 0 and i < len(data)-1:
            side=desired
            entry=float(bar.open)*(1+side*config.slippage_rate)
            stop_dist=max(float(atr.iloc[i])*config.stop_atr_multiple, entry*0.001)
            risk_budget=max(cash,0)*config.risk_fraction
            qty=(risk_budget/stop_dist) if config.fixed_quantity is None else float(config.fixed_quantity)
            qty=min(qty, max(cash,0)*config.max_leverage/max(entry,1e-12))
            if qty > 0:
                entry_fee=abs(entry*qty)*config.fee_rate
                stop=entry-side*stop_dist
                target=entry+side*stop_dist*config.risk_reward
                position={"entry_time":ts,"entry_i":i,"side":side,"direction":"LONG" if side==1 else "SHORT",
                          "entry_price":entry,"qty":qty,"stop":stop,"target":target,
                          "entry_fee":entry_fee,"risk_amount":stop_dist*qty}
                cash -= entry_fee
        mark = cash
        if position: mark += position["side"]*(float(bar.close)-position["entry_price"])*position["qty"]
        equity_peak=max(equity_peak,mark)
        rows.append({"timestamp":ts,"equity":mark,"cash":cash,"position":position["direction"] if position else "FLAT"})
    # Liquidate at final close so final equity and trade list reconcile.
    if position:
        bar=data.iloc[-1]; ts=data.index[-1]; side=position["side"]
        fill=float(bar.close)*(1-side*config.slippage_rate)
        gross=side*(fill-position["entry_price"])*position["qty"]
        fee=abs(fill*position["qty"])*config.fee_rate
        net=gross-fee-position["entry_fee"]; cash += gross-fee
        trades.append({**position,"exit_time":ts,"exit_price":fill,"gross_pnl":gross,
                       "fees":position["entry_fee"]+fee,"net_pnl":net,
                       "return_on_risk":net/max(position["risk_amount"],1e-12),
                       "bars_held":len(data)-1-position["entry_i"],"exit_reason":"end_of_data"})
        rows[-1]["equity"]=cash; rows[-1]["cash"]=cash; rows[-1]["position"]="FLAT"
    equity=pd.DataFrame(rows).set_index("timestamp")["equity"].astype(float)
    trade_df=pd.DataFrame(trades)
    return {"equity":equity,"trades":trade_df,"signals":signals}
