def process(ebitda_usd_m, ebit_usd_m):
    valid = ebitda_usd_m is not None and ebit_usd_m is not None and ebitda_usd_m >= ebit_usd_m
    desc = "EBITDA must be >= EBIT (non-negative D&A)" if not valid else "EBITDA >= EBIT holds"
    return {"valid": valid, "description": desc}