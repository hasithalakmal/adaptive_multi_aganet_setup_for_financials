def process(*args):
    total, intan, tang, cur, cash = args
    try:
        sum_assets = float(intan)+float(tang)+float(cur)+float(cash)
        is_valid = abs(float(total)-sum_assets)<1e-6
    except Exception:
        return {"valid": False, "description": "Invalid numeric input"}
    return {"valid": is_valid, "description": "Matches sum" if is_valid else "Does not match sum"}
