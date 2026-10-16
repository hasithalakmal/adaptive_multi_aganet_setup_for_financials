def process(long_term_debt, short_term_debt, total_liabilities):
    valid = True
    desc = "OK"
    if not all(isinstance(x, (int, float)) for x in [long_term_debt, short_term_debt, total_liabilities]):
        valid = False
        desc = "All fields must be numeric"
    else:
        debt_sum = long_term_debt + short_term_debt
        if debt_sum < 0: negative_debt = True else: negative_debt = False
        if negative_debt or debt_sum > total_liabilities + 1e-9:
            valid = False
            desc = "Debt sum must be non-negative and not exceed total liabilities"
    return {"valid": valid, "description": desc}