def process(current_assets_usd_m, cash_usd_m):
    try:
        ca = float(current_assets_usd_m) if current_assets_usd_m is not None else 0.0
        cash = float(cash_usd_m) if cash_usd_m is not None else 0.0
    except (ValueError, TypeError):
        return {"valid": False, "description": "Input values are not numeric"}
    valid = ca >= cash
    desc = f"Current Assets (${ca}M) {'>= ' if valid else '< '} Cash (${cash}M)"
    return {"valid": valid, "description": desc}