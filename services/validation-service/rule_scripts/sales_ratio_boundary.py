def process(ps_ratio, marketcap, sales):
    valid = False
    desc = "ps_ratio must be positive and equal to marketcap/sales"
    try:
        if ps_ratio > 0 and sales > 0 and abs(ps_ratio - marketcap / sales) < 1e-6:
            valid = True
            desc = "ps_ratio valid"
        elif ps_ratio <= 0:
            desc = "ps_ratio not positive"
        elif sales <= 0:
            desc = "sales not positive"
        else:
            desc = "ps_ratio does not equal marketcap/sales"
    except (TypeError, ZeroDivisionError):
        pass
    return {"valid": valid, "description": desc}