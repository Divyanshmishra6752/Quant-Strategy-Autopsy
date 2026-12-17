import plotly.express as px
import pandas as pd

def equity_chart(equity):
    return px.line(equity,x="timestamp",y="equity",title="Equity Curve",template="plotly_dark")
def drawdown_chart(equity):
    df=equity.copy(); df["drawdown"]=df["equity"]/df["equity"].cummax()-1
    return px.area(df,x="timestamp",y="drawdown",title="Drawdown",template="plotly_dark")
def monthly_returns(equity):
    df=equity.set_index("timestamp")["equity"].resample("ME").last().pct_change().dropna().reset_index()
    df.columns=["month","return"]
    return px.bar(df,x="month",y="return",title="Monthly Returns",template="plotly_dark")
def parameter_heatmap(frame, x, y, metric="sharpe"):
    return px.density_heatmap(frame,x=x,y=y,z=metric, histfunc="avg",title=f"{metric} parameter heatmap",template="plotly_dark")
