def process(*args):
    try:
        profit, turnover = args[:2]
        if turnover == 0:
            return {"valid": False, "description": "Turnover is zero, cannot compute margin"}
        margin = profit / turnover
        if 0 <= margin <= 1:
            return {"valid": True, "description": "Margin within 0%‑100%"}
        return {"valid": False, "description": f"Margin {margin:.2%} out of range"}
    except Exception as e:
        return {"valid": False, "description": str(e)}