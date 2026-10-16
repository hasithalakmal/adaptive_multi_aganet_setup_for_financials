def process(inventories, trade_receivables, other_current_assets, cash_and_cash_equivalents, total_current_assets):
    expected = sum([inventories, trade_receivables, other_current_assets, cash_and_cash_equivalents])
    valid = abs(expected - total_current_assets) < 0.01
    return {"valid": valid, "description": f"Total current assets ({total_current_assets}) should equal sum of components ({expected})"}