import itertools
import pandas as pd
from config import BacktestConfig
from .strategies import create_strategy
from .backtester import run_backtest
from .performance_metrics import calculate_metrics

def parameter_grid(data, strategy_name, grid: dict[str,list], config: BacktestConfig):
    rows=[]
    keys=list(grid)
    for values in itertools.product(*(grid[k] for k in keys)):
        params=dict(zip(keys,values))
        try:
            strategy=create_strategy(strategy_name,params)
            result=run_backtest(data,strategy.signals(data),config)
            metrics=calculate_metrics(result["equity"],result["trades"],config.periods_per_year)
            rows.append({**params,**metrics})
        except (ValueError,ZeroDivisionError) as exc:
            rows.append({**params,"error":str(exc)})
    return pd.DataFrame(rows)
