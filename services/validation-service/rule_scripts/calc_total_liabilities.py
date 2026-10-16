def process(total_non_current_liabilities, total_current_liabilities, total_liabilities):
    try:
        calc_sum = float(total_non_current_liabilities) + float(total_current_liabilities)
        reported = float(total_liabilities)
        valid = abs(calc_sum - reported) < 0.01
        if valid:
            desc = "Pass: total_liabilities matches sum of current and non-current liabilities."
        else:
            desc = f"Fail: expected {calc_sum:.2f}, got {reported:.2f} for total_liabilities."
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError) as e:
        return {"valid": False, "description": f"Error: invalid input values ({e})."}