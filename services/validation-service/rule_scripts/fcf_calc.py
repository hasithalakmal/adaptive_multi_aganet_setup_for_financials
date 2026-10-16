def process(operating_cf_m_usd, capex_m_usd, fcf_m_usd):
    try:
        expected_fcf = operating_cf_m_usd - capex_m_usd
        if abs(expected_fcf - fcf_m_usd) < 1e-6:
            return {"valid": True, "description": "FCF calculation is correct"}
        else:
            return {"valid": False, "description": f"FCF mismatch: expected {expected_fcf}, got {fcf_m_usd}"}
    except Exception as e:
        return {"valid": False, "description": f"Validation error: {str(e)}"}