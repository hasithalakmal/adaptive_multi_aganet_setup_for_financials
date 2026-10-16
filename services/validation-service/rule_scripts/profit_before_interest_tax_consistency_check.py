def process(*args):
    profit_before_interest_tax, gross_earnings, selling_general_admin = args
    # Basic type checks
    try:
        pb = float(profit_before_interest_tax)
        ge = float(gross_earnings)
        sga = float(selling_general_admin)
    except Exception:
        return {"valid": False, "description": "non-numeric input"}
    # Check consistency within a small tolerance
    if abs(pb - (ge - sga)) < 1e-6:
        return {"valid": True, "description": "consistent"}
    return {"valid": False, "description": "inconsistent"}
