def process(*args):
    if len(args) != 2:
        return {"valid": False, "description": "Expected 2 arguments: total_liabilities_m_usd, equity_m_usd"}
    total, equity = args
    try:
        total = float(total)
        equity = float(equity)
    except Exception:
        return {"valid": False, "description": "Both inputs must be numeric"}
    if equity == 0:
        return {"valid": False, "description": "Equity cannot be zero (division by zero)"}
    ratio = total / equity
    if 0 <= ratio <= 5:
        return {"valid": True, "description": f"Ratio {ratio:.2f} within acceptable range (0‑5)"}
    else:
        return {"valid": False, "description": f"Ratio {ratio:.2f} out of acceptable range (0‑5)"}