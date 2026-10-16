def process(gross_profit_usd_m, operating_expenses_usd_m, ebitda_usd_m):
    try:
        gp = float(gross_profit_usd_m)
        opex = float(operating_expenses_usd_m)
        ebitda = float(ebitda_usd_m)
        expected = gp - opex
        diff = abs(expected - ebitda)
        valid = diff <= 0.01
        description = f"EBITDA ({ebitda}) vs Gross Profit - OpEx ({expected}): diff={diff:.6f}"
        return {"valid": valid, "description": description}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric inputs"}