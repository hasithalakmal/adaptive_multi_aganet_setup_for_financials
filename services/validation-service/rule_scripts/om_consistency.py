import math
def process(opinc, rev, om):
    try:
        o_inc = float(opinc)
        r = float(rev)
        expected = o_inc / r if r != 0 else 0.0
        tol = 0.05 * max(abs(expected), 0.1)
        return {"valid": math.isclose(float(om), expected, abs_tol=tol), "description": f"OM check: {float(om):.4f} vs {expected:.4f}"}
    except (ValueError, TypeError, ZeroDivisionError):
        return {"valid": False, "description": "Input validation or division error"}