def process(*args):
    try:
        gross, turnover = args
        if turnover == 0:
            return {"valid": False, "description": "Turnover cannot be zero"}
        ratio = gross / turnover
        if 0 <= ratio <= 1:
            return {"valid": True, "description": "Gross margin ratio within bounds"}
        return {"valid": False, "description": f"Ratio {ratio:.4f} out of range [0,1]"}
    except Exception as e:
        return {"valid": False, "description": f"Error: {e}"}