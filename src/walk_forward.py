import pandas as pd
from config import BacktestConfig
from .strategies import create_strategy
from .backtester import run_backtest
from .performance_metrics import calculate_metrics

def walk_forward(data: pd.DataFrame, strategy_name: str, params: dict,
                 train_bars: int, test_bars: int, step_bars: int,
                 config: BacktestConfig) -> pd.DataFrame:
    if min(train_bars,test_bars,step_bars)<=0:
        raise ValueError("Walk-forward window lengths must be positive.")
    rows=[]
    start=train_bars
    while start+test_bars<=len(data):
        test=data.iloc[start:start+test_bars].reset_index(drop=True)
        strat=create_strategy(strategy_name,params)
        # Parameters are supplied from prior research; test segment is not used to fit them.
        result=run_backtest(test,strat.signals(test),config)
        metrics=calculate_metrics(result["equity"],result["trades"],config.periods_per_year)
        rows.append({"train_end":data.iloc[start-1]["timestamp"],"test_start":test.iloc[0]["timestamp"],
                     "test_end":test.iloc[-1]["timestamp"],**metrics})
        start+=step_bars
    return pd.DataFrame(rows)
