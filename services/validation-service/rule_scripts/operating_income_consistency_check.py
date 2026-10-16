def process(operating_income, gross_profit, sga, rd_expense):
    try:
        oi, gp, s, r = map(float, [operating_income, gross_profit, sga, rd_expense])
        calc = gp - s - r
        diff = abs(calc - oi) / max(abs(calc), 1) if abs(calc) > 0 else abs(calc)
        valid = 0 <= diff <= 3
    except (TypeError, ValueError, ZeroDivisionError):
        valid = False
    return {"valid": valid, "description": "operating_income ≈ gross_profit - sga - rd_expense"}