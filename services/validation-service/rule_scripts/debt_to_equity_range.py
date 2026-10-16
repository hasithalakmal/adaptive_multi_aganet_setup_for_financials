def process(*args):
    try:
        short, long, equity = args
        total_debt = float(short) + float(long)
        equity = float(equity)
        if equity == 0:
            return {"valid": False, "description": "Equity cannot be zero"}
        ratio = total_debt / equity
        if 0 <= ratio <= 5:
            return {"valid": True, "description": f"Debt-to-equity ratio {ratio:.2f} within acceptable range"}
        return {"valid": False, "description": f"Debt-to-equity ratio {ratio:.2f} outside realistic range (0‑5)"}
    except Exception as e:
        return {"valid": False, "description": f"Invalid input: {e}"}