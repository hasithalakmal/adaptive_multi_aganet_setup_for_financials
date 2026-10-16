def process(*args):
    lt, dt, on = args
    try:
        total = float(lt) + float(dt) + float(on)
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    return {"valid": True, "description": f"Calculated total_non_current_liabilities = {total}"}