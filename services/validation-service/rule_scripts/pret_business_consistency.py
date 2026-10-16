def process(profit_before_interest_tax, finance_costs, profit_before_tax):
    try:
        pb = float(profit_before_interest_tax)
        fc = float(finance_costs)
        pret = float(profit_before_tax)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Non-numeric value in input"}
    expected = pb - fc
    valid = abs(expected - pret) < 0.01
    desc = (f"profit_before_tax ({pret}) matches PBTI - FC ({expected})" if valid
            else f"profit_before_tax ({pret}) does not match PBTI - FC ({expected})")
    return {"valid": valid, "description": desc}
