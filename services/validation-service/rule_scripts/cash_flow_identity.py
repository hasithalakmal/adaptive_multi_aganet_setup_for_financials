def process(cash_from_operations, cash_from_investments, cash_from_financing, net_change_in_cash):
    total = cash_from_operations + cash_from_investments + cash_from_financing
    if abs(total - net_change_in_cash) < 1e-6:
        return {"valid": True, "description": "Cash flow identity holds: sum of components equals net change"}
    else:
        return {"valid": False, "description": f"Cash flow identity failed: {total} (components) != {net_change_in_cash} (net_change_in_cash)"}