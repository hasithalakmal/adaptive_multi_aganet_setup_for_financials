def process(*args):
    try:
        sales, gp, oi, ni, ebitda = [float(x) for x in args]
    except Exception:
        return {"valid": False, "description": "All inputs must be numeric"}
    if not (sales >= gp >= oi >= ni):
        return {"valid": False, "description": "Hierarchy sales>=grossprofit>=operatingincome>=netincome violated"}
    if not (ebitda >= oi):
        return {"valid": False, "description": "EBITDA must be >= operatingincome"}
    return {"valid": True, "description": "All hierarchy checks passed"}