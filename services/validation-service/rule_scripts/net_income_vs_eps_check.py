def process(*args):
    net_income_m_usd, eps_basic, shares_basic_m = args
    try:
        calculated = float(eps_basic) * float(shares_basic_m)
        valid = abs(float(net_income_m_usd) - calculated) < 1e-6
    except Exception:
        return {"valid": False, "description": "Invalid numeric values"}
    description = "Net income matches EPS*shares" if valid else "Mismatch: expected {} but got {}".format(calculated, net_income_m_usd)
    return {"valid": valid, "description": description}