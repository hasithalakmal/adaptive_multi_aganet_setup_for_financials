def process(*args):
    try:
        pb, ps = map(float, args)
        valid = pb > 0 and ps > 0
    except Exception:
        valid = False
    return {"valid": valid, "description": "pb_ratio and ps_ratio must be positive numbers"}
