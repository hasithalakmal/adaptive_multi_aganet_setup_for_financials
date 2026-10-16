def process(profit_before_interest_tax, finance_costs, profit_before_tax):
    try:
        pbit = float(profit_before_interest_tax)
        fc = float(finance_costs)
        pbt = float(profit_before_tax)
        expected = pbit - fc
        valid = abs(expected - pbt) < 1e-6
    except (ValueError, TypeError):
        valid = False
    return {"valid": valid, "description": "PBIT - finance_costs should equal PBT"}