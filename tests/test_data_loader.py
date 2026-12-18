import pandas as pd
from src.data_validator import validate_ohlcv

def test_duplicate_removed_and_sorted():
    df=pd.DataFrame({"timestamp":["2024-01-02","2024-01-01","2024-01-01"],
      "open":[2,1,1],"high":[3,2,2],"low":[1,.5,.5],"close":[2,1.5,1.5],"volume":[10,5,5]})
    clean,report=validate_ohlcv(df,"1h")
    assert len(clean)==2
    assert clean.timestamp.is_monotonic_increasing
    assert report.duplicate_timestamps==1
