def process(inventories, tradeReceivables, otherCurrentAssets, cashAndCashEquivalents, totalCurrentAssets):
    total = inventories + tradeReceivables + otherCurrentAssets + cashAndCashEquivalents
    valid = abs(total - totalCurrentAssets) < 0.01
    desc = f"Computed {total} vs reported {totalCurrentAssets}"
    return {"valid": valid, "description": desc}