def process(*args):
    try:
        cash, liabilities = args
        cash = float(cash)
        liabilities = float(liabilities)
    except Exception:
        return {"valid": False, "description": "Invalid numeric inputs"}
    if liabilities == 0:
        valid = cash >= 0
    else:
        valid = cash >= 0.2 * liabilities
    desc = "cash >= 20% of current liabilities" if valid else "cash less than 20% of current liabilities"
    return {"valid": valid, "description": desc}