import pandas as pd
import numpy as np

def classify_regimes(data: pd.DataFrame, return_window: int = 50,
                     vol_window: int = 20) -> pd.DataFrame:
    out=data[["timestamp","close"]].copy()
    ret=out["close"].pct_change()
    trend=out["close"].pct_change(return_window)
    vol=ret.rolling(vol_window).std()
    vol_cut=vol.rolling(max(vol_window*5,100),min_periods=vol_window).median()
    out["regime"]=np.select([trend>0.03,trend<-0.03],["bull","bear"],default="sideways")
    out["volatility_regime"]=np.where(vol>vol_cut,"high_vol","low_vol")
    out["rolling_return"]=trend
    out["rolling_volatility"]=vol
    return out

def regime_performance(equity: pd.DataFrame, trades: pd.DataFrame, regimes: pd.DataFrame):
    joined=equity.merge(regimes[["timestamp","regime","volatility_regime"]],on="timestamp",how="left")
    return joined.groupby(["regime","volatility_regime"],dropna=True)["equity"].agg(["first","last","count"])
