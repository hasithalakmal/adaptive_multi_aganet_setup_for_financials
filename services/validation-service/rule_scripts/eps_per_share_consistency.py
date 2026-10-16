import math
def process(basic_earnings_per_share, profit_after_tax, headcount):
    eps = basic_earnings_per_share
    pat = profit_after_tax
    hc = headcount
    if not isinstance(eps, (int, float)) or math.isnan(eps): return {"valid": False, "description": "EPS is not a valid number"}
    if not isinstance(pat, (int, float)) or not isinstance(hc, (int, float)) or math.isnan(pat) or math.isnan(hc): return {"valid": False, "description": "PAT or headcount not valid"}
    if hc == 0: return {"valid": False, "description": "Headcount is zero"}
    if abs(eps) > 500: return {"valid": False, "description": "EPS is an extreme outlier"}
    return {"valid": True, "description": "EPS is within a reasonable range"}