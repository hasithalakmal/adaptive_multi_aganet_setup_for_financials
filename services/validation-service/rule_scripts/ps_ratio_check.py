def process(eps, netinc):
    if eps is None or netinc is None:
        return {"valid": True, "description": "Null values allowed"}
    if eps == 0 or netinc == 0:
        return {"valid": True, "description": "Zero values skip sign check"}
    valid = (eps > 0 and netinc > 0) or (eps < 0 and netinc < 0)
    desc = "EPS and NetInc have same sign" if valid else "EPS and NetInc have opposite signs"
    return {"valid": valid, "description": desc}
