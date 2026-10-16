import math

def process(operating_cf_usd_m, ebitda_usd_m):
    flag = "ok"
    def bad(x):
        return x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x)))
    if bad(operating_cf_usd_m) or bad(ebitda_usd_m):
        return {"valid": True, "description": "missing/NaN", "flag": flag}
    try:
        o = float(operating_cf_usd_m)
        e = float(ebitda_usd_m)
    except (ValueError, TypeError):
        return {"valid": True, "description": "non-numeric", "flag": flag}
    if e > 0 and o < -0.5 * e:
        flag = "cf_neg_ebitda_pos"
    return {"valid": True, "description": "soft check", "flag": flag}