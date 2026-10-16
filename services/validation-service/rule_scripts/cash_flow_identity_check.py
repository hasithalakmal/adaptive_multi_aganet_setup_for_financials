import math

def process(capex_usd_m):
    if capex_usd_m is None:
        return {"valid": False, "description": "CapEx is None"}
    if isinstance(capex_usd_m, str):
        try:
            capex_usd_m = float(capex_usd_m.replace(',', '').strip())
        except (ValueError, AttributeError):
            return {"valid": False, "description": "CapEx not a valid number"}
    if isinstance(capex_usd_m, float) and (math.isnan(capex_usd_m) or math.isinf(capex_usd_m)):
        return {"valid": False, "description": "CapEx is NaN or Inf"}
    if capex_usd_m < -0.01:
        return {"valid": False, "description": "CapEx magnitude should be non-negative; got negative"}
    return {"valid": True, "description": "CapEx magnitude non-negative: " + str(capex_usd_m)}