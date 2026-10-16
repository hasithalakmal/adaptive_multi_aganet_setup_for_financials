def process(*args):
    pb_ratio = args[0]
    try:
        pb_ratio = float(pb_ratio)
    except:
        return {"valid": False, "description": "pb_ratio not numeric"}
    if pb_ratio <= 0:
        return {"valid": False, "description": "pb_ratio must be strictly positive"}
    return {"valid": True, "description": "pb_ratio is positive"}