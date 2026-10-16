def process(net_income_usd_m, shares_outstanding_m, eps_basic):
    if shares_outstanding_m is None or shares_outstanding_m == 0:
        return {"valid": False, "description": "Shares outstanding is zero or null"}
    calc_eps = net_income_usd_m / shares_outstanding_m
    valid = abs(calc_eps - eps_basic) <= max(0.01, abs(calc_eps) * 0.01)
    return {"valid": valid, "description": f"EPS check: calc={calc_eps:.4f}, reported={eps_basic}", "outputs": {}}