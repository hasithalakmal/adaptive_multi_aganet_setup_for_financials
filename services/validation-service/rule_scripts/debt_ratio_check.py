def process(total_debt_usd_m, total_equity_usd_m):
    if total_debt_usd_m is None or total_equity_usd_m is None:
        return {"valid": False, "description": "Missing total debt or equity value"}
    if not (isinstance(total_debt_usd_m, (int, float)) and isinstance(total_equity_usd_m, (int, float))):
        return {"valid": False, "description": "Total debt and equity must be numeric values"}
    if total_equity_usd_m == 0:
        return {"valid": True, "description": "Total equity is zero, debt-to-equity ratio is undefined but values are present"}
    if total_equity_usd_m < 0 or total_debt_usd_m < 0:
        return {"valid": True, "description": "Total debt and equity are present; ratio can be derived"}
    return {"valid": True, "description": "Total debt and equity are valid; debt-to-equity ratio is " + str(round(total_debt_usd_m / total_equity_usd_m, 4))}