def process(*args):
    try:
        ebitda, ebit = args
        valid = ebitda is not None and ebit is not None and float(ebitda) >= float(ebit)
        desc = "Consistent" if valid else "EBITDA should be >= EBIT"
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric values"}