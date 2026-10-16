def process(tax_rate_pct):
    try:
        v = float(tax_rate_pct)
        valid = 0 <= v <= 100
    except (TypeError, ValueError):
        valid = False
    return {"valid": valid, "description": "Tax rate between 0% and 100%"}