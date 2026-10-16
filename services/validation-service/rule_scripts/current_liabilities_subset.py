import math
def process(current_liabilities_usd_m, total_liabilities_usd_m):
    def ok(v):
        try: return v is not None and isinstance(v,(int,float)) and not math.isnan(v)
        except: return False
    if ok(current_liabilities_usd_m) and ok(total_liabilities_usd_m):
        if current_liabilities_usd_m > total_liabilities_usd_m:
            return {"valid": False, "description": "Current liabilities exceed total liabilities"}
        return {"valid": True, "description": "Current liabilities do not exceed total liabilities"}
    return {"valid": False, "description": "Invalid or missing numeric values"}