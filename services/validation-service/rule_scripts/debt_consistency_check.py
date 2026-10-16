def process(long_term_debt, short_term_debt, total_liabilities):
    try:
        lt = float(long_term_debt)
        st = float(short_term_debt)
        tl = float(total_liabilities)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric values"}
    if lt < 0 or st < 0 or tl < 0:
        return {"valid": False, "description": "Debt values must be non-negative"}
    if lt + st > tl:
        return {"valid": False, "description": "Sum of long-term and short-term debt exceeds total liabilities"}
    return {"valid": True, "description": "Debt consistency check passed"}