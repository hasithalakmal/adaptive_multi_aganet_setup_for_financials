def process(current_liabilities_m_usd, shortterm_debt_m_usd):
    try:
        cl = float(current_liabilities_m_usd) if current_liabilities_m_usd is not None else 0.0
        std = float(shortterm_debt_m_usd) if shortterm_debt_m_usd is not None else 0.0
        valid = cl >= std
    except Exception:
        valid = False
    return {"valid": valid, "description": "current_liabilities_m_usd must be greater than or equal to shortterm_debt_m_usd"}