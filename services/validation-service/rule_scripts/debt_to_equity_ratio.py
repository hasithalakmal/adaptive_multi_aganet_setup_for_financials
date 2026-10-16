def process(*args):
    try:
        lt, st, eq = args
        lt = float(lt) if lt is not None else 0.0
        st = float(st) if st is not None else 0.0
        eq = float(eq) if eq is not None else 0.0
        if eq <= 0:
            return {"valid": False, "description": "shareholders_equity must be > 0"}
        ratio = (lt + st) / eq
        if 0 <= ratio <= 10:
            return {"valid": True, "description": f"ratio {ratio:.2f} within range"}
        else:
            return {"valid": False, "description": f"ratio {ratio:.2f} out of range"}
    except Exception as e:
        return {"valid": False, "description": f"error: {e}"}