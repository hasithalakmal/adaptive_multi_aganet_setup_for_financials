def process(ebitda):
    if ebitda < 0:
        return {"valid": False, "description": "EBITDA is negative, which may indicate losses"}
    return {"valid": True, "description": "EBITDA is non-negative, as expected for mature companies"}