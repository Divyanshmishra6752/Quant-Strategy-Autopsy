import pandas as pd
import numpy as np

def classify_regimes(data, lookback=50):
    c=data.close
    ret=c.pct_change()
    vol=ret.rolling(lookback).std()
    trend=(c/c.shift(lookback)-1)
    vol_cut=vol.quantile(.67)
    labels=[]
    for tr, vv in zip(trend,vol):
        if pd.isna(tr) or pd.isna(vv): labels.append("Insufficient history")
        elif vv >= vol_cut: labels.append("High volatility")
        elif tr > .03: labels.append("Trending up")
        elif tr < -.03: labels.append("Trending down")
        else: labels.append("Sideways / low trend")
    return pd.DataFrame({"close":c,"rolling_return":trend,"rolling_volatility":vol,"regime":labels},index=data.index)
