def process(eps, sales, pe_ratio, ps_ratio):
    if (eps is None or sales is None) and (pe_ratio is None or pe_ratio == 0 or ps_ratio is None or ps_ratio == 0):
        return {"valid": True, "description": "Ratios are null or zero when denominators are zero or null"}
    if eps in (0, None) and pe_ratio not in (0, None):
        return {"valid": False, "description": "PE ratio is non-zero despite EPS being zero or null"}
    if sales in (0, None) and ps_ratio not in (0, None):
        return {"valid": False, "description": "PS ratio is non-zero despite Sales being zero or null"}
    return {"valid": True, "description": "No zero/infinity risk detected in ratios"}