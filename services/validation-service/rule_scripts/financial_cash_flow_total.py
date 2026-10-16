import math

def process(operating_cf_usd_m, investing_cf_usd_m, financing_cf_usd_m):
    try:
        ot, iv, fn = [float(x) for x in (operating_cf_usd_m, investing_cf_usd_m, financing_cf_usd_m)]
        if any(math.isnan(x) or math.isinf(x) for x in (ot, iv, fn)):
            return {"valid": False, "description": "Non-finite values present"}
        if ot == 0 and iv == 0 and fn == 0:
            return {"valid": False, "description": "All cash flow components are zero"}
        if ot * iv < 0 and iv * fn < 0:
            return {"valid": False, "description": "Operating and financing CFs have inconsistent signs with investing CF"}
        total = ot + iv + fn
        if total == 0:
            return {"valid": False, "description": "Net cash flow is zero, suspicious internal inconsistency"}
        return {"valid": True, "description": "Cash flow components are internally consistent"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid or non-numeric input"}
  