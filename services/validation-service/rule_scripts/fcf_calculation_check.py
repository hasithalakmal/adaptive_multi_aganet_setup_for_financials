def process(operating_cf_m_usd, capex_m_usd, fcf_m_usd):
    try:
        ofc = float(operating_cf_m_usd)
        capex = float(capex_m_usd)
        fcf = float(fcf_m_usd)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Input values could not be converted to float.", "values": {"fcf_m_usd": fcf_m_usd}}
    expected = ofc - capex
    delta = abs(expected - fcf)
    scale = max(abs(ofc), abs(capex), abs(fcf), 1.0)
    valid = delta <= 0.01 * scale
    description = f"FCF check: expected {ofc} - {capex} = {expected}, got {fcf}; delta={delta}"
    if not valid:
        description += " — MISMATCH"
    return {"valid": valid, "description": description, "values": {"fcf_m_usd": fcf}}