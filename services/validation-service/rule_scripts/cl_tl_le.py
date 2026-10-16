def process(current_liabilities_usd_m, total_liabilities_usd_m):
    valid = current_liabilities_usd_m is not None and total_liabilities_usd_m is not None and current_liabilities_usd_m <= total_liabilities_usd_m
    return {"valid": valid, "description": "Current Liabilities ({}). Total Liabilities ({}).".format(current_liabilities_usd_m, total_liabilities_usd_m)}