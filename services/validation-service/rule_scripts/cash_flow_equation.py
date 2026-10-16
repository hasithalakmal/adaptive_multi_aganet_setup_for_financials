def process(cash_from_operations, cash_from_investments, cash_from_financing, net_change_in_cash):
    total = cash_from_operations + cash_from_investments + cash_from_financing
    
    try:
        valid = bool(abs(total - net_change_in_cash) <= 1e-9)
    except:
        valid = False
    
    description = f"Sum of {cash_from_operations} + {cash_from_investments} + {cash_from_financing} should equal {net_change_in_cash}"
    
    return {"valid": valid, "description": description}
