def process(*args):
    fixed, intangible, right_of_use, inv_prop, ass_invest, other, total = args
    components = [fixed, intangible, right_of_use, inv_prop, ass_invest, other]
    try:
        total = float(total)
        component_sum = sum(float(c) for c in components)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric input detected"}
    if abs(component_sum - total) > 0.01:
        return {"valid": False, "description": f"Sum of components ({component_sum:.2f}) does not match total non-current assets ({total:.2f})"}
    return {"valid": True, "description": "Sum of components matches total non-current assets"}