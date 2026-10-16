def process(total_non_current_assets, total_current_assets, total_assets):
    try:
        non_current = float(total_non_current_assets)
        current = float(total_current_assets)
        total = float(total_assets)
        expected = non_current + current
        valid = abs(total - expected) < 0.01
        desc = f"total_assets ({total:.2f}) {'matches' if valid else 'does not match'} sum of non-current ({non_current:.2f}) + current ({current:.2f}) = {expected:.2f}"
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input: could not parse as numbers"}