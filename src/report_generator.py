from pathlib import Path
import pandas as pd

def export_report(output_dir: str, metrics: dict, trades: pd.DataFrame,
                  equity: pd.DataFrame, quality: dict, autopsy: dict | None=None):
    path=Path(output_dir); path.mkdir(parents=True,exist_ok=True)
    trades.to_csv(path/"trade_log.csv",index=False)
    equity.to_csv(path/"equity_curve.csv",index=False)
    with pd.ExcelWriter(path/"research_report.xlsx",engine="openpyxl") as writer:
        pd.DataFrame([metrics]).to_excel(writer,sheet_name="Metrics",index=False)
        trades.to_excel(writer,sheet_name="Trades",index=False)
        equity.to_excel(writer,sheet_name="Equity",index=False)
        pd.DataFrame([quality]).to_excel(writer,sheet_name="Data Quality",index=False)
        if autopsy:
            pd.DataFrame([{"score":autopsy["robustness_score"]}]).to_excel(writer,sheet_name="Autopsy Score",index=False)
            pd.DataFrame({"finding":autopsy["findings"]}).to_excel(writer,sheet_name="Findings",index=False)
    return path
