def process(*args):
    if len(args) == 1:
        vals = [
            float(args[0].get("gm", 0) or 0),
            float(args[0].get("om", 0) or 0),
            float(args[0].get("nm", 0) or 0),
        ]
    else:
        vals = [float(v) if v is not None else 0.0 for v in args[:3]]

    results = {}
    for i, (field, v) in enumerate(zip(["gm", "om", "nm"], vals)):
        results[field] = {
            "valid": -100 <= v <= 100,
            "description": f"{field}={v}%"
        }
    return results
