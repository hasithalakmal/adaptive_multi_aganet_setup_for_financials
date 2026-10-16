def process(*args):
    total_debt, cash = args
    valid = (total_debt is not None and cash is not None and
             total_debt >= 0 and cash >= 0)
    return {"valid": valid, "description": "Debt and cash non-negative"}
