def process(*args):
    net_income, revenue = args
    try:
        margin = net_income / revenue if revenue else None
    except Exception:
        margin = None
    if margin is None:
        return {"valid": False, "description": "Revenue cannot be zero or non-numeric"}
    if -1 <= margin <= 1:
        return {"valid": True, "description": f"Profit margin {margin:.4f} within acceptable range"}
    return {"valid": False, "description": f"Profit margin {margin:.4f} out of range"}