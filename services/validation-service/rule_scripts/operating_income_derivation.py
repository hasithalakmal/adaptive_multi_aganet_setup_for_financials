def process(gross_profit_m_usd, sga_m_usd, rd_expense_m_usd, operating_income_m_usd):
    derived = gross_profit_m_usd - sga_m_usd - rd_expense_m_usd
    diff = abs(derived - operating_income_m_usd)
    threshold = max(0.01, abs(operating_income_m_usd) * 0.01)
    valid = diff <= threshold
    desc = f"Derived Operating Income ({derived:.2f}) vs Actual ({operating_income_m_usd:.2f}), diff: {diff:.2f}"
    return {"valid": valid, "description": desc}