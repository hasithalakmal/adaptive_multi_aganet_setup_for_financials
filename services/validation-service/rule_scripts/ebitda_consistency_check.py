def process(ebitda_usd_m, ebit_usd_m):
    """Validate that EBITDA >= EBIT (since D&A is non-negative).
    
    EBITDA = EBIT + D + A. Since Depreciation and Amortization are non-negative,
    EBITDA should always be >= EBIT. We flag as invalid if EBITDA < EBIT,
    allowing a small tolerance for rounding errors.
    """
    tolerance = 0.01
    if ebitda_usd_m < ebit_usd_m - tolerance:
        desc = f"EBITDA ({ebitda_usd_m}M) is less than EBIT ({ebit_usd_m}M). This is unusual unless D&A is negative."
        return {"valid": False, "description": desc}
    else:
        desc = f"EBITDA ({ebitda_usd_m}M) is consistent with EBIT ({ebit_usd_m}M)."
        return {"valid": True, "description": desc}