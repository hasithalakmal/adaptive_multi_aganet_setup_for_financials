def process(net_change_in_cash, cash_from_operations, cash_from_investments, cash_from_financing):
    try:
        if None in (net_change_in_cash, cash_from_operations, cash_from_investments, cash_from_financing):
            return {"valid": False, "description": "One or more input fields are None"}
        computed = cash_from_operations + cash_from_investments + cash_from_financing
        scale = max(abs(net_change_in_cash), abs(computed), 1)
        is_valid = abs(net_change_in_cash - computed) <= 0.01 * scale
        return {"valid": is_valid, "description": f"Net change {net_change_in_cash} vs computed {computed}"}
    except (TypeError, ValueError) as e:
        return {"valid": False, "description": f"Validation error: {str(e)}"}