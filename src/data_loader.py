from pathlib import Path
import pandas as pd
from .data_validator import validate_ohlcv

def load_csv(path: str | Path, timeframe: str = "1h",
             session_aware: bool = False) -> tuple[pd.DataFrame, dict]:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    raw = pd.read_csv(path)
    clean, report = validate_ohlcv(raw, timeframe, session_aware)
    if len(clean) < 2:
        raise ValueError("At least two valid candles are required.")
    return clean, report.to_dict()


def load_excel(path: str | Path, timeframe: str = "1h",
               session_aware: bool = False) -> tuple[pd.DataFrame, dict]:
    """Load OHLCV candles from an Excel workbook (.xlsx/.xls).

    Required columns: timestamp, open, high, low, close, volume.
    The first worksheet is read unless the user selects/renames the data sheet.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    raw = pd.read_excel(path, sheet_name=0)
    raw.columns = [str(c).strip().lower() for c in raw.columns]
    clean, report = validate_ohlcv(raw, timeframe, session_aware)
    if len(clean) < 2:
        raise ValueError("At least two valid candles are required.")
    return clean, report.to_dict()
