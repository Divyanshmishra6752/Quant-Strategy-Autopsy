import numpy as np
import pandas as pd
from config import BacktestConfig
from src.data_loader import validate_ohlcv
from src.annualization import periods_per_year
from src.strategies import create_strategy
from src.backtester import run_backtest
from src.performance_metrics import calculate_metrics

def sample_data(n=400):
    idx=pd.date_range("2024-01-01",periods=n,freq="h",tz="UTC")
    close=100+np.cumsum(np.sin(np.arange(n)/8)*.8+.05)
    return pd.DataFrame({"open":close,"high":close+1,"low":close-1,"close":close,
                         "volume":np.full(n,1000.)},index=idx)

def test_annualization():
    assert periods_per_year("1h","BTCUSDT")==8760
    assert periods_per_year("1d","NIFTY50")==252
    assert periods_per_year("15min","NIFTY50")==6300

def test_data_validation():
    d=sample_data().reset_index(names="timestamp")
    clean,q=validate_ohlcv(d)
    assert len(clean)==400 and q["rows"]==400

def test_strategy_and_backtest():
    d=sample_data()
    sig=create_strategy("ema",{"fast":5,"slow":20}).signals(d)
    assert set(sig.unique()).issubset({-1,0,1})
    result=run_backtest(d,sig,BacktestConfig())
    assert len(result["equity"])==len(d)
    assert result["equity"].notna().all()

def test_metrics():
    idx=pd.date_range("2024-01-01",periods=5,freq="D",tz="UTC")
    eq=pd.Series([100,101,99,102,103],index=idx)
    m=calculate_metrics(eq,pd.DataFrame(),252)
    assert m["total_return"]>0
    assert m["periods_per_year"]==252


def test_report_export_handles_timezone(tmp_path):
    from src.report_generator import export_report
    d=sample_data(80)
    sig=create_strategy("ema",{"fast":3,"slow":8}).signals(d)
    result=run_backtest(d,sig,BacktestConfig())
    metrics=calculate_metrics(result["equity"],result["trades"],8760)
    paths=export_report(str(tmp_path/"audit"),metrics,result["trades"],result["equity"],{"rows":len(d)})
    assert __import__("pathlib").Path(paths["excel"]).exists()
