import math

def process(gm, grossp, rev):
    if rev is None or rev == 0 or gm is None or grossp is None:
        return {"valid": False, "description": "Missing or zero revenue/gm/grossp values"}
    expected = grossp / rev
    tol = 0.001
    valid = abs(expected - gm) <= tol
    desc = (f"Gross margin {gm:.4f} vs expected {expected:.4f} (grossp={grossp}, rev={rev})"
            f" {'OK' if valid else 'MISMATCH'}")
    return {"valid": valid, "description": desc}