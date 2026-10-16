def process(inventories, trade_receivables, other_current_assets, cash, total):
    try:
        val = float(inventories) + float(trade_receivables) + float(other_current_assets) + float(cash)
        tol = max(1.0, abs(val) * 0.005)
        valid = abs(val - float(total)) <= tol
        return {"valid": valid, "description": "Current assets sum check"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric input for current assets"}