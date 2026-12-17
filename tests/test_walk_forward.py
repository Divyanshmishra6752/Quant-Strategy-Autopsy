import pandas as pd
from config import BacktestConfig
from src.walk_forward import walk_forward

def test_walk_forward_returns_windows():
    n=100
    d=pd.DataFrame({"timestamp":pd.date_range("2020-01-01",periods=n,freq="h",tz="UTC"),
      "open":range(100,200),"high":range(101,201),"low":range(99,199),
      "close":range(100,200),"volume":[1]*n})
    out=walk_forward(d,"momentum",{"lookback":5},40,20,20,BacktestConfig())
    assert len(out)==3
