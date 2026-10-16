import math
def process(fcf_m_usd, operating_cf_m_usd, capex_m_usd):
    try:
        fcf = float(fcf_m_usd); ocf = float(operating_cf_m_usd); capex = float(capex_m_usd)
        if not (math.isfinite(fcf) and math.isfinite(ocf) and math.isfinite(capex)):
            return {"valid": False, "description": "Non-finite values"}
        expected = ocf - capex
        tol = 1e-6 + 0.01 * max(abs(ocf), abs(capex), abs(fcf), 1.0)
        if abs(fcf - expected) <= tol:
            return {"valid": True, "description": "FCF matches OCF - Capex"}
        return {"valid": False, "description": f"FCF={fcf} does not match OCF-Capex={expected}"}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric values"}