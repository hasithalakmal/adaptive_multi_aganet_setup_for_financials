def process(*args):
    total_liabilities, equity, total_assets = args[0], args[1], args[2]
    value = total_liabilities + equity
    error = abs(value - total_assets)
    valid = error <= 0.05 * abs(total_assets)
    return {"valid": valid, "description": f"Liabilities+Equity={value:.2f}, Assets={total_assets:.2f}, Diff={error:.2f}", "reason": "", "fields": []}