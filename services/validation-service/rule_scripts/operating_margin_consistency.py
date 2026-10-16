def process(*args):
    opinc, rev, om = args
    try:
        rev = float(rev)
        opinc = float(opinc)
        om = float(om)
    except Exception:
        return {"valid": False, "description": "Non‑numeric input"}
    if rev == 0:
        return {"valid": False, "description": "Revenue cannot be zero"}
    calc = opinc / rev
    if abs(calc - om) <= 1e-6:
        return {"valid": True, "description": "Operating margin matches"}
    return {"valid": False, "description": f"Expected {calc:.6f}, got {om}"}