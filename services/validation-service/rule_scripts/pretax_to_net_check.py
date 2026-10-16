def process(*args):
    pretax_income_usd_m, tax_expense_usd_m, net_income_usd_m = args
    if any(not isinstance(x, (int, float)) or x is None for x in (pretax_income_usd_m, tax_expense_usd_m, net_income_usd_m)):
        return {"valid": False, "description": "Invalid input types"}
    expected_net = pretax_income_usd_m - tax_expense_usd_m
    is_close = abs(expected_net - net_income_usd_m) <= 0.999
    return {
        "valid": is_close,
        "description": f"Check passed: {pretax_income_usd_m:.2f} - {tax_expense_usd_m:.2f} = {expected_net:.2f}" if is_close else f"Mismatch: {expected_net:.2f} vs {net_income_usd_m:.2f}"
    }