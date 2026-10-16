import math
def process(marketcap, eps, netincome, sales):
    pe = pe_calc(marketcap, eps, netincome)
    ps = ps_calc(marketcap, sales)
    pb = pb_calc(marketcap, None)
    return {"outputs": {"pe_ratio": pe, "ps_ratio": ps, "pb_ratio": pb}}

def pe_calc(mc, eps, ni):
    if mc is None or math.isnan(mc) or mc <= 0: return None
    if eps is not None and not math.isnan(eps) and eps != 0:
        return round(mc / eps, 2)
    if ni is not None and not math.isnan(ni) and ni > 0:
        return round(mc / ni, 2)
    return None

def ps_calc(mc, sales):
    if mc is None or sales is None or math.isnan(sales) or sales == 0: return None
    if math.isnan(mc): return None
    return round(mc / sales, 2)

def pb_calc(mc, bvps):
    if mc is None or bvps is None or bvps == 0: return None
    return round(mc / bvps, 2)