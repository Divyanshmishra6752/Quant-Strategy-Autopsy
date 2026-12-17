from dataclasses import dataclass

@dataclass
class BacktestConfig:
    initial_capital: float = 100_000.0
    fee_rate: float = 0.0005
    slippage_rate: float = 0.0002
    risk_fraction: float = 0.01
    fixed_quantity: float | None = None
    risk_reward: float = 2.0
    allow_overlap: bool = False
    max_positions: int = 1
    periods_per_year: int = 252 * 24
    conservative_stop_first: bool = True
    market_type: str = "spot"  # spot, futures; options require a separate contract model
