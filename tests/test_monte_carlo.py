import pandas as pd
from src.monte_carlo import simulate_trade_bootstrap

def test_mc_reproducible():
    t=pd.DataFrame({"net_pnl":[10,-5,8,-3]})
    a=simulate_trade_bootstrap(t,100,100,7)
    b=simulate_trade_bootstrap(t,100,100,7)
    assert (a["final_equity"]==b["final_equity"]).all()
