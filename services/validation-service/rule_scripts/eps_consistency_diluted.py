def process(net_income_m_usd, shares_diluted_m, eps_diluted):
    valid = True
    desc = ""
    if shares_diluted_m == 0:
        valid = False
        desc = "Diluted shares are zero."
    else:
        eps_calc = net_income_m_usd / shares_diluted_m
        if eps_diluted is not None and eps_calc is not None:
            valid = abs(eps_calc - eps_diluted) < 0.01
        else:
            valid = False
            desc = "Missing EPS values."
    return {"valid": valid, "description": desc if not valid else "EPS diluted is consistent."}