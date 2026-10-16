def process(net_income_usd_m, total_equity_usd_m):
    if total_equity_usd_m is None or total_equity_usd_m == 0:
        return {"valid": False, "description": "Total equity is missing or zero, cannot calculate ROE"}
    net = float(net_income_usd_m) if net_income_usd_m is not None else 0
    equity = float(total_equity_usd_m)
    roe = net / equity
    if roe < -1 or roe > 5:
        return {"valid": False, "description": f"ROE of {roe:.4f} is outside reasonable range [-1, 5], possible data error"}
    return {"valid": True, "description": f"ROE of {roe:.4f} is within reasonable range [-1, 5]"}