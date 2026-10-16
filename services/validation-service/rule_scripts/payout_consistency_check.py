def process(*args):
    payout, dps, eps = args
    try:
        expected = dps / eps
    except Exception:
        return {"valid": False, "description": "eps cannot be zero"}
    tol = 1e-6
    if abs(payout - expected) <= tol:
        return {"valid": True, "description": "payout matches dps/eps"}
    else:
        return {"valid": False, "description": f"payout {payout} differs from dps/eps {expected:.6f}"}