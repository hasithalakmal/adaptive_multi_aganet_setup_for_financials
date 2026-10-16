def process(*args):
    eps_basic, net_income_usd_m, shares_outstanding_m = args
    if not all(v is not None for v in [eps_basic, net_income_usd_m, shares_outstanding_m]):
        return {"valid": False, "description": "Missing required fields"}
    if shares_outstanding_m == 0:
        return {"valid": False, "description": "Shares outstanding is zero"}
    computed_eps = net_income_usd_m / shares_outstanding_m
    if computed_eps == 0:
        return {"valid": abs(eps_basic) < 1e-9, "description": "EPS should be near zero when NI/shares is zero"}
    tolerance = abs(eps_basic * 0.1)
    if tolerance == 0:
        tol = 1e-9
    else:
        tol = tolerance
    diff = abs(eps_basic - computed_eps)
    return {"valid": diff <= tol, "description": f"EPS Basic ({eps_basic}) vs computed ({computed_eps:.4f}), diff={diff:.4f}"}