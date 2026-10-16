import math
def process(operating_cf_m_usd, capex_m_usd, fcf_m_usd):
    try:
        expected = operating_cf_m_usd - capex_m_usd
        tol = max(1e-6, 0.001 * max(abs(operating_cf_m_usd), abs(capex_m_usd), abs(fcf_m_usd)))
        valid = math.isclose(fcf_m_usd, expected, abs_tol=tol)
        desc = f"FCF {fcf_m_usd} vs expected {expected} (OCF - CapEx)"
    except Exception:
        valid = False
        desc = "Error in calculation"
    return {"valid": valid, "description": desc}
