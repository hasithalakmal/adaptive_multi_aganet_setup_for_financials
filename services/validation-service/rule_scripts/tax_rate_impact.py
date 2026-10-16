import math

def process(pretax_income_m_usd, tax_rate_pct, net_income_m_usd):
    expected = pretax_income_m_usd * (1 - tax_rate_pct / 100)
    tolerance = max(1e-6, abs(expected)*0.01)
    valid = abs(net_income_m_usd - expected) <= tolerance
    return {"valid": bool(valid), "description": f"net_income_m_usd = {net_income_m_usd} vs expected ≈ {expected:.6g}",
            "diff": net_income_m_usd - expected}