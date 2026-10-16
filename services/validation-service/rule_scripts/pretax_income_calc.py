def process(oi, ie, pi):
    expected = oi - ie
    diff = abs(expected - pi)
    tol = max(1.0, 0.01 * abs(expected))
    valid = diff <= tol
    if valid:
        desc = f"Pretax income {pi} M USD is consistent with operating income {oi} M USD less interest expense {ie} M USD (tol 1% or 1 M USD)."
    else:
        desc = f"Pretax income {pi} M USD does not match computed value {expected} M USD (operating income minus interest expense)."
    return {"valid": valid, "description": desc}