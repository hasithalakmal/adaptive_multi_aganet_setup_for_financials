def process(*args):
    inventories, trade_receivables, other_current_assets, cash_and_cash_equivalents, total_current_assets = args
    if any(x is None for x in args):
        return {"valid": False, "description": "One or more input values are None."}
    calc_sum = inventories + trade_receivables + other_current_assets + cash_and_cash_equivalents
    tolerance = max(1e-4, abs(total_current_assets) * 1e-4)
    is_valid = abs(calc_sum - total_current_assets) <= tolerance
    desc = f"Calculated sum ({calc_sum:.4f}) matches total ({total_current_assets:.4f}) within tolerance " if is_valid else f"Calculated sum ({calc_sum:.4f}) differs from total ({total_current_assets:.4f}) by more than tolerance."
    return {"valid": is_valid, "description": desc}