def process(ebit_usd_m, gross_profit_usd_m, operating_expenses_usd_m):
    for val in (ebit_usd_m, gross_profit_usd_m, operating_expenses_usd_m):
        if val is None or not isinstance(val, (int, float)) or isinstance(val, bool):
            return {"valid": False, "description": "Non-numeric or missing value"}
    gp = gross_profit_usd_m
    opex = operating_expenses_usd_m
    eps = 1e-6 * max(abs(gp), abs(opex), 1.0)
    if abs(ebit_usd_m - (gp - opex)) > eps:
        return {"valid": False, "description": "EBIT mismatch"}
    return {"valid": True, "description": "OK"}