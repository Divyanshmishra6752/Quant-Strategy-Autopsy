import pandas as pd
import plotly.express as px

PAPER = "#d8d8ca"
PLOT = "#e7e6da"
INK = "#171a14"
GRID = "#c5c8b6"
GREEN = "#426b4c"
RED = "#98534b"

def _terminal_layout(fig):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor=PAPER,
        plot_bgcolor=PLOT,
        font=dict(family="IBM Plex Mono, Consolas, monospace", color=INK, size=11),
        title=dict(font=dict(color=INK, size=15)),
        margin=dict(l=18, r=18, t=48, b=18),
        hoverlabel=dict(bgcolor="#f0f0e7", font_color=INK),
        legend=dict(font=dict(color=INK)),
    )
    fig.update_xaxes(showgrid=True, gridcolor=GRID, zerolinecolor=GRID,
                     linecolor="#969b83", tickfont=dict(color=INK))
    fig.update_yaxes(showgrid=True, gridcolor=GRID, zerolinecolor=GRID,
                     linecolor="#969b83", tickfont=dict(color=INK))
    return fig

def equity_chart(equity):
    df=pd.Series(equity,name="Equity").rename_axis("Timestamp").reset_index()
    fig=px.line(df,x="Timestamp",y="Equity",title="EQUITY CURVE")
    fig.update_traces(line=dict(color=GREEN,width=2.2))
    return _terminal_layout(fig)

def drawdown_chart(equity):
    s=pd.Series(equity).astype(float); dd=s/s.cummax()-1
    df=dd.rename("Drawdown").rename_axis("Timestamp").reset_index()
    fig=px.area(df,x="Timestamp",y="Drawdown",title="DRAWDOWN PROFILE")
    fig.update_traces(line=dict(color=RED,width=1.5),fillcolor="rgba(152,83,75,.20)")
    return _terminal_layout(fig)

def monthly_returns(equity):
    s=pd.Series(equity).astype(float)
    m=s.resample("ME").last().pct_change().dropna()
    df=m.rename("Return").rename_axis("Month").reset_index()
    fig=px.bar(df,x="Month",y="Return",title="MONTHLY RETURNS")
    fig.update_traces(marker_color=[GREEN if x >= 0 else RED for x in m.values])
    return _terminal_layout(fig)
