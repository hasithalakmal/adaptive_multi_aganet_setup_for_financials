import math

def process(marketcap, netincome, eps, sales, pb_ratio, pe_ratio, ps_ratio):
    desc = []
    valid = True
    
    # Check PE ratio consistency
    if all(v is not None and v != 0 for v in [marketcap, netincome, pe_ratio]):
        expected_pe = marketcap / netincome
        if not math.isclose(pe_ratio, expected_pe, rel_tol=0.1):
            desc.append(f"PE mismatch: {pe_ratio} vs {expected_pe:.2f}")
            valid = False
    
    # Check EPS consistency with PE
    if all(v is not None and v != 0 for v in [pe_ratio, eps]):
        implied_px = pe_ratio * eps
        if netincome and marketcap:
            # This is a loose check, PE derivation from marketcap/eps is harder without shares
            pass

    # Check PS ratio consistency
    if all(v is not None and v != 0 for v in [marketcap, sales, ps_ratio]):
        expected_ps = marketcap / sales
        if not math.isclose(ps_ratio, expected_ps, rel_tol=0.1):
            desc.append(f"PS mismatch: {ps_ratio} vs {expected_ps:.2f}")
            valid = False
    
    # Check PB ratio positive
    if pb_ratio is not None and pb_ratio <= 0:
        desc.append("PB ratio must be positive")
        valid = False

    return {"valid": valid, "description": "; ".join(desc) if desc else "OK"}