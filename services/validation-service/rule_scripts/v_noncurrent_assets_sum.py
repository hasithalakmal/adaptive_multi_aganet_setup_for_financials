def process(*args):
    fa, intangible, rou, inv_prop, investments, other, total = args
    values = [fa, intangible, rou, inv_prop, investments, other]

    def _val(v):
        if v is None:
            return 0
        try:
            return float(v)
        except (ValueError, TypeError):
            return None

    nums = [_val(v) for v in values]
    if any(n is None for n in nums):
        return {"valid": False, "description": "One or more component fields are not valid numbers"}
    component_sum = sum(nums)
    total_val = _val(total)
    if total_val is None:
        return {"valid": False, "description": "total_non_current_assets is not a valid number"}
    tolerance = 1.0
    diff = abs(component_sum - total_val)
    if diff <= tolerance:
        return {"valid": True, "description": f"Sum of components ({component_sum:.4f}) matches total_non_current_assets ({total_val:.4f})"}
    else:
        return {"valid": False, "description": f"Mismatch: sum of components is {component_sum:.4f} but total_non_current_assets is {total_val:.4f} (diff={diff:.4f})"}