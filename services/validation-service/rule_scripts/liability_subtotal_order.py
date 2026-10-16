def process(total_non_current_liabilities, total_current_liabilities, total_liabilities):
    def safe_num(v):
        if v is None or (isinstance(v, float) and v != v):
            return 0.0
        try:
            return float(v)
        except (ValueError, TypeError):
            return 0.0
    non_current = safe_num(total_non_current_liabilities)
    current = safe_num(total_current_liabilities)
    total = safe_num(total_liabilities)
    valid = non_current <= total and current <= total
    if valid:
        desc = "Each liability subtotal is within the total."
    else:
        issues = []
        if non_current > total:
            issues.append("non-current exceeds total")
        if current > total:
            issues.append("current exceeds total")
        desc = "Validation failed: " + " and ".join(issues) + "."
    return {"valid": bool(valid), "description": desc}