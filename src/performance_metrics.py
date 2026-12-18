import numpy as np
import pandas as pd

def calculate_metrics(equity, trades, periods_per_year=252):
    eq = pd.Series(equity).dropna().astype(float)
    if eq.empty: raise ValueError("Equity curve is empty.")
    rets = eq.pct_change().replace([np.inf,-np.inf],np.nan).dropna()
    initial, final = float(eq.iloc[0]), float(eq.iloc[-1])
    total_return = final/initial-1 if initial else np.nan
    n=max(len(rets),1)
    years=n/max(int(periods_per_year),1)
    cagr=(final/initial)**(1/years)-1 if initial>0 and final>0 and years>0 else np.nan
    vol=float(rets.std(ddof=1)*np.sqrt(periods_per_year)) if len(rets)>1 else np.nan
    std=float(rets.std(ddof=1)) if len(rets)>1 else np.nan
    sharpe=float(rets.mean()/std*np.sqrt(periods_per_year)) if std and std>0 else np.nan
    downside=rets[rets<0]
    dstd=float(np.sqrt((downside**2).mean())) if len(downside) else np.nan
    sortino=float(rets.mean()/dstd*np.sqrt(periods_per_year)) if dstd and dstd>0 else np.nan
    dd=eq/eq.cummax()-1
    maxdd=float(dd.min())
    t=trades.copy() if isinstance(trades,pd.DataFrame) else pd.DataFrame(trades)
    pnl=pd.to_numeric(t.get("net_pnl",pd.Series(dtype=float)),errors="coerce").dropna()
    wins=pnl[pnl>0]; losses=pnl[pnl<0]
    gross_win=float(wins.sum()); gross_loss=float(abs(losses.sum()))
    pf=gross_win/gross_loss if gross_loss>0 else (np.inf if gross_win>0 else np.nan)
    metrics={
      "initial_capital":initial,"final_equity":final,"net_profit":final-initial,
      "total_return":float(total_return),"CAGR":float(cagr) if pd.notna(cagr) else np.nan,
      "annualized_volatility":vol,"sharpe_ratio":sharpe,"sortino_ratio":sortino,
      "max_drawdown":maxdd,"calmar_ratio":float(cagr/abs(maxdd)) if pd.notna(cagr) and maxdd<0 else np.nan,
      "profit_factor":pf,"trade_count":int(len(pnl)),
      "win_rate":float((pnl>0).mean()) if len(pnl) else np.nan,
      "average_win":float(wins.mean()) if len(wins) else np.nan,
      "average_loss":float(losses.mean()) if len(losses) else np.nan,
      "expectancy":float(pnl.mean()) if len(pnl) else np.nan,
      "average_bars_held":float(pd.to_numeric(t.get("bars_held",pd.Series(dtype=float)),errors="coerce").mean()) if len(t) else np.nan,
      "periods_per_year":int(periods_per_year)
    }
    return metrics
