def process(marketcap, netincome, eps):
    def is_num(x):
        return x is not None and not (isinstance(x, float) and x != x)
    # Check numeric types
    if not all(is_num(x) and isinstance(x, (int, float)) for x in [marketcap, netincome, eps]):
        return {"valid": False, "description": "Non-numeric or missing values"}
    # Market cap must be positive
    if marketcap <= 0:
        return {"valid": False, "description": "Market cap is not positive"}
    # If net income is significantly positive, market cap should be significantly positive
    if netincome > 0 and eps > 0:
        # Check for extreme discrepancy: if eps > 0, shares outstanding should be positive
        # marketcap = eps * shares => shares = marketcap / eps
        # If eps > 0, shares should be positive. If marketcap/eps is negative, that's weird.
        pass
    # If net income is significantly negative (large loss), but market cap is huge positive, might be suspicious but not strictly invalid
    # If EPS is positive but market cap is negative (already checked), invalid.
    # Extreme discrepancy check: if net income > 0 and eps > 0, they should have same sign.
    if (netincome > 0 and eps < 0) or (netincome < 0 and eps > 0):
        return {"valid": False, "description": "Inconsistent signs between Net Income and EPS"}
    return {"valid": True, "description": "Market cap is positive and consistent with Net Income/EPS signs"}