def process(ebitda_usd_m, ebit_usd_m):
    valid = False
    desc = ""
    try:
        ebitda = float(ebitda_usd_m)
        ebit = float(ebit_usd_m)
        if ebit <= ebitda:
            valid = True
            desc = "EBIT is consistent with EBITDA (<= EBITDA)."
        else:
            desc = "EBIT exceeds EBITDA, which is anomalous assuming non-negative D&A."
    except (TypeError, ValueError):
        desc = "Invalid input: unable to convert to float."
    return {"valid": valid, "description": desc}