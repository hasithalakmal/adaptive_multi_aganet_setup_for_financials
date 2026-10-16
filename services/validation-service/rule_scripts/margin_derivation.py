def process(*args):
    gp, sales, gmp, ni, nmp = args
    def check(a, b, tol=0.01):
        try:
            return a is not None and b is not None and abs(a - b) < tol
        except (TypeError, ValueError):
            return False
    gm_calc = (gp / sales) * 100 if sales and sales != 0 else None
    nm_calc = (ni / sales) * 100 if sales and sales != 0 else None
    valid = check(gm_calc, gmp) and check(nm_calc, nmp)
    desc = "Margins within tolerance" if valid else "Margin mismatch detected"
    return {"valid": valid, "description": desc}