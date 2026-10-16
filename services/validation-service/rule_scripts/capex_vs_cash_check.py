def process(*args):
    try:
        capex, cash = args
    except Exception:
        return {"valid": False, "description": "Invalid number of arguments"}
    # Ensure numeric
    try:
        capex = float(capex)
        cash = float(cash)
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    if cash <= 0:
        # When cash is zero or negative, any positive capex is unreasonable
        valid = capex <= 0
        desc = "Cash is non‑positive; capex must not be positive" if not valid else "Valid (no cash)"
    else:
        valid = capex <= 2 * cash
        desc = f"Capex {'exceeds' if not valid else 'within'} 2× cash"
    return {"valid": valid, "description": desc}
