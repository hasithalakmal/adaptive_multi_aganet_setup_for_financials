def process(*args):
    operating_income_m_usd, gross_profit_m_usd, sga_m_usd, rd_expense_m_usd = args
    if None in (operating_income_m_usd, gross_profit_m_usd, sga_m_usd, rd_expense_m_usd):
        return {"valid": False, "description": "Missing values"}
    expected = gross_profit_m_usd - sga_m_usd - rd_expense_m_usd
    tol = max(abs(operating_income_m_usd) * 0.01, 1.0)
    is_valid = abs(operating_income_m_usd - expected) <= tol
    return {"valid": is_valid, "description": f"Expected {expected}, got {operating_income_m_usd}"}
