from pathlib import Path
import pandas as pd

def export_report(prefix, metrics, trades, equity, quality):
    p=Path(prefix); p.parent.mkdir(parents=True,exist_ok=True)
    t=trades if isinstance(trades,pd.DataFrame) else pd.DataFrame(trades)
    e=pd.Series(equity,name="equity").rename_axis("timestamp").reset_index()
    pd.DataFrame([metrics]).to_csv(str(p)+"_metrics.csv",index=False)
    t.to_csv(str(p)+"_trades.csv",index=False)
    e.to_csv(str(p)+"_equity.csv",index=False)
    # Excel cannot store timezone-aware datetimes; retain UTC wall-clock values
    # and remove timezone metadata only in the workbook export.
    def excel_safe(frame):
        frame = frame.copy()
        for col in frame.columns:
            if isinstance(frame[col].dtype, pd.DatetimeTZDtype):
                frame[col] = frame[col].dt.tz_convert("UTC").dt.tz_localize(None)
        return frame
    try:
        with pd.ExcelWriter(str(p)+"_research_report.xlsx",engine="openpyxl") as writer:
            pd.DataFrame([metrics]).to_excel(writer,sheet_name="Metrics",index=False)
            excel_safe(t).to_excel(writer,sheet_name="Trades",index=False)
            excel_safe(e).to_excel(writer,sheet_name="Equity",index=False)
            pd.DataFrame([quality]).to_excel(writer,sheet_name="Data Quality",index=False)
    except Exception as exc:
        raise RuntimeError(f"CSV reports were written, but Excel export failed: {exc}") from exc
    return {"excel":str(p)+"_research_report.xlsx","metrics":str(p)+"_metrics.csv",
            "trades":str(p)+"_trades.csv","equity":str(p)+"_equity.csv"}
