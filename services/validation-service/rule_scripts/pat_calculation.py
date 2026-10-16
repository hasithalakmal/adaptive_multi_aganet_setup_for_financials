def process(*args):
    pbt, tc, pat = args[0], args[1], args[2]
    try:
        ratio = abs((pbt - tc - pat) / max(abs(pbt), abs(tc - pat), 1e-6))
        valid = ratio < 1e-3
    except Exception:
        valid = False
    return {"valid": valid, "description": "profit_after_tax must equal profit_before_tax - tax_charge"}