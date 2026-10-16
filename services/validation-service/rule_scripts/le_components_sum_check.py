import math
def process(liab, equity, assets, min_int): 
    mi = min_int if min_int is not None else 0
    total = (liab or 0) + (equity or 0) + mi
    if assets is None: return {"valid": False, "description": "total_assets is None"}
    return {"valid": math.isclose(total, assets, rel_tol=1e-6), "description": "liabilities+equity+minority=int_assets" if math.isclose(total, assets, rel_tol=1e-6) else "Balance check failed"}