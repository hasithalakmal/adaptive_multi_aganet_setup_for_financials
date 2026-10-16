import math

def process(dps, eps, payout):
    eps = float(eps)
    dps = float(dps)
    payout = float(payout)
    if math.isclose(eps, 0.0, abs_tol=1e-9):
        valid = 0.0 <= payout <= 1.0
        desc = 'EPS is zero; payout must be within [0, 1].' if valid else 'EPS is zero; payout out of [0, 1].'
        return {"valid": valid, "description": desc}
    ratio = dps / eps
    tol = 0.05
    valid = math.isclose(ratio, payout, abs_tol=tol, rel_tol=0.05)
    desc = 'DPS/EPS ratio matches payout within tolerance.' if valid else 'DPS/EPS ratio deviates from payout beyond tolerance.'
    if ratio > 1 + tol and eps > 0:
        desc += ' Payout exceeds 100% (possible negative earnings or data error).'
    return {"valid": valid, "description": desc}
