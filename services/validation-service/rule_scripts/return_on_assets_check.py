def process(*args):
    net_income, total_assets = args
    try:
        net = float(net_income)
        assets = float(total_assets)
    except Exception:
        return {"valid":False,"description":"Inputs must be numeric"}
    if assets==0:
        return {"valid":False,"description":"Total assets cannot be zero"}
    ratio = net/ assets
    if -0.5 <= ratio <= 0.5:
        return {"valid":True,"description":"Net income is within reasonable range of assets"}
    return {"valid":False,"description":f"Net income ratio {ratio:.2%} is outside acceptable bounds (-50% to 50%)"}