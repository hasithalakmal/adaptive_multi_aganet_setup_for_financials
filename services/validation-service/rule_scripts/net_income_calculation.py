import math

def process(pretax_income_m_usd, tax_rate_pct, net_income_m_usd):
    try:
        if None in (pretax_income_m_usd, tax_rate_pct, net_income_m_usd):
            return {"valid": False, "description": "Missing values"}
        
        pretax = float(pretax_income_m_usd)
        tax_rate = float(tax_rate_pct) / 100.0
        net_income = float(net_income_m_usd)
        
        expected = pretax * (1 - tax_rate)
        
        if math.isclose(expected, net_income, rel_tol=1e-5, abs_tol=1e-5):
            return {"valid": True, "description": "Calculation correct"}
        else:
            return {"valid": False, "description": f"Mismatch: expected {expected:.2f}, got {net_income:.2f}"}
    except:
        return {"valid": False, "description": "Invalid input format"}