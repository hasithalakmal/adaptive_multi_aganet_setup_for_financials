def process(om, opinc, rev):
    if rev == 0:
        return {"valid": False, "description": "rev is zero; cannot divide"}
    expected = opinc / rev
    tol = 1e-6
    valid = abs(om - expected) <= tol
    desc = f"om={om}, expected={expected:.6f}, within tolerance={valid}"
    return {"valid": valid, "description": desc}
