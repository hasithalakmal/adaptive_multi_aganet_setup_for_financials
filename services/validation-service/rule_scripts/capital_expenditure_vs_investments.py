def process(*args):
    cap, cash = args[:2]
    try:
        cap_val = float(cap)
        cash_val = float(cash)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric inputs"}
    valid = cap_val <= abs(cash_val)
    desc = "capital_expenditure within limit" if valid else "capital_expenditure exceeds absolute cash_from_investments"
    return {"valid": valid, "description": desc}
