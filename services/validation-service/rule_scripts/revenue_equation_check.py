def process(revenue_usd_m, gross_profit_usd_m, cost_of_goods_usd_m):
    if not all(isinstance(x, (int, float)) for x in [revenue_usd_m, gross_profit_usd_m, cost_of_goods_usd_m]):
        return {"valid": False, "description": "Inputs must be numeric"}
    calculated_revenue = gross_profit_usd_m + cost_of_goods_usd_m
    is_valid = abs(revenue_usd_m - calculated_revenue) < 1e-6
    description = "Revenue check passed" if is_valid else f"Revenue ({revenue_usd_m}) != Gross Profit ({gross_profit_usd_m}) + COGS ({cost_of_goods_usd_m})"
    return {"valid": is_valid, "description": description}