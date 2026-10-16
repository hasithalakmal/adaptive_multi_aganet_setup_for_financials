def process(*args):
    headcount = args[0]
    try:
        hc = int(headcount)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Headcount is not a valid integer."}
    if 1 <= hc <= 10000000:
        return {"valid": True, "description": f"Headcount {hc} is within the reasonable range (1 to 10,000,000)."}
    return {"valid": False, "description": f"Headcount {hc} is outside the reasonable range (1 to 10,000,000)."}