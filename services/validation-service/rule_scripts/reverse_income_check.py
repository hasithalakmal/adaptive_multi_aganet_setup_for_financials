def process(ebit_usd_m, interest_expense_usd_m, pretax_income_usd_m):
    expected = ebit_usd_m - interest_expense_usd_m
    tolerance = max(0.1, 0.01 * abs(expected))
    valid = abs(pretax_income_usd_m - expected) <= tolerance
    return {"valid": valid, "description": f"pretax_income_usd_m ({pretax_income_usd_m}) vs expected ({expected}) with tolerance {tolerance}"}
