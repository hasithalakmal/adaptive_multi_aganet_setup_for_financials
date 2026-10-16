def process(*args):
    try:
        ta, ca, tl, cl = args

        def num(x):
            return x if isinstance(x, (int, float)) else 0

        a, c = num(ta), num(ca)
        b, d = num(tl), num(cl)

        valid = (a >= c) and (b >= d) and (a >= 0) and (b >= 0) and (c >= 0) and (d >= 0)
        
        return {
            "valid": valid,
            "description": "Current assets/liabilities is valid subset of totals"
        }
    except Exception:
        return {"valid": False, "description": "Processing error"}