def process(marketcap, sales, ps_ratio):
    if sales is None or sales == 0 or marketcap is None:
        return {"valid": False, "description": "Zero or missing sales/marketcap"}
    expected = marketcap / sales
    if isinstance(expected, (int, float)) and isinstance(ps_ratio, (int, float)):
        tol = max(0.1, abs(expected) * 0.05)
        valid = abs(ps_ratio - expected) < tol
    else:
        valid = False
    return {"valid": valid, "description": f"PS ratio {ps_ratio} vs expected {expected:.4f}"}