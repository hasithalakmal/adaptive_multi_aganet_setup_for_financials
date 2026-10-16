def process(shares_diluted_m, shares_basic_m):
    try:
        d = float(shares_diluted_m)
        b = float(shares_basic_m)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Input values must be numeric"}
    valid = d >= b
    desc = "Diluted >= basic: OK" if valid else "Diluted < basic"
    return {"valid": valid, "description": desc}
