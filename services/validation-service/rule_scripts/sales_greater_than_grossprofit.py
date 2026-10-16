import math

def process(*args):
    netincome, marketcap, pe_ratio = args
    if not all([isinstance(v, (int, float)) and not math.isnan(v) for v in args]):
        return {"valid": False, "description": "Input values must be numeric and non-NaN."}
    if marketcap is None or pe_ratio is None or netincome is None:
        return {"valid": False, "description": "None values detected."}
    if marketcap == 0 or pe_ratio == 0:
        return {"valid": False, "description": "MarketCap or PE Ratio is zero, cannot compute consistency."}
    implied_netincome = marketcap / pe_ratio
    if netincome != 0:
        tolerance = max(0.1 * abs(netincome), 1e-9)
        if abs(netincome - implied_netincome) > tolerance:
            return {"valid": False, "description": f"Net Income ({netincome}) not consistent with MarketCap/PE ({implied_netincome:.2f})."}
    else:
        return {"valid": True, "description": "Net Income is zero; consistency check passed."}
    return {"valid": True, "description": "Net Income is consistent with MarketCap and PE Ratio."} 