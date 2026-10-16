def process(pretax_income_m_usd, tax_rate_pct, net_income_m_usd):
    if any(v is None for v in [pretax_income_m_usd, tax_rate_pct, net_income_m_usd]):
        return {"valid": False, "description": "Missing required fields"}
    expected = pretax_income_m_usd * (1 - tax_rate_pct / 100)
    if abs(expected - net_income_m_usd) < 0.01:
        return {"valid": True, "description": "Net income matches calculation"}
    return {"valid": False, "description": f"Mismatch: expected {expected:.4f}, got {net_income_m_usd:.4f}"}