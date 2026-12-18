from pathlib import Path
import pandas as pd
import numpy as np

REQUIRED = ["timestamp", "open", "high", "low", "close", "volume"]

def validate_ohlcv(frame: pd.DataFrame):
    if frame is None or frame.empty:
        raise ValueError("The uploaded dataset is empty.")
    df = frame.copy()
    df.columns = [str(c).strip().lower() for c in df.columns]
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError("Missing required OHLCV columns: " + ", ".join(missing))
    df = df[REQUIRED].copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce", utc=True)
    for col in REQUIRED[1:]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    before = len(df)
    df = df.dropna(subset=REQUIRED).sort_values("timestamp")
    dropped_invalid = before - len(df)
    duplicate_count = int(df["timestamp"].duplicated().sum())
    df = df.drop_duplicates("timestamp", keep="last").set_index("timestamp")
    if (df[["open","high","low","close"]] <= 0).any().any():
        raise ValueError("OHLC prices must be positive.")
    bad = (df["high"] < df[["open","close","low"]].max(axis=1)) | (df["low"] > df[["open","close","high"]].min(axis=1))
    bad_count = int(bad.sum())
    if bad_count:
        raise ValueError(f"{bad_count} rows have inconsistent OHLC values (high/low do not contain open and close).")
    if (df["volume"] < 0).any():
        raise ValueError("Volume cannot be negative.")
    quality = {
        "rows": int(len(df)), "invalid_rows_dropped": int(dropped_invalid),
        "duplicate_timestamps_removed": duplicate_count,
        "start": str(df.index.min()), "end": str(df.index.max()),
        "missing_values_after_cleaning": int(df.isna().sum().sum()),
        "zero_volume_rows": int((df["volume"] == 0).sum()),
        "timezone": "Parsed/normalised to UTC",
        "warning": "Gap detection is informational; holidays and exchange calendars are not reconstructed."
    }
    if len(df) < 50:
        quality["sample_warning"] = "Fewer than 50 candles; results may be unstable."
    return df, quality

def _load(path, timeframe, session_aware=False):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Data file not found: {p}")
    if p.suffix.lower() in {".xlsx", ".xls"}:
        raw = pd.read_excel(p)
    elif p.suffix.lower() == ".csv":
        raw = pd.read_csv(p)
    else:
        raise ValueError("Supported data formats are .csv, .xlsx and .xls.")
    df, quality = validate_ohlcv(raw)
    quality["timeframe"] = timeframe
    quality["session_aware"] = bool(session_aware)
    if len(df.index) > 1:
        deltas = df.index.to_series().diff().dropna()
        quality["median_bar_interval"] = str(deltas.median())
        quality["large_time_gaps"] = int((deltas > deltas.median() * 1.8).sum()) if deltas.median() > pd.Timedelta(0) else 0
    return df, quality

def load_csv(path, timeframe="1h", session_aware=False):
    return _load(path, timeframe, session_aware)

def load_excel(path, timeframe="1h", session_aware=False):
    return _load(path, timeframe, session_aware)
