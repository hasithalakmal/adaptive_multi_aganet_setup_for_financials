def process(net_income_usd_m, shares_outstanding_m, eps_basic):
    if not all([isinstance(x, (int, float)) for x in [net_income_usd_m, shares_outstanding_m, eps_basic]]):
        return {"valid": False, "description": "Inputs must be numeric"}
    if not isinstance(shares_outstanding_m, (int, float)) or shares_outstanding_m == 0:
        return {"valid": False, "description": "Shares outstanding must be non-zero number"}
    calc_eps = net_income_usd_m / shares_outstanding_m
    tolerance = 0.05 if abs(eps_basic) < 1 else 0.1
    if abs(calc_eps - eps_basic) <= tolerance:
        return {"valid": True, "description": "EPS calculation approximated successfully"}
    else:
        return {"valid": False, "description": f"Calculated EPS ({calc_eps:.4f}) does not match provided EPS ({eps_basic:.4f})"}