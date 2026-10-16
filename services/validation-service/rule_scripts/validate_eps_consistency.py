def process(netincome, eps):
    if netincome is None or eps is None:
        return {"valid": False, "description": "Missing values"}
    if (netincome > 0 and eps <= 0) or (netincome < 0 and eps >= 0):
        return {"valid": False, "description": "EPS sign does not match Net Income sign"}
    return {"valid": True, "description": "EPS sign consistent with Net Income"}