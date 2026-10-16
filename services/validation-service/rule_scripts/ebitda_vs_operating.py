def process(operating_income_m_usd, ebitda_m_usd):
    try:
        oi = float(operating_income_m_usd) if operating_income_m_usd is not None else 0.0
        eb = float(ebitda_m_usd) if ebitda_m_usd is not None else 0.0
        valid = eb >= oi
        return {"valid": valid, "description": "EBITDA is >= Operating Income" if valid else "EBITDA is less than Operating Income"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric values"}