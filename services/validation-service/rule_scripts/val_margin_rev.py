def process(*args):
    gm, om, nm, rev, grossp, opinc, netinc = args
    if rev in (0, None):
        return {"valid": False, "description": "Revenue must be non-zero"}
    def check(margin, profit):
        if margin is None or profit is None:
            return True
        expected = profit / rev
        return abs(margin - expected) <= 0.01
    v1 = check(gm, grossp)
    v2 = check(om, opinc)
    v3 = check(nm, netinc)
    valid = v1 and v2 and v3
    desc = "All margins consistent with revenue" if valid else "Margin-profit-revenue inconsistency detected"
    return {"valid": valid, "description": desc}