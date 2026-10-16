def process(pe_ratio, pb_ratio, ps_ratio):
    def check(v):
        if v is None:
            return False
        try:
            return float(v) >= 0.0
        except (ValueError, TypeError):
            return False
    valid = all([check(pe_ratio), check(pb_ratio), check(ps_ratio)])
    desc = "P/E, P/B, P/S non-negative" if valid else "One or more ratios are negative or invalid"
    return {"valid": valid, "description": desc}
