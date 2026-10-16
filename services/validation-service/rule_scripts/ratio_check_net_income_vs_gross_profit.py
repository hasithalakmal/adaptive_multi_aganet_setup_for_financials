def process(*args):
    net_income, gross_profit = args
    try:
        ni = float(net_income)
        gp = float(gross_profit)
    except Exception:
        return {"valid": False, "description": "Invalid numeric values"}
    if ni <= gp:
        return {"valid": True, "description": "Net income does not exceed gross profit"}
    else:
        return {"valid": False, "description": "Net income exceeds gross profit"}
