import numpy as np
import pandas as pd

class Strategy:
    def __init__(self, name, params=None):
        self.name, self.params = name, params or {}
    def signals(self, data):
        p = self.params
        c, h, l, v = data.close, data.high, data.low, data.volume
        out = pd.Series(0, index=data.index, dtype=int)
        name = self.name.lower().replace("&", "").replace(" ", "_")
        if name in {"ema", "ema_crossover", "ema_crossover"}:
            fast, slow = int(p.get("fast",9)), int(p.get("slow",21))
            if fast >= slow: raise ValueError("Fast EMA must be smaller than slow EMA.")
            f, s = c.ewm(span=fast, adjust=False).mean(), c.ewm(span=slow, adjust=False).mean()
            out[f > s], out[f < s] = 1, -1
        elif name == "momentum":
            mom = c.pct_change(int(p.get("lookback",20)))
            threshold = float(p.get("threshold",0.0))
            out[mom > threshold], out[mom < -threshold] = 1, -1
        elif name == "mean_reversion":
            period = int(p.get("period",14))
            if p.get("mode","rsi") == "zscore":
                mean, std = c.rolling(int(p.get("window",20))).mean(), c.rolling(int(p.get("window",20))).std()
                z = (c-mean)/std.replace(0,np.nan)
                entry = float(p.get("entry_z",2))
                out[z < -entry], out[z > entry] = 1, -1
            else:
                delta = c.diff()
                gain = delta.clip(lower=0).ewm(alpha=1/period, adjust=False).mean()
                loss = (-delta.clip(upper=0)).ewm(alpha=1/period, adjust=False).mean()
                rs = gain / loss.replace(0,np.nan)
                rsi = 100 - 100/(1+rs)
                out[rsi < float(p.get("oversold",30))] = 1
                out[rsi > float(p.get("overbought",70))] = -1
        elif name == "breakout":
            n = int(p.get("lookback",20))
            upper, lower = h.shift(1).rolling(n).max(), l.shift(1).rolling(n).min()
            out[c > upper], out[c < lower] = 1, -1
        elif name == "smc":
            n = int(p.get("swing_length",5))
            prior_hi, prior_lo = h.shift(1).rolling(n).max(), l.shift(1).rolling(n).min()
            bos_up, bos_dn = c > prior_hi, c < prior_lo
            sweep_up = (l < prior_lo) & (c > prior_lo)
            sweep_dn = (h > prior_hi) & (c < prior_hi)
            bull_fvg = l > h.shift(2)
            bear_fvg = h < l.shift(2)
            long_ok = pd.Series(False,index=data.index)
            short_ok = pd.Series(False,index=data.index)
            enabled = False
            if p.get("use_bos",True): long_ok |= bos_up; short_ok |= bos_dn; enabled=True
            if p.get("use_sweep",True): long_ok |= sweep_up; short_ok |= sweep_dn; enabled=True
            if p.get("use_fvg",False): long_ok |= bull_fvg; short_ok |= bear_fvg; enabled=True
            # Explicitly a candle-rule approximation; no true order-book flow is inferred.
            if not enabled: long_ok, short_ok = bos_up, bos_dn
            out[long_ok], out[short_ok] = 1, -1
        elif name == "order_flow":
            window = int(p.get("volume_window",20))
            relvol = v / v.rolling(window).mean().replace(0,np.nan)
            candle_location = ((c-l) - (h-c)) / (h-l).replace(0,np.nan)
            threshold = float(p.get("threshold",.25))
            out[(relvol >= 1) & (candle_location > threshold)] = 1
            out[(relvol >= 1) & (candle_location < -threshold)] = -1
        elif name in {"buy_hold","buy__hold"}:
            out[:] = 1
        else:
            raise ValueError(f"Unknown strategy: {self.name}")
        return out.fillna(0).astype(int)

def create_strategy(name, params=None):
    aliases = {
        "EMA Crossover":"ema_crossover", "Momentum":"momentum",
        "Mean Reversion":"mean_reversion", "Breakout":"breakout",
        "SMC":"smc", "Order Flow":"order_flow", "Buy & Hold":"buy_hold"
    }
    return Strategy(aliases.get(name,name), params)
