def process(current_assets_usd_m, total_assets_usd_m, current_liabilities_usd_m, total_liabilities_usd_m):
    checks = [(current_assets_usd_m, total_assets_usd_m, 'Current Assets <= Total Assets'),
              (current_liabilities_usd_m, total_liabilities_usd_m, 'Current Liabilities <= Total Liabilities')]
    for a, b, desc in checks:
        if a > b:
            return {"valid": False, "description": f"{desc} violated: {a} > {b}"}
    return {"valid": True, "description": "Current items are within total limits"}