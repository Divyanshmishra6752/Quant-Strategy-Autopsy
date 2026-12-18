"""Generate clearly labelled synthetic OHLCV data for software smoke tests only."""
from pathlib import Path
import numpy as np, pandas as pd
rng=np.random.default_rng(17)
n=2500
ts=pd.date_range("2024-01-01",periods=n,freq="h",tz="UTC")
returns=rng.normal(.00015,.008,n)
close=50000*np.exp(np.cumsum(returns))
open_=np.r_[close[0],close[:-1]]
spread=np.abs(rng.normal(.003,.002,n))*close
high=np.maximum(open_,close)+spread
low=np.minimum(open_,close)-spread
volume=rng.lognormal(7,.5,n)
out=Path(__file__).with_name("sample_btcusdt_1h.csv")
pd.DataFrame({"timestamp":ts,"open":open_,"high":high,"low":low,"close":close,"volume":volume}).to_csv(out,index=False)
print(f"Wrote synthetic demonstration data: {out}")
