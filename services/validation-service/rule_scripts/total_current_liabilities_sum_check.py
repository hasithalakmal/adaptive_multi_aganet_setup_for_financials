def process(*args):
    if len(args) != 3:
        return {"valid": False, "description": "Expected 3 arguments: short_term_borrowings, trade_payables, other_current_liabilities"}
    try:
        s = sum(float(x) for x in args)
    except Exception:
        return {"valid": False, "description": "All inputs must be numeric"}
    return {"valid": True, "description": f"Computed sum of current liabilities = {s}"}
