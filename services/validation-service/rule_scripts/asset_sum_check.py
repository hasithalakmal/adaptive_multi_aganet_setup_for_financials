def process(*args):
    total, intangible, tangible, current = args
    expected = intangible + tangible + current
    if total == expected:
        return {"valid": True, "description": "asset_sum_check passed"}
    return {"valid": False, "description": f"asset_sum_check failed: total_assets {total} != sum {expected}"}
