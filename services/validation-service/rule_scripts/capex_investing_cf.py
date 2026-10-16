import math
def process(capex_m_usd, investing_cf_m_usd):
    try:
        c, i = float(capex_m_usd), float(investing_cf_m_usd)
    except (TypeError, ValueError):
        return {"valid": False, "description": "One or both fields are not numeric"}
    if math.isnan(c) or math.isnan(i):
        return {"valid": False, "description": "One or both fields contain NaN"}
    if i < 0 and abs(c) > abs(i):
        return {"valid": False, "description": f"|capex_m_usd| ({abs(c):.2f}) exceeds |investing_cf_m_usd| ({abs(i):.2f)} when investing_cf is negative"}
    return {"valid": True, "description": "Capex magnitude is within investing cash flow where applicable"}