def process(*args):
    # expects: fixed_assets, intangible_assets, right_of_use_assets, investment_properties, investments_in_associates, other_non_current_assets, total_non_current_assets
    if len(args) != 7:
        return {"valid": False, "description": "Expected 7 arguments"}
    fixed, intangible, rou, invest_prop, assoc, other, total = args
    try:
        s = sum(float(x) for x in (fixed, intangible, rou, invest_prop, assoc, other))
        total_f = float(total)
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    if abs(s - total_f) < 1e-6:
        return {"valid": True, "description": "Sum matches total"}
    return {"valid": False, "description": f"Sum {s} != total {total_f}"}
