import math
def process(net_income_m_usd, shares_basic_m, eps_basic):
    if shares_basic_m == 0:
        return {"valid": False, "description": "Shares outstanding cannot be zero"}
    expected = net_income_m_usd / shares_basic_m
    valid = math.isclose(eps_basic, expected, abs_tol=0.01)
    desc = f"EPS basic {eps_basic} matches calculated {expected:.4f}" if valid else f"EPS basic {eps_basic} does not match calculated {expected:.4f}"
    return {"valid": valid, "description": desc}