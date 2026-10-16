def process(*args):
    try:
        marketcap, pe_ratio, netincome = args
        # Ensure numeric types
        marketcap = float(marketcap)
        pe_ratio = float(pe_ratio)
        netincome = float(netincome)
    except Exception as e:
        return {"valid": False, "description": f"Invalid input types: {e}"}
    # Expected market cap from PE * net income
    expected = pe_ratio * netincome
    # Allow 10% relative tolerance
    tolerance = 0.10 * max(abs(expected), 1)
    if abs(marketcap - expected) <= tolerance:
        return {"valid": True, "description": "Market cap is consistent with PE and net income."}
    else:
        return {"valid": False, "description": f"Market cap {marketcap} differs from expected {expected:.2f} beyond tolerance."}