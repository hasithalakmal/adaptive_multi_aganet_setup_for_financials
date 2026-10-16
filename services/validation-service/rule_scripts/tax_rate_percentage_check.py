def process(*args):
    try:
        tax_rate = float(args[0])
        valid = 0 <= tax_rate <= 100
        desc = "valid" if valid else "tax_rate_pct must be between 0 and 100"
    except Exception:
        valid = False
        desc = "tax_rate_pct must be a numeric value"
    return {"valid": valid, "description": desc}