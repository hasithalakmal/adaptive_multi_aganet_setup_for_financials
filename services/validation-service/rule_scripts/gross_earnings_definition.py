def process(turnover, cost_of_sales, gross_earnings):
    try:
        t = float(turnover)
        c = float(cost_of_sales)
        g = float(gross_earnings)
        expected = t - c
        valid = abs(g - expected) < 1e-9
    except (ValueError, TypeError, OverflowError):
        valid = False
    return {"valid": valid, "description": "gross_earnings should equal turnover minus cost_of_sales"}