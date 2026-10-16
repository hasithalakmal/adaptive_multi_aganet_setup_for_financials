def process(*args):
    inv, receiv, other, cash = args
    try:
        total = sum(float(x) for x in (inv, receiv, other, cash))
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    return {"valid":True,"description":f"Computed total_current_assets={total}"}