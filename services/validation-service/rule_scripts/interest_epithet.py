def process(*args):
    v = args[0]
    if v is None:
        valid = False
    else:
        valid = v >= 0
    return {"valid": valid, "description": "interest_expense_m_usd non-negative"}