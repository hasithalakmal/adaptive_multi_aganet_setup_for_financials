def process(*args):
    marketcap, netincome, pe_ratio = args
    if marketcap is None or netincome is None or pe_ratio is None or netincome == 0:
        return {"valid": False, "description": "Missing or invalid PE inputs"}
    expected = marketcap / netincome
    tol = max(abs(expected) * 0.02, 0.5)
    if abs(pe_ratio - expected) <= tol:
        return {"valid": True, "description": "PE ratio matches marketcap/netincome"}
    return {"valid": False, "description": f"PE {pe_ratio} deviates from expected {expected:.2f}"}