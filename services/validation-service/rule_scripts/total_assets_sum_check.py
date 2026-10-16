def process(*args):
    try:
        a, b, total = args
    except ValueError:
        return {"valid": False, "description": "Expected three numeric arguments: non_current, current, total_assets"}
    try:
        a = float(a); b = float(b); total = float(total)
    except Exception:
        return {"valid": False, "description": "All inputs must be numeric"}
    valid = abs((a + b) - total) < 1e-6
    desc = "total_assets matches sum" if valid else f"total_assets {total} != sum {a + b}"
    return {"valid": valid, "description": desc}
