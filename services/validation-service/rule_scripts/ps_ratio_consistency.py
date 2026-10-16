import math
def process(marketcap, sales, ps_ratio):
    if sales is None or marketcap is None or ps_ratio is None:
        desc = "Inputs must be non-null"
        return {"valid": False, "description": desc}
    if sales == 0:
        desc = "Sales cannot be zero"
        return {"valid": False, "description": desc}
    calc_ps = marketcap / sales
    tol_5pct = abs(calc_ps - ps_ratio) <= 0.05 * abs(calc_ps)
    tol_abs1 = abs(calc_ps - ps_ratio) <= 1.0
    desc = f"PS Ratio {ps_ratio} vs calc {calc_ps:.4f} (marketcap={marketcap}, sales={sales})"
    valid = tol_5pct or tol_abs1
    return {"valid": valid, "description": desc}