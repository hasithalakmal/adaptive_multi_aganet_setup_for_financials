def process(*args):
    total_debt, total_liab = args
    if total_debt is None or total_liab is None:
        return {"valid": False, "description": "Missing values"}
    try:
        valid = total_debt <= total_liab
        return {"valid": valid, "description": f"Total Debt ({total_debt}M) {" <= " if valid else " > "} Total Liabilities ({total_liab}M)"}
    except TypeError:
        return {"valid": False, "description": "Non-numeric values"}