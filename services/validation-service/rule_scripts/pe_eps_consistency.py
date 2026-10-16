def process(*args):
    pe_ratio, marketcap, netincome = args
    if pe_ratio is None or marketcap is None or netincome is None or netincome == 0:
        return {"valid": True, "description": "Cannot validate due to missing or zero values"}
    implied_pe = marketcap / netincome
    if (implied_pe > 0 and pe_ratio > 0) or (implied_pe < 0 and pe_ratio < 0):
        if abs(pe_ratio - implied_pe) <= 0.5:
            return {"valid": True, "description": "PE ratio consistent with Market Cap/Net Income"}
    return {"valid": False, "description": f"PE ratio {pe_ratio} inconsistent with implied PE {implied_pe:.2f}"}
