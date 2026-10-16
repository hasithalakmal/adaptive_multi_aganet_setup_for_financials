def process(revenue_usd_m, cost_of_goods_usd_m, gross_profit_usd_m):
    valid = False
    description = "Gross Profit must equal Revenue - COGS."
    if revenue_usd_m is None or cost_of_goods_usd_m is None or gross_profit_usd_m is None:
        description = "Missing input values."
    else:
        expected = revenue_usd_m - cost_of_goods_usd_m
        valid = abs(expected - gross_profit_usd_m) < 0.001
        if not valid:
            description = f"Mismatch: Expected {expected:.2f}, got {gross_profit_usd_m:.2f}."
    return {"valid": valid, "description": description}