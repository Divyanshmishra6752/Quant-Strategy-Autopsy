import pandas as pd
from config import BacktestConfig
from src.backtester import run_backtest

def test_signal_executes_next_open():
    d=pd.DataFrame({"timestamp":pd.date_range("2024-01-01",periods=4,freq="h",tz="UTC"),
        "open":[100,101,102,103],"high":[102,103,104,105],"low":[99,100,101,102],
        "close":[101,102,103,104],"volume":[1]*4})
    s=pd.Series([1,0,0,0])
    r=run_backtest(d,s,BacktestConfig(fixed_quantity=1,fee_rate=0,slippage_rate=0))
    assert len(r["trades"])==1
    assert r["trades"].iloc[0]["entry"]==101
