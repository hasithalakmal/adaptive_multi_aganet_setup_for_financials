import math
def process(current_assets_usd_m, total_assets_usd_m, current_liabilities_usd_m, total_liabilities_usd_m):
    def safe(value):
        if value is None or (isinstance(value, float) and math.isnan(value)):
            return None
        return float(value)
    ca, ta, cl, tl = (safe(current_assets_usd_m), safe(total_assets_usd_m), safe(current_liabilities_usd_m), safe(total_liabilities_usd_m))
    if None in (ca, ta, cl, tl):
        return {"valid": False, "description": "Missing values."}
    if ca > ta:
        return {"valid": False, "description": "Current assets exceed total assets."}
    if cl > tl:
        return {"valid": False, "description": "Current liabilities exceed total liabilities."}
    return {"valid": True, "description": "Constraints satisfied."}