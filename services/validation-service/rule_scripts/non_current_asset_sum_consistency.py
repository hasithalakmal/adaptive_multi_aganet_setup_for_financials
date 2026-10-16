def process(*args):
    arr = list(args)
    if any(v is None or not isinstance(v, (int, float)) or isinstance(v, bool) for v in arr):
        return {"valid": False, "description": "All inputs must be finite non-bool numeric values"}
    components = arr[0:6]
    total = arr[6]
    expected = sum(components)
    tol = 0.5
    if abs(expected - total) <= tol:
        return {"valid": True, "description": "total_non_current_assets equals sum of components"}
    return {"valid": False, "description": "total_non_current_assets does not equal sum of components"}