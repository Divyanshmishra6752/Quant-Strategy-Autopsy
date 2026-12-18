from src.ui_theme import apply_terminal_theme
import streamlit as st
import pandas as pd
import tempfile, os
from config import BacktestConfig
from src.data_loader import load_excel
from src.strategies import create_strategy
from src.backtester import run_backtest
from src.performance_metrics import calculate_metrics
from src.regime_analysis import classify_regimes
from src.monte_carlo import simulate_trade_bootstrap
from src.visualization import equity_chart, drawdown_chart, monthly_returns
from src.report_generator import export_report
from src.annualization import periods_per_year

st.set_page_config(page_title='Quant Strategy Autopsy',page_icon='📊',layout='wide')
apply_terminal_theme()
st.markdown("""
<div class="terminal-header">
    <h1>📊 QUANT STRATEGY AUTOPSY</h1>
    <p>
        MULTI-MARKET QUANTITATIVE RESEARCH |
        STRATEGY ROBUSTNESS |
        FAILURE DETECTION
    </p>
    <p>
        Research Terminal • BTCUSDT • ETHUSDT • XAUUSD • NIFTY 50
    </p>
</div>
""", unsafe_allow_html=True)
def show_trade_signal(signal):

    if str(signal).upper() == "BUY":
        st.success("🟢 BUY SIGNAL")

    elif str(signal).upper() == "SELL":
        st.error("🔴 SELL SIGNAL")

    else:
        st.info("⚪ NO SIGNAL")
st.markdown('### RESEARCH WORKSPACE  /  STRATEGY DIAGNOSTICS')
st.caption('SYSTEM STATUS: READY  •  MULTI-MARKET RESEARCH  •  BACKTEST / RISK / ROBUSTNESS')
st.markdown('Upload an Excel workbook of historical OHLCV candles. Research will not run until a dataset is supplied. Configure single or combined strategies and execution costs.')
STRATS=['EMA Crossover','Momentum','Mean Reversion','Breakout','SMC','Order Flow','Buy & Hold']
with st.sidebar:
    st.header('Research Setup')
    market=st.selectbox('Market',['BTCUSDT','ETHUSDT','XAUUSD','NIFTY50'])
    timeframe=st.selectbox('Timeframe',['15min','1h','4h','1d'])
    upload=st.file_uploader('Required: upload historical candle Excel',type=['xlsx','xls'])
    path=st.text_input('Or enter local Excel workbook path (optional)','')
    st.caption('Required worksheet columns: timestamp, open, high, low, close, volume. First worksheet is used. No sample data is backtested automatically.')
    mode=st.radio('Research mode',['Single strategy','Combine two strategies'])
    strategy_name=st.selectbox('Strategy A',STRATS)
    strategy_b=st.selectbox('Strategy B',STRATS,index=4,disabled=mode!='Combine two strategies')
    combine_rule=st.radio('Combination rule',['Both agree (AND)','Either signals (OR)'],disabled=mode!='Combine two strategies',horizontal=True)
    st.subheader('Strategy settings — A')
    params={}
    if strategy_name=='EMA Crossover': params={'fast':st.number_input('EMA A fast',2,100,9),'slow':st.number_input('EMA A slow',3,200,21)}
    elif strategy_name=='Momentum': params={'lookback':st.number_input('Momentum A lookback',2,200,20),'threshold':st.number_input('Momentum A threshold',0.0,1.0,0.0,step=.001)}
    elif strategy_name=='Mean Reversion': params={'mode':st.selectbox('Mean reversion A',['rsi','zscore']),'period':st.number_input('RSI period',2,100,14),'oversold':st.number_input('RSI oversold',1,49,30),'overbought':st.number_input('RSI overbought',51,99,70),'window':20,'entry_z':2.0}
    elif strategy_name=='SMC':
        params={'swing_length':st.number_input('Swing lookback',2,30,5),'ob_search':st.number_input('Order Block search bars',2,30,10),'use_bos':st.checkbox('Break of Structure (BOS)',True),'use_sweep':st.checkbox('Liquidity Sweep',True),'use_fvg':st.checkbox('Fair Value Gap confirmation',False),'use_order_block':st.checkbox('Order Block confirmation',False)}
        st.markdown('**SMC components (toggle individually):**\n- **BOS:** close breaks prior rolling swing high/low.\n- **CHOCH:** first opposite-direction structure break after a directional state (currently represented through BOS reversal; see methodology).\n- **Liquidity Sweep:** wick crosses previous extreme, candle closes back inside.\n- **FVG:** 3-candle gap (bull: current low above high two bars ago; bear: current high below low two bars ago).\n- **Order Block:** prior opposite candle within search window before a break; simplified OHLC rule.\n- **Premium/Discount:** midpoint of rolling range can be used as location filter in future refinement.\nThese are reproducible candle-based definitions, not tick/order-book SMC.')
    elif strategy_name=='Order Flow': params={'threshold':st.number_input('Flow threshold',.01,5.0,.25,step=.05),'volume_window':st.number_input('Relative volume window',2,200,20)}
    elif strategy_name=='Breakout': params={'lookback':st.number_input('Breakout lookback',2,200,20)}
    if mode=='Combine two strategies':
        st.subheader('Strategy settings — B')
        b_params={}
        if strategy_b=='EMA Crossover': b_params={'fast':st.number_input('Strategy B fast EMA',2,100,9),'slow':st.number_input('Strategy B slow EMA',3,200,21)}
        elif strategy_b=='Momentum': b_params={'lookback':st.number_input('Strategy B momentum lookback',2,200,20),'threshold':0.0}
        elif strategy_b=='SMC': b_params={'swing_length':st.number_input('Strategy B SMC swing lookback',2,30,5),'ob_search':10,'use_bos':True,'use_sweep':True,'use_fvg':False,'use_order_block':False}
        elif strategy_b=='Order Flow': b_params={'threshold':.25,'volume_window':20}
        elif strategy_b=='Breakout': b_params={'lookback':20}
        elif strategy_b=='Mean Reversion': b_params={'period':14,'oversold':30,'overbought':70,'mode':'rsi'}
        else: b_params={}
    else: b_params={}
    capital=st.number_input('Initial capital',100.0,100000000.0,100000.0)
    fee=st.number_input('Fee rate (decimal)',0.0,.05,.0005,format='%.5f'); slip=st.number_input('Slippage rate (decimal)',0.0,.05,.0002,format='%.5f')
    risk=st.number_input('Risk fraction',.001,.1,.01)
    st.subheader('Currency display / conversion')
    base_currency=st.selectbox('Account/report currency',['USD','INR'])
    instrument_currency='INR' if market=='NIFTY50' else 'USD'
    fx_rate=st.number_input(f'{instrument_currency} to {base_currency} conversion rate',min_value=.0001,value=83.0 if instrument_currency=='USD' and base_currency=='INR' else 1.0,help='Manual display conversion only; backtest calculations remain in instrument currency. Set 1 if currencies match.')
    run=st.button('🚀 RUN BACKTEST',type='primary',use_container_width=True)

if run:
  try:
    if not upload and not path.strip():
      raise ValueError('Please upload a historical candle Excel workbook or provide a valid local .xlsx/.xls path. Backtest is blocked without data.')
    if upload:
      with tempfile.NamedTemporaryFile(delete=False,suffix='.xlsx') as tmp: tmp.write(upload.getvalue()); excel_path=tmp.name
    else: excel_path=path.strip()
    try: data,quality=load_excel(excel_path,timeframe,market in ['XAUUSD','NIFTY50'])
    finally:
      if upload and os.path.exists(excel_path): os.unlink(excel_path)
    a=create_strategy(strategy_name,params).signals(data)
    if mode=='Combine two strategies':
      defaults={'EMA Crossover':{'fast':9,'slow':21},'Momentum':{'lookback':20},'Breakout':{'lookback':20},'Mean Reversion':{'period':14,'oversold':30,'overbought':70},'SMC':{'swing_length':5,'ob_search':10,'use_bos':True,'use_sweep':True,'use_fvg':False,'use_order_block':False},'Order Flow':{'threshold':.25,'volume_window':20},'Buy & Hold':{}}
      bparams=b_params if b_params else defaults[strategy_b]
      b=create_strategy(strategy_b,bparams).signals(data)
      if combine_rule.startswith('Both'): signals=pd.Series(0,index=data.index); signals[(a==b)&(a!=0)]=a[(a==b)&(a!=0)]
      else: signals=a.where(a!=0,b)
      title=f'{strategy_name} + {strategy_b} ({combine_rule})'
    else: signals=a; title=strategy_name
    cfg=BacktestConfig(initial_capital=capital,fee_rate=fee,slippage_rate=slip,risk_fraction=risk,periods_per_year=periods_per_year(timeframe,market))
    result=run_backtest(data,signals,cfg); trades=result['trades']; equity=result['equity']; metrics=calculate_metrics(equity,trades,cfg.periods_per_year)
    st.header(f'📌 Results: {title}')
    st.caption(f'Instrument currency: {instrument_currency}. Backtest P&L is calculated in instrument currency; converted display/report estimate uses {base_currency} at manually entered rate {fx_rate:g}. This is not a live FX quote.')
    cols=st.columns(4); cols[0].metric('Total Return',f"{metrics['total_return']:.2%}"); cols[1].metric(f'Net P&L ({instrument_currency})',f"{metrics['net_profit']:,.2f}"); cols[2].metric('Profit Factor',f"{metrics['profit_factor']:.2f}" if pd.notna(metrics['profit_factor']) else 'N/A'); cols[3].metric('Max Drawdown',f"{metrics['max_drawdown']:.2%}")
    if len(trades)<30: st.warning(f"Only {len(trades)} closed trades: sample is too small for a strong profitability conclusion.")
    if metrics['total_return']>0 and metrics['profit_factor']>1 and len(trades)>=30: st.success('Historical result: positive net return and profit factor above 1 with at least 30 trades. This is NOT proof of future profitability; validate out-of-sample.')
    elif metrics['total_return']>0: st.warning('Historical return is positive, but one or more robustness/sample criteria are not met. Do not conclude the strategy is profitable yet.')
    else: st.error('Historical backtest is not profitable after configured costs (or return is non-positive).')
    st.caption('Profitability label refers only to this uploaded historical sample and selected assumptions. No out-of-sample validation is performed automatically here.')
    st.subheader('Performance metrics'); st.dataframe(pd.DataFrame([metrics]),use_container_width=True)
    st.metric(f'Estimated Net P&L in {base_currency}',f"{metrics['net_profit']*fx_rate:,.2f} {base_currency}")
    c1,c2=st.columns(2); c1.plotly_chart(equity_chart(equity),use_container_width=True); c2.plotly_chart(drawdown_chart(equity),use_container_width=True)
    st.plotly_chart(monthly_returns(equity),use_container_width=True)
    st.subheader('Trade log'); st.dataframe(trades,use_container_width=True)
    st.subheader('Dataset quality'); st.json(quality)
    st.subheader('Market regimes'); st.dataframe(classify_regimes(data),use_container_width=True)
    if len(trades)>=2:
      mc=simulate_trade_bootstrap(trades,capital); st.metric('Bootstrap probability of capital loss',f"{mc['probability_capital_loss']:.1%}"); st.metric('Probability of 30% drawdown',f"{mc['probability_severe_drawdown']:.1%}")
    export_report('reports/dashboard',metrics,trades,equity,quality)
    st.success('Excel and CSV report saved to reports/dashboard')
  except Exception as e: st.error(f'Research run failed: {e}')
else:
  st.warning('Backtest is disabled until you upload an Excel candle workbook or provide a valid local Excel path. Configure a strategy or strategy pair after supplying data.')
