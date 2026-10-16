def process(*args):
    l, s, t = args
    if None in (l, s, t):
        return {"valid": True, "description": "Skipped due to missing data"}
    try:
        l, s, t = float(l), float(s), float(t)
    except:
        return {"valid": False, "description": "Non-numeric debt values"}
    if s == 0:
        return {"valid": True, "description": "Skipped due to zero short-term debt"}
    if l + s <= t:
        return {"valid": True, "description": "Debt components are consistent with total liabilities"}
    else:
        return {"valid": False, "description": "Debt components exceed total liabilities"}