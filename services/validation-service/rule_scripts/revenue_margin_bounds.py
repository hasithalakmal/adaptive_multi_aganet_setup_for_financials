def process(revenue_m_usd, cogs_m_usd, sga_m_usd, rd_expense_m_usd):
    valid = True
    desc = ""
    for v, name in [(revenue_m_usd, 'revenue'), (cogs_m_usd, 'cogs'), (sga_m_usd, 'sga'), (rd_expense_m_usd, 'rd')]:
        if v is None or not isinstance(v, (int, float)):
            valid = False
            desc = f"{name} must be a number"
            break
        if v < 0:
            valid = False
            desc = f"{name} must be non-negative"
            break
    if valid and cogs_m_usd > revenue_m_usd:
        valid = False
        desc = "COGS exceeds Revenue"
    if not desc:
        desc = "All margin/expense bounds valid"
    return {"valid": valid, "description": desc}
