def process(*args):
    fcf, op, cap = args
    try:
        expected = op - cap
        tol = 0.01 * max(1, abs(expected))
        valid = abs(fcf - expected) <= tol
        desc = "OK" if valid else f"fcf {fcf} != operating_cf {op} - capex {cap} (expected {expected})"
    except Exception as e:
        valid = False
        desc = f"Error: {e}"
    return {"valid": valid, "description": desc}
