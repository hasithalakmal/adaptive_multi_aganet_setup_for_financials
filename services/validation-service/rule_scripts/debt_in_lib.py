def process(*args):
    total_debt = args[0]
    total_liab = args[1]
    try:
        valid = float(total_debt) <= float(total_liab)
    except (TypeError, ValueError):
        valid = False
    return {"valid": valid, "description": "Total Debt must be <= Total Liabilities"}