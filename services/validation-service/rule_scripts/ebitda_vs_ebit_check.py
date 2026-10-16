import re

def process(ebitda_m_usd, operating_income_m_usd):
    try:
        ebitda = float(ebitda_m_usd)
        ebit = float(operating_income_m_usd)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric input for EBITDA or EBIT"}
    
    if ebit > 0 and ebitda < ebit:
        return {"valid": False, "description": f"EBITDA ({ebitda}) is less than EBIT ({ebit}) which is unusual unless negative D&A"}
    
    return {"valid": True, "description": "EBITDA appears consistent with EBIT"}