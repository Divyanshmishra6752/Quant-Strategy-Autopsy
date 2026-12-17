from pathlib import Path
import numpy as np
import pandas as pd

def generate(path="data/sample/sample_btcusdt_1h.csv", rows=1200, seed=17):
    rng=np.random.default_rng(seed)
    timestamps=pd.date_range("2024-01-01",periods=rows,freq="h",tz="UTC")
    close=40000*np.exp(np.cumsum(rng.normal(.0001,.009,rows)))
    open_=np.r_[close[0],close[:-1]]
    spread=np.abs(rng.normal(.004,.003,rows))*close
    high=np.maximum(open_,close)+spread
    low=np.minimum(open_,close)-spread
    volume=rng.lognormal(3,.6,rows)
    df=pd.DataFrame({"timestamp":timestamps,"open":open_,"high":high,"low":low,"close":close,"volume":volume})
    Path(path).parent.mkdir(parents=True,exist_ok=True); df.to_csv(path,index=False)
    print(f"Generated synthetic sample (NOT real market data): {path}")
if __name__=="__main__": generate()
