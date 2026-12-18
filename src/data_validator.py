
from dataclasses import dataclass, asdict
import pandas as pd

PRICE_COLUMNS = ["open", "high", "low", "close", "volume"]


@dataclass
class DataQualityReport:
    rows_input: int
    rows_output: int
    duplicate_timestamps: int
    invalid_ohlc_rows: int
    missing_intervals: int
    missing_interval_examples: list
    timestamp_timezone_assumption: str
    warnings: list

    def to_dict(self):
        return asdict(self)


def validate_ohlcv(
    frame: pd.DataFrame,
    timeframe: str = "1h",
    session_aware: bool = False
):
    df = frame.copy()

    df.columns = [
        str(c).strip().lower()
        for c in df.columns
    ]

    # Timestamp is NOT mandatory.
    missing = set(PRICE_COLUMNS) - set(df.columns)

    if missing:
        raise ValueError(
            f"Excel is missing required OHLCV columns: {sorted(missing)}"
        )

    has_timestamp = "timestamp" in df.columns

    for col in PRICE_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    if has_timestamp:

        df["timestamp"] = pd.to_datetime(
            df["timestamp"],
            utc=True,
            errors="coerce"
        )

        df = df.dropna(
            subset=["timestamp"] + PRICE_COLUMNS
        )

        df = df.sort_values("timestamp")

        duplicates = int(
            df["timestamp"].duplicated().sum()
        )

        df = df.drop_duplicates(
            subset=["timestamp"]
        )

        timezone_note = "Timestamps normalized to UTC."

        try:
            interval = pd.Timedelta(timeframe)
            gaps = df["timestamp"].diff()

            missing_intervals = int(
                (gaps > interval).sum()
            )

            examples = [
                str(x)
                for x in df.loc[
                    gaps > interval, "timestamp"
                ].head(5)
            ]

        except (ValueError, TypeError):
            missing_intervals = 0
            examples = []

    else:

        # Preserve original Excel row order.
        df = df.dropna(
            subset=PRICE_COLUMNS
        ).reset_index(drop=True)

        # Sequential candle numbers instead of timestamps.
        df["timestamp"] = range(len(df))

        duplicates = 0
        missing_intervals = 0
        examples = []

        timezone_note = (
            "No timestamp supplied. "
            "Sequential candle indexes used."
        )

    # Validate OHLC prices.
    invalid = (
        (df["high"] < df[["open", "close", "low"]].max(axis=1))
        |
        (df["low"] > df[["open", "close", "high"]].min(axis=1))
        |
        (df[["open", "high", "low", "close"]] <= 0).any(axis=1)
        |
        (df["volume"] < 0)
    )

    invalid_count = int(invalid.sum())

    df = df.loc[~invalid].reset_index(drop=True)

    warnings = []

    if not has_timestamp:
        warnings.append(
            "Timestamp omitted: original Excel row order is assumed chronological."
        )
        warnings.append(
            "Monthly returns, date-based holding duration and gap detection are unavailable."
        )

    if duplicates:
        warnings.append(
            f"Removed {duplicates} duplicate timestamps."
        )

    if invalid_count:
        warnings.append(
            f"Removed {invalid_count} invalid OHLCV rows."
        )

    if session_aware and has_timestamp:
        warnings.append(
            "Exchange holiday calendars are not automatically applied."
        )

    report = DataQualityReport(
        rows_input=len(frame),
        rows_output=len(df),
        duplicate_timestamps=duplicates,
        invalid_ohlc_rows=invalid_count,
        missing_intervals=missing_intervals,
        missing_interval_examples=examples,
        timestamp_timezone_assumption=timezone_note,
        warnings=warnings
    )

    return df, report
