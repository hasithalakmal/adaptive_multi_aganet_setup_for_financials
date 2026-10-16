def process(*args):
    try:
        profit, headcount, eps = args
        calc = profit/ headcount if headcount else None
        valid = calc is not None and abs(calc - eps) < 1e-6
        desc = f"expected {calc:.6f}, got {eps}" if not valid else "consistent"
    except Exception as e:
        valid = False
        desc = str(e)
    return {"valid": valid, "description": desc}