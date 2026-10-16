def process(*args):
    try:
        lt, st, eq = args
        lt = float(lt); st = float(st); eq = float(eq)
        if eq == 0:
            return {"valid": False, "description": "shareholders_equity is zero"}
        ratio = (lt + st) / eq
        if 0 <= ratio <= 5:
            return {"valid": True, "description": f"ratio {ratio:.2f} within range"}
        return {"valid": False, "description": f"ratio {ratio:.2f} out of range"}
    except Exception as e:
        return {"valid": False, "description": f"invalid input: {e}"}