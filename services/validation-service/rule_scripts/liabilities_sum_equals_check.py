def process(*args):
    total_liabilities, long_term_debt, short_term_debt, current_liabilities = args
    try:
        total = float(total_liabilities)
        lt = float(long_term_debt)
        st = float(short_term_debt)
        cur = float(current_liabilities)
    except Exception:
        return {"valid": False, "description": "Non-numeric values"}
    if abs(total - (lt + st + cur)) < 1e-6:
        return {"valid": True, "description": "Sum matches"}
    return {"valid": False, "description": "Sum does not match"}}
