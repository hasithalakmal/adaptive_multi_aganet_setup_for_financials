import math

def process(dps, eps, payout):
    if eps == 0 or eps is None or dps is None:
        return {"valid": False, "description": "EPS must be non-zero to calculate ratio"}
    expected = dps / eps
    tolerance = 0.0001
    valid = abs(expected - payout) < tolerance
    desc = f"Expected payout ({dps}/{eps}) is {expected}, got {payout}"
    return {"valid": valid, "description": desc}