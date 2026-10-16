def process(net_income_m_usd, shares_basic_m, eps_basic):
    if any(x is None for x in [net_income_m_usd, shares_basic_m, eps_basic]):
        return {"valid": False, "description": "Missing input values"}
    if not isinstance(shares_basic_m, (int, float)) or shares_basic_m == 0:
        return {"valid": False, "description": "Invalid or zero share count"}
    if not all(isinstance(x, (int, float)) for x in [net_income_m_usd, eps_basic]):
        return {"valid": False, "description": "Non-numeric input values"}
    
    expected_eps = net_income_m_usd / shares_basic_m
    tolerance = 0.01 if abs(expected_eps) > 10 else 0.001
    
    is_consistent = abs(expected_eps - eps_basic) <= tolerance
    status = "consistent" if is_consistent else "inconsistent"
    desc = f"EPS basic {status}: expected {expected_eps:.4f}, actual {eps_basic}"
    
    return {"valid": is_consistent, "description": desc}