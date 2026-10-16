def process(roe, roa):
    valid = isinstance(roe, (int, float)) and isinstance(roa, (int, float)) and roe >= 0 and roa >= 0
    desc = "Both ROE and ROA are non-negative values" if valid else "ROE or ROA is negative or not a number"
    return {"valid": valid, "description": desc}