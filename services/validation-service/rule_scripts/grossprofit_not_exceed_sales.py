def process(*args):
    sales, grossprofit = args
    try:
        sales_f = float(sales)
        gp_f = float(grossprofit)
    except Exception:
        return {"valid": False, "description": "invalid numeric inputs"}
    if gp_f <= sales_f:
        return {"valid": True, "description": "grossprofit <= sales"}
    return {"valid": False, "description": "grossprofit exceeds sales"}
