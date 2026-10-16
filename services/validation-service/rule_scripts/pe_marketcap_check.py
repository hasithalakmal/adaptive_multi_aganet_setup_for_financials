def process(*args):
    marketcap, pe_ratio, netincome = args
    try:
        expected = pe_ratio * netincome
        # tolerance of 5% relative difference
        if expected == 0:
            valid = marketcap == 0
        else:
            diff = abs(marketcap - expected) / abs(expected)
            valid = diff <= 0.05
        return {"valid": valid, "description": "marketcap matches pe_ratio * netincome within 5% tolerance"}
    except Exception as e:
        return {"valid": False, "description": f"validation error: {e}"}