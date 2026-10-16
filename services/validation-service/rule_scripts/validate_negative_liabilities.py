def process(finance_costs):
    if finance_costs is None:
        return {"valid": False, "description": "finance_costs is missing"}
    try:
        val = float(finance_costs)
    except (ValueError, TypeError):
        return {"valid": False, "description": "finance_costs is not a valid number"}
    valid = val <= 0
    return {"valid": valid, "description": f"finance_costs should be non-positive, got {val}"}