def process(total_assets, total_liabilities, total_equity):
    def num(v):
        if v is None:
            return None
        try:
            return float(v)
        except (ValueError, TypeError):
            return None
    a = num(total_assets)
    l = num(total_liabilities)
    e = num(total_equity)
    if None in (a, l, e):
        return {"valid": False, "description": "One or more fields are not numeric"}
    if abs(a - (l + e)) < 0.01:
        return {"valid": True, "description": "Accounting equation holds"}
    return {"valid": False, "description": f"Total Assets ({a}) != Liabilities ({l}) + Equity ({e})"}