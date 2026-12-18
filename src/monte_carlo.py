import numpy as np
import pandas as pd

def simulate_trade_bootstrap(trades, initial_capital, simulations=2000, seed=42):
    t=trades if isinstance(trades,pd.DataFrame) else pd.DataFrame(trades)
    pnl=pd.to_numeric(t.get("net_pnl",pd.Series(dtype=float)),errors="coerce").dropna().to_numpy()
    if len(pnl)<2: raise ValueError("At least two closed trades are required for bootstrap.")
    rng=np.random.default_rng(seed)
    samples=rng.choice(pnl,size=(simulations,len(pnl)),replace=True)
    paths=initial_capital+np.cumsum(samples,axis=1)
    peaks=np.maximum.accumulate(np.column_stack([np.full(simulations,initial_capital),paths]),axis=1)[:,1:]
    dd=paths/peaks-1
    final=paths[:,-1]
    return {"probability_capital_loss":float((final<initial_capital).mean()),
            "probability_severe_drawdown":float((dd.min(axis=1)<=-.30).mean()),
            "median_final_equity":float(np.median(final)),
            "p05_final_equity":float(np.percentile(final,5)),
            "p95_final_equity":float(np.percentile(final,95)),
            "simulations":int(simulations),"trades_resampled":int(len(pnl)),
            "method":"IID trade-P&L bootstrap; ignores serial dependence, changing regimes and execution uncertainty."}
