def process(*args):
    shareholders_equity, total_liabilities, total_assets = args
    try:
        equity = float(shareholders_equity)
        liabilities = float(total_liabilities)
        assets = float(total_assets)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric input"}

    balance = equity + liabilities
    valid = abs(balance - assets) <= 0.01
    desc = (f"Equity ({equity}) + Liabilities ({liabilities}) = {balance}, "
            f"Total Assets = {assets}, Difference = {balance - assets:.4f}")
    return {"valid": valid, "description": desc}