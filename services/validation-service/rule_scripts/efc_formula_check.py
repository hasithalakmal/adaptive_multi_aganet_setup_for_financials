def process(ebitda_m_usd, operating_income_m_usd):
    # Basic consistency check: EBITDA should typically be >= Operating Income (if D&A >= 0).
    # For very negative operating income, EBITDA could also be negative but generally EBITDA >= OpInc.
    # This is a loose heuristic since D&A is not provided.
    
    if ebitda_m_usd is None or operating_income_m_usd is None:
        return {"valid": False, "description": "Missing EBITDA or Operating Income values.", "valid": False, "description": "Missing values."}
    
    is_none = ebitda_m_usd is None or operating_income_m_usd is None
    if is_none:
        return {"valid": False, "description": "Missing input values."}
    
    valid = ebitda_m_usd >= operating_income_m_usd
    desc = "EBITDA >= Operating Income holds consistent with non-negative D&A." if valid else "EBITDA < Operating Income, inconsistent with non-negative D&A assumption."
    return {"valid": valid, "description": desc}