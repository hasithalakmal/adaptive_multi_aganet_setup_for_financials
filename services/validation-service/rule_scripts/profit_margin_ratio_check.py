def process(*args):
    if len(args) != 2:
        return {"valid": False, "description": "Expected 2 arguments"}
    profit, turnover = args
    try:
        profit = float(profit)
        turnover = float(turnover)
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    if turnover == 0:
        return {"valid": False, "description": "Turnover cannot be zero"}
    ratio = profit / turnover
    if 0 <= ratio <= 1:
        return {"valid": True, "description": "Profit margin within acceptable range"}
    return {"valid": False, "description": f"Margin {ratio:.2f} out of range (0-1)"}