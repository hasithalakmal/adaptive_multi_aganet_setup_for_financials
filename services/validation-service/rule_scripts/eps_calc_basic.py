def process(net_income_m_usd, shares_basic_m, eps_basic):
    valid = False
    try:
        ni, s, eps = float(net_income_m_usd), float(shares_basic_m), float(eps_basic)
        if s != 0:
            calculated = ni / s
            valid = abs(calculated - eps) < 0.005
    except (ValueError, TypeError):
        valid = False
    
    return {"valid": valid, "description": f"Calculated: {ni/s:.3f}, Actual: {eps:.3f}" if valid else f"Mismatch: Cal {ni/s:.3f} vs Act {eps:.3f}"}