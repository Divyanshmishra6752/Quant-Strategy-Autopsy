import numpy as np
import pandas as pd

def calculate_metrics(equity: pd.DataFrame, trades: pd.DataFrame,
                     periods_per_year: int = 252*24) -> dict:
    curve = equity["equity"].astype(float)
    returns = curve.pct_change().replace([np.inf,-np.inf], np.nan).dropna()
    initial = float(curve.iloc[0]) if len(curve) else 0.0
    final = float(curve.iloc[-1]) if len(curve) else initial
    total_return = final/initial-1 if initial else np.nan
    vol = returns.std(ddof=1)*np.sqrt(periods_per_year) if len(returns)>1 else np.nan
    sharpe = returns.mean()/returns.std(ddof=1)*np.sqrt(periods_per_year) if len(returns)>1 and returns.std(ddof=1)>0 else np.nan
    downside = returns[returns<0].std(ddof=1)
    sortino = returns.mean()/downside*np.sqrt(periods_per_year) if len(returns)>1 and downside and downside>0 else np.nan
    dd = curve/curve.cummax()-1
    max_dd = float(dd.min()) if len(dd) else np.nan
    t = trades.get("net_pnl", pd.Series(dtype=float)).astype(float)
    wins, losses = t[t>0], t[t<0]
    gross_win, gross_loss = wins.sum(), abs(losses.sum())
    pf = gross_win/gross_loss if gross_loss>0 else (np.inf if gross_win>0 else np.nan)
    expectancy = t.mean() if len(t) else np.nan
    calmar = total_return/abs(max_dd) if max_dd<0 else np.nan
    recovery = (final-initial)/abs(max_dd*initial) if max_dd<0 and initial else np.nan
    streaks = _streaks(t.tolist())
    exposure = (equity["open_positions"]>0).mean() if "open_positions" in equity and len(equity) else np.nan
    return {"total_return":total_return,"net_profit":final-initial,"win_rate":len(wins)/len(t) if len(t) else np.nan,
        "average_win":wins.mean() if len(wins) else np.nan,"average_loss":losses.mean() if len(losses) else np.nan,
        "expectancy_per_trade":expectancy,"profit_factor":pf,"sharpe":sharpe,"sortino":sortino,
        "max_drawdown":max_dd,"recovery_factor":recovery,"calmar_ratio":calmar,
        "annualized_volatility":vol,"number_of_trades":len(t),"exposure_pct":exposure,
        "consecutive_wins_max":streaks[0],"consecutive_losses_max":streaks[1],
        "average_holding_bars":trades["bars_held"].mean() if "bars_held" in trades and len(trades) else np.nan}

def _streaks(values):
    best_w=best_l=run_w=run_l=0
    for x in values:
        if x>0: run_w+=1; run_l=0
        elif x<0: run_l+=1; run_w=0
        else: run_w=run_l=0
        best_w=max(best_w,run_w); best_l=max(best_l,run_l)
    return best_w,best_l
