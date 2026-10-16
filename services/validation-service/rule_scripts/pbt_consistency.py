def process(profit_before_interest_tax, finance_costs, profit_before_tax):
    try:
        pbit = float(profit_before_interest_tax)
        fc = float(finance_costs)
        pbt = float(profit_before_tax)
        expected = pbit - fc
        valid = abs(expected - pbt) < 0.01
        desc = "PBT is consistent" if valid else f"PBT inconsistent: expected {expected:.2f}, got {pbt:.2f}"
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric input"}