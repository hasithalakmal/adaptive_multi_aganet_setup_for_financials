def process(cash_from_operations, cash_from_investments, cash_from_financing, net_change_in_cash):
    try:
        o = float(cash_from_operations)
        i = float(cash_from_investments)
        f = float(cash_from_financing)
        n = float(net_change_in_cash)
        total = o + i + f
        if abs(total - n) < 0.01:
            return {"valid": True, "description": "Cash flows sum to net change in cash."}
        else:
            return {"valid": False, "description": f"Cash flows sum to {total}, but net change is {n}."}
    except (TypeError, ValueError) as e:
        return {"valid": False, "description": f"Invalid numeric input: {e}"}