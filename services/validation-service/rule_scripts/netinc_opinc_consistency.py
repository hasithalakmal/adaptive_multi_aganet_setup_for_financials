def process(opinc, netinc):
    try:
        op = float(opinc)
        net = float(netinc)
    except Exception:
        return {"valid": False, "description": "Invalid numeric inputs"}
    if net <= op:
        return {"valid": True, "description": "Net income within operating limits"}
    return {"valid": False, "description": "Net income exceeds operating income"}
