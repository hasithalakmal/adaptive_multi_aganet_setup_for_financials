def process(total_assets_usd_m, total_liabilities_usd_m, total_equity_usd_m):
    if total_equity_usd_m is not None and total_equity_usd_m <= 0:
        return {"valid": False, "description": "Total equity is not positive."}
    if all(x is not None for x in (total_assets_usd_m, total_liabilities_usd_m, total_equity_usd_m)):
        if abs((total_liabilities_usd_m + total_equity_usd_m) - total_assets_usd_m) > 1e-6:
            return {"valid": False, "description": "Total assets do not equal total liabilities plus total equity."}
    else:
        return {"valid": False, "description": "Missing required values for balance sheet check."}
    return {"valid": True, "description": "Equity is positive and balance sheet reconciles."}
