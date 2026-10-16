def process(profit_before_interest_tax, finance_costs, profit_before_tax):
    if profit_before_interest_tax is None or finance_costs is None or profit_before_tax is None:
        return {"valid": False, "description": "One or more input fields are None"}
    try:
        expected = profit_before_interest_tax - finance_costs
        valid = abs(expected - profit_before_tax) < 0.01
        desc = f"PBT check: {profit_before_interest_tax} - {finance_costs} = {expected} vs actual {profit_before_tax}"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": f"Calculation error: {e}"}