def process(grossprofit, sales, grossmarginpct, netincome, netmarginpct):
    def check(pct, num, denom, tol=0.01):
        if denom == 0 or pct is None:
            return 0
        return abs(pct - (num / denom)) <= tol
    g = check(grossmarginpct, grossprofit, sales)
    n = check(netmarginpct, netincome, sales)
    return {"valid": g and n, "description": "Margin consistency check passed" if g and n else "Margin inconsistency detected"}