def process(net_income_m_usd, shares_basic_m, eps_basic, shares_diluted_m, eps_diluted):
    def approx(a, b, tol=0.01):
        if shares_basic_m == 0 or shares_diluted_m == 0:
            return False
        calc_b = net_income_m_usd / shares_basic_m
        calc_d = net_income_m_usd / shares_diluted_m
        return abs(calc_b - eps_basic) <= tol and abs(calc_d - eps_diluted) <= tol
    valid = approx(0, 0)
    return {"valid": valid, "description": "EPS validation passed" if valid else "EPS validation failed"}