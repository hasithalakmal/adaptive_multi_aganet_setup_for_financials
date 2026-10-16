def process(total_non_current_liabilities, total_current_liabilities):
    try:
        sum_val = float(total_non_current_liabilities)+float(total_current_liabilities)
        return {"valid": True, "description": f"Sum {sum_val} calculated from inputs"}
    except Exception as e:
        return {"valid": False, "description": str(e)}