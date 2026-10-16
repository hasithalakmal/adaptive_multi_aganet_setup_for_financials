import math

def process(current_assets_usd_m, total_assets_usd_m):
    valid = True
    if isinstance(current_assets_usd_m, (int, float)) and isinstance(total_assets_usd_m, (int, float)):
        valid = abs(current_assets_usd_m) <= abs(total_assets_usd_m)
        if math.isnan(current_assets_usd_m) or math.isnan(total_assets_usd_m):
            valid = False
    desc = f"Current Assets {current_assets_usd_m} should not exceed Total Assets {total_assets_usd_m}"
    return {"valid": valid, "description": desc}