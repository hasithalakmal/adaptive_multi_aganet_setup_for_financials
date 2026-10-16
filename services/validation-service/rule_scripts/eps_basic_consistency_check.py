def process(eps_basic, net_income_m_usd, shares_basic_m):
    try:
        if shares_basic_m == 0 or net_income_m_usd == 0 or eps_basic == 0:
            return {"valid": False, "description": "Zero value in inputs"}
        expected_eps = net_income_m_usd / shares_basic_m
        valid = abs(eps_basic - expected_eps) < 0.05 * abs(expected_eps)
        desc = "EPS consistent with net income and shares" if valid else f"EPS {eps_basic} deviates from expected {expected_eps:.4f}"
        return {"valid": valid, "description": desc}
    except (Type, TypeError):
        return {"valid": False, "description": "Invalid input types"}