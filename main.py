import argparse, json
from config import BacktestConfig
from src.data_loader import load_csv
from src.strategies import create_strategy
from src.backtester import run_backtest
from src.performance_metrics import calculate_metrics
from src.report_generator import export_report

def main():
    parser=argparse.ArgumentParser(description="Quant Strategy Autopsy CLI")
    parser.add_argument("--data",required=True)
    parser.add_argument("--timeframe",default="1h")
    parser.add_argument("--market",default="BTCUSDT")
    parser.add_argument("--strategy",choices=["ema","momentum","mean_reversion","breakout","buy_hold"],default="ema")
    parser.add_argument("--capital",type=float,default=100000)
    parser.add_argument("--fee",type=float,default=.0005)
    parser.add_argument("--slippage",type=float,default=.0002)
    parser.add_argument("--output",default="reports/run")
    args=parser.parse_args()
    data,quality=load_csv(args.data,args.timeframe,args.market in ["XAUUSD","NIFTY50"])
    strategy=create_strategy(args.strategy)
    cfg=BacktestConfig(initial_capital=args.capital,fee_rate=args.fee,slippage_rate=args.slippage)
    result=run_backtest(data,strategy.signals(data),cfg)
    metrics=calculate_metrics(result["equity"],result["trades"],cfg.periods_per_year)
    export_report(args.output,metrics,result["trades"],result["equity"],quality)
    print(json.dumps(metrics,indent=2,default=str))
    print(f"Reports saved to {args.output}")

if __name__=="__main__": main()
