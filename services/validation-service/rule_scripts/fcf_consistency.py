import math

def process(operating_cf_m_usd, capex_m_usd, fcf_m_usd):
    if any(v is None for v in (operating_cf_m_usd, capex_m_usd, fcf_m_usd)):
        return {"valid": False, "description": "Missing field(s)"}
    try:
        ocf = float(operating_cf_m_usd)
        capex = float(capex_m_usd)
        fcf = float(fcf_m_usd)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric input"}
    expected = ocf - capex
    tol = max(0.01, abs(expected) * 1e-6)
    if abs(fcf - expected) <= tol:
        return {"valid": True, "description": "FCF consistent with OCf - Capex"}
    return {"valid": False, "description": f"FCF {fcf} != OCF {ocf} - Capex {capex} = {expected}"}