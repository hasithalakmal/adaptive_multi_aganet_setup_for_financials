def process(ebitda_usd_m, ebit_usd_m):
    try:
        ebitda = float(ebitda_usd_m)
        ebit = float(ebit_usd_m)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric input(s) detected."}
    
    # EBITDA - EBIT should equal D&A, which implies D&A >= 0
    # Thus, EBITDA >= EBIT is the typical expectation unless D&A is negative (unusual)
    # The rule states: non-negative difference (EBITDA - EBIT >= 0)
    diff = ebitda - ebit
    
    if diff >= 0:
        return {"valid": True, "description": "EBITDA - EBIT is non-negative (D&A >= 0)."}
    else:
        return {"valid": False, "description": f"EBITDA - EBIT is negative (D&A < 0). Difference: {diff}"}