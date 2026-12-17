from dataclasses import dataclass
import pandas as pd
import numpy as np
from .indicators import ema, rsi, rolling_zscore

@dataclass
class Strategy:
    name: str
    params: dict

    def signals(self, data: pd.DataFrame) -> pd.Series:
        c, p = data['close'], self.params
        out = pd.Series(0, index=data.index, dtype=int)
        if self.name == 'ema':
            fast, slow = int(p.get('fast', 9)), int(p.get('slow', 21))
            if fast >= slow: raise ValueError('Fast EMA must be less than Slow EMA.')
            a, b = ema(c, fast), ema(c, slow)
            out[(a > b) & (a.shift(1) <= b.shift(1))] = 1
            out[(a < b) & (a.shift(1) >= b.shift(1))] = -1
        elif self.name == 'momentum':
            n, th = int(p.get('lookback',20)), float(p.get('threshold',0))
            m=c.pct_change(n); out[m>th]=1; out[m< -th]=-1
        elif self.name == 'mean_reversion':
            if p.get('mode','rsi')=='zscore':
                z=rolling_zscore(c,int(p.get('window',20))); e=float(p.get('entry_z',2))
                out[z< -e]=1; out[z>e]=-1
            else:
                x=rsi(c,int(p.get('period',14))); out[x<float(p.get('oversold',30))]=1; out[x>float(p.get('overbought',70))]=-1
        elif self.name == 'breakout':
            n=int(p.get('lookback',20)); hi=data.high.shift(1).rolling(n).max(); lo=data.low.shift(1).rolling(n).min()
            out[c>hi]=1; out[c<lo]=-1
        elif self.name == 'buy_hold':
            if len(out): out.iloc[0]=1
        elif self.name == 'smc':
            # Explicit OHLC-only SMC rules; all swing references exclude current bar.
            n=int(p.get('swing_length',5)); ob_window=int(p.get('ob_search',10))
            prior_high=data.high.shift(1).rolling(n).max(); prior_low=data.low.shift(1).rolling(n).min()
            bullish_bos=c>prior_high; bearish_bos=c<prior_low
            bullish_sweep=(data.low<prior_low)&(c>prior_low)
            bearish_sweep=(data.high>prior_high)&(c<prior_high)
            # Three-candle FVG: current low > high two bars back / current high < low two bars back.
            bull_fvg=data.low>data.high.shift(2); bear_fvg=data.high<data.low.shift(2)
            # Order-block proxy: prior opposite candle found in lookback before structure break.
            prior_bear=(data.close<data.open).shift(1).rolling(ob_window).max().fillna(0).astype(bool)
            prior_bull=(data.close>data.open).shift(1).rolling(ob_window).max().fillna(0).astype(bool)
            use_bos=p.get('use_bos',True); use_sweep=p.get('use_sweep',True); use_fvg=p.get('use_fvg',False); use_ob=p.get('use_order_block',False)
            bull=(bullish_bos if use_bos else pd.Series(False,index=data.index)) | (bullish_sweep if use_sweep else pd.Series(False,index=data.index))
            bear=(bearish_bos if use_bos else pd.Series(False,index=data.index)) | (bearish_sweep if use_sweep else pd.Series(False,index=data.index))
            if use_fvg: bull &= bull_fvg; bear &= bear_fvg
            if use_ob: bull &= prior_bear; bear &= prior_bull
            out[bull & (c>data.open)]=1; out[bear & (c<data.open)]=-1
        elif self.name == 'order_flow':
            rng=(data.high-data.low).replace(0,np.nan); loc=(c-data.low)/rng
            volavg=data.volume.rolling(int(p.get('volume_window',20))).mean().replace(0,np.nan)
            score=(2*loc-1)*(data.volume/volavg); th=float(p.get('threshold',.25))
            out[score>th]=1; out[score< -th]=-1
        else: raise ValueError(f'Unknown strategy: {self.name}')
        return out.fillna(0)

def create_strategy(name: str, params: dict | None = None) -> Strategy:
    aliases={'EMA Crossover':'ema','Momentum':'momentum','Mean Reversion':'mean_reversion','Breakout':'breakout','Buy & Hold':'buy_hold','SMC':'smc','Order Flow':'order_flow'}
    return Strategy(aliases.get(name,name.lower()),params or {})
