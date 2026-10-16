def process(total_debt_usd_m, total_equity_usd_m, total_assets_usd_m):
    try:
        a, b, c = float(total_debt_usd_m), float(total_equity_usd_m), float(total_assets_usd_m)
        if any(x < 0 for x in (a, b, c)):
            return {"valid": False, "description": "Negative values are invalid."}
        rhs = a + b
        if c == 0:
            valid = (rhs == 0) or (rhs / (abs(c) + 1e-9) < 1e-3)
        else:
            valid = abs(rhs - c) <= 0.05 * abs(c) if abs(c) > 0 else (rhs == 0)
        desc = f"Total Debt + Equity ({rhs:.2f}) vs. Total Assets ({c:.2f}): {'OK' if valid else 'MISMATCH'}"
        return {"valid": valid, "description": desc}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric input received."}