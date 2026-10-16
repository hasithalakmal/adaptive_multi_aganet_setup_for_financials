def process(*args):
    interest_expense_usd_m = args[0]
    valid = interest_expense_usd_m is not None and interest_expense_usd_m >= 0
    description = "Interest expense is non-negative" if valid else "Interest expense is negative"
    return {"valid": valid, "description": description}