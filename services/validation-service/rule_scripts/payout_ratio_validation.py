import math

def process(payout, dps, eps):
    valid = True
    desc = 'Payout ratio is consistent with DPS and EPS.'
    if not isinstance(payout, (int, float)) or not isinstance(dps, (int, float)) or not isinstance(eps, (int, float)):
        valid = False
        desc = 'Inputs must be numeric.'
    elif eps == 0:
        valid = False
        desc = 'EPS cannot be zero.'
    else:
        expected_payout = dps / eps
        if not math.isclose(payout, expected_payout, rel_tol=1e-6, abs_tol=1e-9):
            valid = False
            desc = f"Payout ratio {payout} does not match dps/eps = {expected_payout}."
    return {"valid": valid, "description": desc}