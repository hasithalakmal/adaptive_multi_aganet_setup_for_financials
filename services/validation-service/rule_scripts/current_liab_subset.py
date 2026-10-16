def process(current_liabilities_usd_m, total_liabilities_usd_m):
    if current_liabilities_usd_m is None or total_liabilities_usd_m is None:
        return {"valid": False, "description": "Missing input values"}
    if current_liabilities_usd_m > total_liabilities_usd_m:
        return {"valid": False, "description": "Current liabilities exceed total liabilities"}
    return {"valid": True, "description": "Current liabilities within total liabilities"}