from dataclasses import dataclass

@dataclass
class ExecutionModel:
    fee_rate: float = 0.0005
    slippage_rate: float = 0.0002

    def fill_price(self, price: float, side: int, is_entry: bool) -> float:
        # side=+1 long, -1 short. Adverse slippage: buy higher, sell lower.
        direction = side if is_entry else -side
        return price * (1 + direction * self.slippage_rate)

    def fee(self, notional: float) -> float:
        return abs(notional) * self.fee_rate
