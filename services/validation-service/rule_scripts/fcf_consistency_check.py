def process(fcf_m_usd, operating_cf_m_usd, capex_m_usd):
    try:
        computed_fcf = operating_cf_m_usd - capex_m_usd
        if abs(fcf_m_usd - computed_fcf) <= max(0.01, abs(computed_fcf) * 0.01):
            return {"valid": True, "description": "FCF is consistent with operating CF minus capex"}
        else:
            return {"valid": False, "description": "FCF does not match operating CF minus capex, difference: %.2f" % (fcf_m_usd - computed_fcf)}
    except Exception as e:
        return {"valid": False, "description": "Validation error: %s" % str(e)}