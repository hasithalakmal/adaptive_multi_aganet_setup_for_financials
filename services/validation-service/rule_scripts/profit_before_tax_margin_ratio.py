def process(*args):
    if len(args)!=2:
        return {"valid": False, "description": "Expected 2 arguments: profit_before_tax, turnover"}
    profit_before_tax, turnover = args
    try:
        profit_before_tax = float(profit_before_tax)
        turnover = float(turnover)
    except Exception:
        return {"valid": False, "description": "Inputs must be numeric"}
    if turnover == 0:
        return {"valid": False, "description": "Turnover cannot be zero"}
    margin = profit_before_tax / turnover
    if -0.5 <= margin <= 1:
        return {"valid": True, "description": "Margin within realistic bounds"}
    return {"valid": False, "description": f"Margin {margin:.2f} out of bounds (-0.5 to 1)"}