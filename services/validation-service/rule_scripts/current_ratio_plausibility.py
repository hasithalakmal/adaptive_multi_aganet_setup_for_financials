def process(current_assets_usd_m, total_assets_usd_m):
    valid = (current_assets_usd_m is not None and total_assets_usd_m is not None
             and current_assets_usd_m >= 0 and total_assets_usd_m >= 0
             and current_assets_usd_m <= total_assets_usd_m)
    desc = "Current Assets should be non-negative and not exceed Total Assets."
    return {"valid": valid, "description": desc}