def process(*args):
    eps_basic, eps_diluted, net_income, shares = args
    if shares == 0:
        return {"valid": False, "description": "shares outstanding is zero"}
    expected = net_income / shares
    tol = 1e-6
    if abs(eps_basic - expected) > tol:
        return {"valid": False, "description": f"eps_basic {eps_basic} does not match net income/share {expected}"}
    if abs(eps_diluted - expected) > tol:
        return {"valid": False, "description": f"eps_diluted {eps_diluted} does not match net income/share {expected}"}
    return {"valid": True, "description": "EPS values are consistent with net income and shares"}
