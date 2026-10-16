def process(total_liabilities_usd_m, current_liabilities_usd_m):
    valid = total_liabilities_usd_m is not None and current_liabilities_usd_m is not None and total_liabilities_usd_m >= current_liabilities_usd_m
    description = "Total liabilities >= current liabilities" if valid else "Total liabilities must be >= current liabilities"
    return {"valid": valid, "description": description}
