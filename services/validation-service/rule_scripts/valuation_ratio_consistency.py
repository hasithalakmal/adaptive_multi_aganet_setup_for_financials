import math
def process(pe_ratio, marketcap, netincome, ps_ratio, sales, pb_ratio):
    def approx(a, b): return a is not None and b is not None and (b != 0) and abs(a - marketcap / b) / abs(b) < 0.1
    pe_ok = approx(pe_ratio, netincome)
    ps_ok = approx(ps_ratio, sales)
    pb_ok = (pb_ratio is not None) and (pb_ratio >= 0)
    valid = pe_ok and ps_ok and pb_ok
    desc = "Ratios consistent" if valid else "Valuation ratio inconsistency"
    return {"valid": bool(valid), "description": desc}
