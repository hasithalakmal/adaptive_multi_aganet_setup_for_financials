def process(ebitda_m_usd, operating_income_m_usd):
    valid = True
    desc = "EBITDA is consistent"
    if not (ebitda_m_usd >= 0):
        valid = False
        desc = "EBITDA must be non-negative"
    elif not (ebitda_m_usd >= operating_income_m_usd):
        valid = False
        desc = "EBITDA must be >= operating_income"
    return {"valid": valid, "description": desc}