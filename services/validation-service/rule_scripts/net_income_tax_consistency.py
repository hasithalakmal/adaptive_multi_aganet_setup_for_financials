def process(pretax_income_m_usd, tax_rate_pct, net_income_m_usd):
    try:
        expected = pretax_income_m_usd * (1 - tax_rate_pct / 100)
        tolerance = max(abs(expected) * 0.01, 1)
        valid = abs(net_income_m_usd - expected) < tolerance
        return {"valid": valid, "description": f"Net Income {net_income_m_usd:.2f} vs expected {expected:.2f}"}
    except:
        return {"valid": False, "description": "Invalid input"}