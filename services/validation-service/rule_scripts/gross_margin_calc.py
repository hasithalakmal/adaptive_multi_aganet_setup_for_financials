def process(grossp, rev, gm):
    try:
        g, r, m = float(grossp), float(rev), float(gm)
        if r > 0:
            if abs(m - g / r) > 1e-6:
                return {"valid": False, "description": f"gm ({m}) != grossp/rev ({g/r:.6f})">
        return {"valid": True, "description": "gm matches grossp/rev"