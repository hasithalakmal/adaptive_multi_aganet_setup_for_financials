def process(*args):
    ebitda, ebit = args[0], args[1]
    if ebitda >= ebit:
        return {"valid": True, "description": "EBITDA is greater than or equal to EBIT"}
    return {"valid": False, "description": "EBITDA is less than EBIT"}