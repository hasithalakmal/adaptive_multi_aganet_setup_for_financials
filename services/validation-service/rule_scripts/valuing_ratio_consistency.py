import math
def process(*args):
    if len(args) < 6:
        return {"valid": False, "description": "Missing inputs"}
    marketcap, netincome, eps, pe_ratio, sales, ps_ratio = args
    msgs = []
    for val, name in [(marketcap, 'marketcap'), (netincome, 'netincome'), (eps, 'eps'), (pe_ratio, 'pe_ratio'), (sales, 'sales'), (ps_ratio, 'ps_ratio')]:
        if not isinstance(val, (int, float)) or math.isnan(val):
            return {"valid": False, "description": f"{name} invalid type"}
    if netincome != 0 and abs(eps) > 1e-9:
        if marketcap != 0 and abs(pe_ratio - marketcap/netincome) > 0.05*pe_ratio if pe_ratio != 0 else abs(pe_ratio) > 0.05:
            msgs.append("PE ratio inconsistent")
    if sales != 0 and abs(ps_ratio - marketcap/sales) > 0.05*ps_ratio if ps_ratio != 0 else abs(ps_ratio) > 0.05:
        msgs.append("PS ratio inconsistent")
    return {"valid": len(msgs) == 0, "description": "Pass" if not msgs else "; ".join(msgs)}