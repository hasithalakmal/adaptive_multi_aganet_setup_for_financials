def process(operating_income_m_usd, ebitda_m_usd):
    try:
        oi = float(operating_income_m_usd)
        e = float(ebitda_m_usd)
        valid = abs(e - oi) <= max(1.0, 0.01 * abs(oi))
        return {"valid": valid, "description": "EBITDA consistent with operating income" if valid else "EBITDA deviates from operating income"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric input"}