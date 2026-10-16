import math

def process(dps, eps, payout):
    try:
        if eps is not None and eps != 0:
            expected_payout = dps / eps
            tolerance = 0.02
            valid = abs(expected_payout - payout) <= tolerance
            desc = (f"Payout ratio {payout} is consistent with expected {expected_payout:.4f} "
                    f"(DPS={dps}, EPS={eps}); within tolerance {tolerance}")
        else:
            valid = payout is not None
            desc = f"EPS is zero or None, can't compute expected payout; payout={payout}"
    except (TypeError, ZeroDivisionError) as e:
        valid = False
        desc = f"Error in calculation: {e}"
    return {"valid": bool(valid), "description": desc}
