import math

def process(payout, dps, eps):
    if not isinstance(eps, (int, float)) or eps <= 0:
        return {"valid": True, "description": "EPS is zero or negative; payout check skipped."}
    if not isinstance(dps, (int, float)):
        return {"valid": False, "description": "DPS is not numeric."}
    if not isinstance(payout, (int, float)):
        return {"valid": False, "description": "Payout ratio is not numeric."}
    expected = dps / eps
    # tolerance 0.005
    is_valid = math.isclose(payout, expected, rel_tol=1e-4, abs_tol=0.005)
    return {
        "valid": is_valid,
        "description": (
            f"Payout ratio {payout:.4f} is consistent with DPS/EPS = {expected:.4f}."
            if is_valid
            else f"Payout ratio {payout:.4f} is inconsistent with DPS/EPS = {expected:.4f}."
        ),
    }