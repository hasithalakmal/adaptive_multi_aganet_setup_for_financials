def process(*args):
    payout, dps, eps = args[:3]
    if not isinstance(payout,(int,float)) or not isinstance(dps,(int,float)) or not isinstance(eps,(int,float)):
        return {"valid": False, "description": "Non-numeric input"}
    if eps == 0:
        return {"valid": True, "description": "EPS is zero; ratio check skipped"}
    expected = dps / eps
    tol = max(1e-6, abs(expected) * 1e-6)
    valid = abs(payout - expected) <= tol
    return {"valid": valid, "description": ("Payout matches DPS/EPS" if valid else "Payout deviates from DPS/EPS")}
