def process(net_change_in_cash, cash_from_operations, cash_from_investments, cash_from_financing):
    tolerance = 0.01
    total = (cash_from_operations or 0) + (cash_from_investments or 0) + (cash_from_financing or 0)
    valid = net_change_in_cash is not None and abs(net_change_in_cash - total) <= tolerance
    description = "Net change in cash equals sum of components" if valid else "Net change in cash does not match sum of components"
    return {"valid": valid, "description": description}