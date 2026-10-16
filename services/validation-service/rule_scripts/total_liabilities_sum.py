import math

def process(*args):
    tnl, cl = args[0], args[1]
    for v in (tnl, cl):
        if not isinstance(v, (int, float)) or math.isnan(v):
            return {"valid": False, "description": "Inputs must be numeric and not NaN"}
    expected = tnl + cl
    return {"valid": abs(args[2] - expected) < 1e-9, "description": f"total_liabilities should equal {expected}"}
