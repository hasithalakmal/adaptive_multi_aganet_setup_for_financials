def process(*args):
    try:
        lt, st, eq = args
        lt = float(lt); st = float(st); eq = float(eq)
        if eq <= 0:
            return {"valid": False, "description": "Non‑positive equity"}
        ratio = (lt + st) / eq
        if 0 <= ratio <= 10:
            return {"valid": True, "description": f"Ratio {ratio:.2f} within range"}
        return {"valid": False, "description": f"Ratio {ratio:.2f} out of realistic range"}
    except Exception as e:
        return {"valid": False, "description": f"Invalid input: {e}"}
