def process(dps, eps, payout):
    if any(x is None or not isinstance(x, (int, float)) for x in (dps, eps, payout)):
        return {"valid": False, "description": "Inputs must be non-None numeric values"}
    if eps == 0:
        return {"valid": False, "description": "EPS cannot be zero"}
    calc = dps / eps
    diff = abs(calc - payout)
    ok = diff <= 0.05
    desc = (f"Detected payout {payout:.4f} vs calculated {calc:.4f} (diff={diff:.4f}); " +
            ("consistent within tolerance" if ok else "exceeds tolerance (±0.05)"))
    return {"valid": ok, "description": desc}