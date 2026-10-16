def process(*args):
    tax_rate_pct = args[0] if args else None
    try:
        val = float(tax_rate_pct)
        ok = 0 <= val <= 100
    except Exception:
        ok = False
    return {"valid": ok, "description": "tax_rate_pct must be between 0 and 100 inclusive"}