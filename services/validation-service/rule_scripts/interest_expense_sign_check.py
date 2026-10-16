def process(*args):
    # args: interest_expense_m_usd
    try:
        val = float(args[0])
    except Exception:
        return {"valid": False, "description": "Invalid numeric value"}
    if val < 0:
        return {"valid": False, "description": "interest_expense_m_usd must be non‑negative"}
    return {"valid": True, "description": "Valid"}