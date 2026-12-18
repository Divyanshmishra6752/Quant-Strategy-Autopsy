def quantity_for_risk(equity: float, entry: float, stop: float,
                      risk_fraction: float, fixed_quantity: float | None = None) -> float:
    if fixed_quantity is not None:
        return max(0.0, float(fixed_quantity))
    risk_per_unit = abs(entry - stop)
    if risk_per_unit <= 0 or entry <= 0:
        return 0.0
    return max(0.0, equity * risk_fraction / risk_per_unit)
