def process(ebitda):
    valid = (ebitda is not None) and (isinstance(ebitda, (int, float))) and (not isinstance(ebitda, bool)) and (ebitda >= 0)
    description = "EBITDA is non-negative" if valid else "EBITDA is missing, not numeric, or negative"
    return {"valid": valid, "description": description}