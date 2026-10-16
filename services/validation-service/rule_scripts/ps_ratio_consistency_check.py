def process(*args):
    try:
        ps_ratio, marketcap, sales = args
        # basic type/zero checks
        if any(v is None for v in (ps_ratio, marketcap, sales)):
            return {"valid": False, "description": "Missing value"}
        # avoid division errors
        if sales == 0:
            return {"valid": False, "description": "Sales is zero"}
        # compute expected ratio
        expected = marketcap / sales if sales else None
        # tolerate 10% deviation
        if expected == 0:
            within = ps_ratio == 0
        else:
            within = abs(ps_ratio - expected) / expected <= 0.1
        return {"valid": within, "description": "ps_ratio consistent" if within else "ps_ratio out of expected range"}
    except Exception as e:
        return {"valid": False, "description": f"Error: {e}"}