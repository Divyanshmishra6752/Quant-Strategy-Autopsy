import pandas as pd
from src.performance_metrics import calculate_metrics

def test_metrics_defined_for_simple_curve():
    e=pd.DataFrame({"equity":[100,110,105,120],"open_positions":[0,1,1,0]})
    t=pd.DataFrame({"net_pnl":[10,-5,15],"bars_held":[1,2,3]})
    m=calculate_metrics(e,t,4)
    assert m["number_of_trades"]==3
    assert m["max_drawdown"]<0
    assert 0<=m["win_rate"]<=1
