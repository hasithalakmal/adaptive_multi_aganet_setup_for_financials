def process(*args):
    shortterm_debt, current_liabilities = args
    if shortterm_debt is None or current_liabilities is None:
        return {"valid": False, "description": "Missing values"}
    try:
        s, c = float(shortterm_debt), float(current_liabilities)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric values"}
    valid = s <= c
    desc = f"Short-term debt {s} must not exceed current liabilities {c}" + (" - OK" if valid else " - FAILED")
    return {"valid": valid, "description": desc}
