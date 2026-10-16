def process(*args):
    try:
        vals = [float(x) if x is not None else 0 for x in args[:3]]
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    total = sum(vals)
    return {"valid": True, "description": f"Sum of components is {total}"}