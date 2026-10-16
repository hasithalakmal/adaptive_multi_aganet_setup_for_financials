def process(*args):
    try:
        non_current, current = args[:2]
        total = non_current + current
        return {"valid": True, "description": f"Computed total_liabilities={total}"}
    except Exception as e:
        return {"valid": False, "description": str(e)}