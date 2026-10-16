
def process(rev, grossp, gm):
    try:
        rev = float(rev)
        grossp = float(grossp)
        gm = float(gm)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric input detected"}

    if rev == 0:
        return {"valid": False, "description": "Revenue is zero; cannot compute margin"}

    expected_gm = (grossp / rev) * 100
    tol = max(0.5, abs(expected_gm) * 0.01)  # 0.5 absolute or 1% relative tolerance
    valid = abs(gm - expected_gm) <= tol
    desc = f"GM ({gm:.4f}) vs expected {expected_gm:.4f} (tol {tol:.4f})"
    return {"valid": valid, "description": desc}
