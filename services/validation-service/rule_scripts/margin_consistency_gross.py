def process(grossprofit, sales, grossmarginpct):
    try:
        gp = float(grossprofit)
        s = float(sales)
        gm = float(grossmarginpct)
        if s == 0:
            valid = gm == 0
        else:
            valid = abs((gp / s) * 100 - gm) < 1e-6
        return {"valid": valid, "description": "Gross Margin consistent" if valid else "Gross Margin inconsistent"}
    except (ValueError, TypeError, ZeroDivisionError):
        return {"valid": False, "description": "Invalid input"}