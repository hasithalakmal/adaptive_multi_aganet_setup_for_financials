def process(gross_profit_m_usd, sga_m_usd, rd_expense_m_usd, operating_income_m_usd):
    expected = gross_profit_m_usd - sga_m_usd - rd_expense_m_usd
    diff = abs(expected - operating_income_m_usd)
    valid = diff <= 0.5
    desc = f"Operating income difference: {diff:.2f}M (expected {expected:.2f}M)"
    return {"valid": valid, "description": desc}