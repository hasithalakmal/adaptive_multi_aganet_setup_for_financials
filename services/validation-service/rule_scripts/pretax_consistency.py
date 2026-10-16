def process(*args):
    pretax, op_inc, int_exp = args[:3]
    expected = op_inc - int_exp
    # Check first if they are all numeric and within tolerance
    if all(not isinstance(x, (int, float)) or x is None for x in [pretax, op_inc, int_exp]):
        return {"valid": True, "description": "No numeric values to validate"}
    # If any are None, invalidate
    if any(x is None for x in [pretax, op_inc, int_exp]):
        return {"valid": False, "description": "Missing values for pretax income calculation"}
    # Use a tolerance of 1e-5 (5 cents) or 1% if values are large
    diff = abs(pretax - expected)
    tolerance = max(1e-5, 0.001 * abs(expected)) if expected != 0 else 1e-5
    if diff <= tolerance:
        return {"valid": True, "description": f"Pretax income {pretax} matches expected {expected}"}
    else:
        return {"valid": False, "description": f"Pretax income {pretax} doesn't match operating income - interest expense = {expected}; diff={diff}"}