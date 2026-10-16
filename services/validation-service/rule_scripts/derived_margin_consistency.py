def process(*args):
    rev, grossp, opinc, netinc, gm, om, nm = args
    def chk(p, m):
        if rev == 0 or m is None:
            return False
        return abs(p / rev * 100 - m) <= 0.1
    if not (chk(grossp, gm) and chk(opinc, om) and chk(netinc, nm)):
        return {"valid": False, "description": "Margin inconsistent with profit/revenue"}
    return {"valid": True, "description": "Margins consistent with profit/revenue"}