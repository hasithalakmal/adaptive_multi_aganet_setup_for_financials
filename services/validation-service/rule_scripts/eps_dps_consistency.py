def process(eps, dps):
    valid = not (dps > 0 and eps <= 0)
    desc = "Valid" if valid else "DPS is positive but EPS is not"
    return {"valid": valid, "description": desc}