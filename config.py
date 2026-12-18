from dataclasses import dataclass
from typing import Optional

@dataclass
class BacktestConfig:
    initial_capital: float = 100_000.0
    fee_rate: float = 0.0005
    slippage_rate: float = 0.0002
    risk_fraction: float = 0.01
    fixed_quantity: Optional[float] = None
    risk_reward: float = 2.0
    allow_overlap: bool = False
    max_positions: int = 1
    # Set from market + timeframe at runtime; never assume 252*24 for every asset.
    periods_per_year: int = 252
    conservative_stop_first: bool = True
    market_type: str = "spot"
    stop_atr_multiple: float = 2.0
    atr_period: int = 14
    max_leverage: float = 1.0
