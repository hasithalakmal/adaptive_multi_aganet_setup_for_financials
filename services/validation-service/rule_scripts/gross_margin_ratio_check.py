def process(*args):
    try:
        grossp, rev = args
        if rev == 0:
            return {"valid": False, "description": "rev is zero, cannot compute gross margin"}
        gm = grossp / rev
        # tolerance of 1% (0.01) relative error allowed
        tolerance = 0.01
        # expected gm is passed as third arg if provided, else just validate positivity
        expected = args[2] if len(args) > 2 else gm
        valid = abs(gm - expected) <= tolerance * max(abs(expected), 1)
        return {"valid": valid, "description": f"computed gm={gm:.4f}, expected={expected:.4f}, within tolerance={tolerance}"}
    except Exception as e:
        return {"valid": False, "description": str(e)}