def process(revenue_m_usd):
    try:
        val = float(revenue_m_usd)
    except (TypeError, ValueError):
        return {"valid": False, "description": "revenue_m_usd is not a valid number"}
    if val < 0:
        return {"valid": False, "description": "revenue_m_usd is negative"}
    return {"valid": True, "description": "revenue_m_usd is non-negative"}