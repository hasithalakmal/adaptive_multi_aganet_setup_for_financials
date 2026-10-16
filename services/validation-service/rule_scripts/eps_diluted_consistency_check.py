def process(eps_diluted, net_income_m_usd, shares_diluted_m):
    if not eps_diluted or not net_income_m_usd or not shares_diluted_m:
        return {"valid": False, "description": "Missing or zero values"}
    expected = net_income_m_usd / shares_diluted_m
    if abs(eps_diluted - expected) > 0.05 * abs(expected):
        return {"valid": False, "description": "EPS diluted inconsistent"}
    return {"valid": True, "description": "EPS diluted consistent"}