def process(ebitda_m_usd, operating_income_m_usd):
    ebitda = float(ebitda_m_usd)
    ebit = float(operating_income_m_usd)
    valid = ebitda >= ebit
    description = "EBITDA (" + str(ebitda) + ") is " + (">= " if valid else "< ") + " EBIT (" + str(ebit) + ")"
    return {"valid": valid, "description": description}