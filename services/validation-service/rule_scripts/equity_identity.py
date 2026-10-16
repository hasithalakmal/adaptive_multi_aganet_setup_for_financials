def process(total_assets_usd_m, total_liabilities_usd_m, total_equity_usd_m):
    if not all(isinstance(v, (int, float)) for v in [total_assets_usd_m, total_liabilities_usd_m, total_equity_usd_m]):
        return {"valid": False, "description": "All fields must be numeric"}
    expected = total_liabilities_usd_m + total_equity_usd_m
    if abs(total_assets_usd_m - expected) > 0.01:
        return {"valid": False, "description": f"Assets ({total_assets_usd_m}) != Liabilities + Equity ({expected})"}
    return {"valid": True, "description": "Assets equal liabilities plus equity"}