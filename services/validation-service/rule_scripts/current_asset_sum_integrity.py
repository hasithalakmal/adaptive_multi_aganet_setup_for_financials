def process(inventories, trade_receivables, other_current_assets, cash_and_cash_equivalents, total_current_assets):
    components = [inventories, trade_receivables, other_current_assets, cash_and_cash_equivalents]
    if all(isinstance(c, (int, float)) and c is not None for c in components) and total_current_assets is not None:
        expected = sum(components)
        valid = abs(expected - total_current_assets) < 1e-6
        return {"valid": valid, "description": f"Sum of components ({expected}) matches total ({total_current_assets})" if valid else f"Mismatch: sum of components is {expected}, but total is {total_current_assets}"}
    else:
        return {"valid": False, "description": "One or more fields are null or not numeric"}