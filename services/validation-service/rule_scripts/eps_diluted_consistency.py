import math

def process(*args):
    ni, shares, eps = args
    if ni is None or shares is None or eps is None or shares == 0:
        return {"valid": False, "description": "Missing values or zero shares"}
    try:
        calc_eps = ni / shares
        valid = math.isclose(calc_eps, eps, rel_tol=1e-9)
        desc = f"EPS matches ({eps:.4f} ≈ {calc_eps:.4f})" if valid else f"Mismatch: expected {eps:.4f}, got {calc_eps:.4f}"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": f"Error: {e}"}