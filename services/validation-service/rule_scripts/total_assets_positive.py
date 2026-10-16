def process(total_assets_usd_m):    
    valid = isinstance(total_assets_usd_m, (int, float)) and total_assets_usd_m > 0
    return {"valid": valid, "description": f"Total assets {total_assets_usd_m} is {'positive' if valid else 'invalid (must be positive)'}"}