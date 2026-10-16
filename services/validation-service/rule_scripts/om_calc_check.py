def process(om, opinc, rev):
    if rev == 0 or om is None or opinc is None:
        return {"valid": False, "description": "Missing value or rev is zero"}
    expected = opinc / rev
    diff = abs(om - expected)
    tol = max(abs(om), abs(expected), 1e-10) * 1e-4
    valid = diff <= tol
    desc = f"om={om}, expected={expected:.6f}, diff={diff:.8f}"
    return {"valid": valid, "description": desc}