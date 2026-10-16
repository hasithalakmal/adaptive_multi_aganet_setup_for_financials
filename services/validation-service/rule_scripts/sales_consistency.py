def process(sales, marketcap, ps_ratio):
    try:
        if ps_ratio and abs(ps_ratio) > 1e-12:
            implied = marketcap / ps_ratio
            consistent = abs(sales - implied) <= abs(implied) * 0.1 + 0.01
            desc = f"Sales {sales} consistent with Market Cap {marketcap} and PS Ratio {ps_ratio} (implied {implied:.2f})" if consistent else f"Sales {sales} inconsistent with Market Cap {marketcap} and PS Ratio {ps_ratio} (implied {implied:.2f})"
            return {"valid": bool(consistent), "description": desc}
        return {"valid": False, "description": "PS Ratio is zero or missing"}
    except Exception as e:
        return {"valid": False, "description": f"Validation error: {e}"}