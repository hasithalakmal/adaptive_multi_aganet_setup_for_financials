def process(*args):
    # Expect args: total_assets, intangible_assets, tangible_assets, current_assets, cash_and_equivalents
    if len(args) != 5:
        return {"valid": False, "description": "Expected 5 arguments"}
    total, intangible, tangible, current, cash = args
    try:
        total_f = float(total)
        sum_f = float(intangible) + float(tangible) + float(current) + float(cash)
    except Exception:
        return {"valid": False, "description": "All inputs must be numeric"}
    if abs(total_f - sum_f) < 1e-6:
        return {"valid": True, "description": "Total matches breakdown"}
    return {"valid": False, "description": f"Total {total_f} != sum {sum_f}"}