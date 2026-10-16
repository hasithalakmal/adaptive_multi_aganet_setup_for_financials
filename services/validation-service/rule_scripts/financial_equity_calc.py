def process(total_assets_usd_m, total_liabilities_usd_m, total_equity_usd_m):
    try:
        a = float(total_assets_usd_m)
        l = float(total_liabilities_usd_m)
        e = float(total_equity_usd_m)
        expected = a - l
        valid = abs(expected - e) < 1e-6
        if valid:
            desc = "Equity verification passed: Total Equity (%.2f) matches Total Assets (%.2f) minus Total Liabilities (%.2f)." % (e, a, l)
        else:
            desc = "Equity verification failed: Expected Equity %.2f (Assets %.2f - Liabilities %.2f), but got %.2f." % (expected, a, l, e)
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric inputs provided."}