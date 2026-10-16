def process(fcf_m_usd, operating_cf_m_usd, capex_m_usd):
    if fcf_m_usd is None or operating_cf_m_usd is None or capex_m_usd is None:
        return {"valid": False, "description": "Missing required fields"}
    try:
        fcf = float(fcf_m_usd)
        ocf = float(operating_cf_m_usd)
        cpx = float(capex_m_usd)
        diff = abs(fcf - (ocf - cpx))
        if diff < 1e-6:
            return {"valid": True, "description": f"FCF {fcf} matches OCF - CapEx ({ocf} - {cpx})"}
        else:
            return {"valid": False, "description": f"FCF {fcf} does not equal OCF - CapEx ({ocf} - {cpx} = {ocf - cpx})"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Non-numeric values provided"}
}