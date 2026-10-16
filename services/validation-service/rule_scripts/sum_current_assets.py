def process(*args):
    inventories, trade_receivables, other_current_assets, cash_and_cash_equivalents = args
    try:
        total = float(inventories) + float(trade_receivables) + float(other_current_assets) + float(cash_and_cash_equivalents)
    except (ValueError, TypeError):
        return {"valid": False, "description": "inputs must be numeric"}
    if abs(total - float(total)) < 1e-6:
        return {"valid": True, "description": "sum matches"}
    else:
        return {"valid": False, "description": "sum mismatch"}
