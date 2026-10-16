def process(dps, payout, pe):
    try:
        if pe is None or pe == 0 or payout is None or dps is None:
            return {"valid": False, "description": "Zero or missing values"}
        expected = payout / pe
        tol = max(0.05 * abs(expected), 0.02)
        valid = abs(dps - expected) <= tol
        return {"valid": valid, "description": f"dps {dps} vs expected {expected:.4f} (payout/pe)"}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid number formats"}