def process(*args):
    if len(args) < 3:
        return {"valid": False, "description": "Insufficient number of arguments"}
    gm, grossp, rev = args
    try:
        if rev is None or grossp is None or gm is None:
            return {"valid": False, "description": "None value found"}
        if rev == 0:
            return {"valid": False, "description": "Revenue is zero"}
        expected_gm = grossp / rev
        tolerance = 0.0001
        if abs(gm - expected_gm) <= tolerance:
            return {"valid": True, "description": "GM matches grossp/rev within tolerance"}
        else:
            return {"valid": False, "description": f"GM {gm} does not match grossp/rev {expected_gm} within tolerance {tolerance}"}
    except (TypeError, ValueError) as e:
        return {"valid": False, "description": f"Invalid input values: {e}"}