def process(*args):
    try:
        pbit, fc, pbt = args
        valid = abs(pbt - (pbit - fc)) < 1e-6
        desc = "profit_before_tax matches calculation" if valid else f"profit_before_tax ({pbt}) != profit_before_interest_tax ({pbit}) - finance_costs ({fc})"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": str(e)}