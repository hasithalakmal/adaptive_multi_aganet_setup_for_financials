import math
def process(dps, eps, payout):
    eps = float(eps) if eps is not None else 0
    dps = float(dps) if dps is not None else 0
    payout = float(payout) if payout is not None else 0
    try:
        if eps == 0:
            valid = payout == 0
            returned = 0 if valid else payout
            desc = 'valid' if valid else 'payout must be 0 when eps is 0'
        else:
            expected = (dps / eps) * 100
            valid = math.isclose(payout, expected, rel_tol=1e-6, abs_tol=1e-6)
            returned = expected
            desc = 'valid' if valid else 'expected payout to be %.6f' % expected
    except Exception as e:
        valid = False
        returned = payout
        desc = 'internal error during validation: %s' % e
    return {'valid': valid, 'description': desc}