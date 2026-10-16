def process(grossp, rev, gm):
    if rev is None or rev == 0:
        return {"valid": True, "description": "Revenue is zero or None, skipping check."}
    expected_gm = grossp / rev
    tolerance = 0.01
    if abs(gm - expected_gm) <= tolerance:
        return {"valid": True, "description": "Gross margin is consistent with gross profit and revenue."}
    else:
        return {"valid": False, "description": f"Gross margin {gm} inconsistent with expected value {expected_gm}."}