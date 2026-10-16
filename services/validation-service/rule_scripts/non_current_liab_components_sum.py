def process(*args):
    ltb, dtl, other = args
    parts = [x for x in [ltb, dtl, other] if x is not None]
    if not parts:
        return {"valid": False, "description": "One or more components are missing"}
    total = sum(parts)
    return {
        "valid": True,
        "description": f"Total non-current liabilities: {total}",
        "outputs": {"total_non_current_liabilities": total}
    }