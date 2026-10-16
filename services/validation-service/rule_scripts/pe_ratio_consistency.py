def process(marketcap, netincome, pe_ratio):
    try:
        mc = float(marketcap) if marketcap is not None else None
        ni = float(netincome) if netincome is not None else None
        pe = float(pe_ratio) if pe_ratio is not None else None
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric values"}
    
    if mc is None or ni is None or pe is None or ni == 0:
        expected = None
    else:
        expected = mc / ni
    
    if expected is None:
        valid = pe in [0, None] or abs(pe) < 1e-9 if pe is not None else True
    else:
        valid = abs(pe - expected) < 1e-6
    
    return {"valid": valid, "description": "PE ratio consistent with market cap and net income" if valid else "PE ratio inconsistent"}