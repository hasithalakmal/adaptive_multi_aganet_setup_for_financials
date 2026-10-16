def process(net_income_m_usd, operating_cf_m_usd):
    try:
        ni = float(net_income_m_usd)
        oc = float(operating_cf_m_usd)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Input fields are not numeric"}

    # Sanity check: if net income is negative, operating cash flow SHOULD tend to be negative
    # But a company could have positive operating CF even with negative net income (e.g. high D&A).
    # However, if OC is POSITIVE while NI is significantly negative, that's unusual but not invalid
    # The rule says "check if OCF is negative where NI is negative" as a sanity check
    # We flag as invalid if NI < 0 and OC > 0 (contradictory signal)
    if ni < 0 and oc > 0:
        return {"valid": False, "description": f"Net Income is negative (${ni:.2f}M) but Operating CF is positive (${oc:.2f}M) - inconsistent"}

    return {"valid": True, "description": "Operating Cash Flow sign is consistent with Net Income"}