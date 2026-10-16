def process(ebitda, operatingincome):
    if ebitda is None or operatingincome is None:
        return {"valid": False, "description": "Missing values"}
    threshold = max(0, abs(operatingincome)) * 0.1
    valid = ebitda >= operatingincome - threshold
    desc = ("EBITDA consistent with operating income" if valid else
            "EBITDA unexpectedly below operating income (allowing for negative D&A)")
    return {"valid": valid, "description": desc}