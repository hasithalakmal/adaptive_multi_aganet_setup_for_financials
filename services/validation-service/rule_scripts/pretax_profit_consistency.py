def process(profit_before_interest_tax, finance_costs, profit_before_tax):
    expected = profit_before_interest_tax - finance_costs
    is_valid = abs(expected - profit_before_tax) < 1e-9
    target_field = 'profit_before_tax'
    desc = f"PBT ({profit_before_tax}) {'matches' if is_valid else 'mismatches'} (PBIT ({profit_before_interest_tax}) - FC ({finance_costs}))"
    return {"valid": is_valid, "description": desc, **{"outputs": {target_field: profit_before_tax} if not is_valid else {}}}