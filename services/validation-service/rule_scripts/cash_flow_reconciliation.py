def process(net_change_in_cash, cash_from_operations, cash_from_investments, cash_from_financing):
    try:
        vals = [net_change_in_cash, cash_from_operations, cash_from_investments, cash_from_financing]
        if any(v is None for v in vals):
            return {"valid": False, "description": "Missing required fields"}
        nums = [float(v) for v in vals]
        expected = nums[1] + nums[2] + nums[3]
        tolerance = 0.01
        valid = abs(nums[0] - expected) <= tolerance
        desc = f"Net change in cash ({nums[0]}) " + ("matches" if valid else "does not match") + f" sum of components ({expected:.2f})"
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid or non-numeric input values"}