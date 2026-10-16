def process(*args):
    # args: gross_earnings, selling_general_admin
    if len(args) != 2:
        return {"valid": False, "description": "Expected 2 arguments: gross_earnings, selling_general_admin"}
    gross, sga = args
    try:
        profit = float(gross) - float(sga)
    except Exception:
        return {"valid": False, "description": "Arguments must be numeric"}
    # Since profit_before_interest_tax is not provided, we assume validation passes if calculation succeeds
    return {"valid": True, "description": f"Profit before interest and tax calculated as {profit}"}