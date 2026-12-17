import numpy as np
import pandas as pd

def simulate_trade_bootstrap(trades: pd.DataFrame, initial_capital: float=100_000,
        simulations: int=2000, seed: int=42, risk_threshold: float=0.30) -> dict:
    pnl=trades.get("net_pnl",pd.Series(dtype=float)).dropna().to_numpy(float)
    if len(pnl)<2:
        raise ValueError("Monte Carlo requires at least two closed trades.")
    rng=np.random.default_rng(seed)
    curves=np.empty((simulations,len(pnl)+1))
    curves[:,0]=initial_capital
    for i in range(simulations):
        sample=rng.choice(pnl,size=len(pnl),replace=True)
        curves[i,1:]=initial_capital+np.cumsum(sample)
    peaks=np.maximum.accumulate(curves,axis=1)
    dd=curves/peaks-1
    max_dd=dd.min(axis=1)
    final=curves[:,-1]
    return {"equity_paths":curves,"final_equity":final,"max_drawdown":max_dd,
        "probability_capital_loss":float(np.mean(final<initial_capital)),
        "probability_severe_drawdown":float(np.mean(max_dd<=-risk_threshold)),
        "final_equity_percentiles":np.percentile(final,[5,25,50,75,95]),
        "max_drawdown_percentiles":np.percentile(max_dd,[5,25,50,75,95]),
        "max_losing_streaks":_losing_streaks(rng,pnl,simulations)}

def _losing_streaks(rng,pnl,n):
    results=[]
    for _ in range(n):
        sample=rng.choice(pnl,len(pnl),replace=True)
        run=best=0
        for x in sample:
            run=run+1 if x<0 else 0
            best=max(best,run)
        results.append(best)
    return np.asarray(results)
