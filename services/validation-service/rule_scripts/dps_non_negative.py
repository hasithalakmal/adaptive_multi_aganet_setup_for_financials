def process(dps):
    """Validate that dps is non-negative."""
    try:
        val = float(dps)
    except (TypeError, ValueError):
        return {"valid": False, "description": f"dps must be numeric, got {dps!r}"}
    valid = val >= 0
    desc = (f"dps value {val} is non-negative" if valid else f"dps value {val} is negative")
    return {"valid": valid, "description": desc}