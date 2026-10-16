def process(gross_profit_m_usd, sga_m_usd, rd_expense_m_usd, operating_income_m_usd):
    try:
        gp = float(gross_profit_m_usd) if gross_profit_m_usd is not None else 0.0
        sga = float(sga_m_usd) if sga_m_usd is not None else 0.0
        rd = float(rd_expense_m_usd) if rd_expense_m_usd is not None else 0.0
        oi = float(operating_income_m_usd) if operating_income_m_usd is not None else 0.0
        expected = gp - sga - rd
        valid = abs(oi - expected) <= 0.01 * abs(expected) or abs(expected) < 1e-6
        description = "EBIT matches GP - SG&A - R&D" if valid else f"EBIT mismatch: expected {expected:.2f}, got {oi:.2f}"
        return {"valid": valid, "description": description}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric input(s)"}