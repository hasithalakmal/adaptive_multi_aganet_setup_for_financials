def process(*args):
    profit_before_tax, profit_before_interest_tax, finance_costs, profit_after_tax, tax_charge = args
    # Check consistency
    cond1 = abs((profit_before_interest_tax - finance_costs) - profit_before_tax) < 1e-6
    cond2 = abs((profit_before_tax - tax_charge) - profit_after_tax) < 1e-6
    valid = cond1 and cond2
    if not valid:
        desc = "Inconsistent calculations"
    else:
        desc = "All calculations are consistent"
    return {"valid": valid, "description": desc}}
