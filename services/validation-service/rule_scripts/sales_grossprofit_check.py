def process(*args):
    sales, grossprofit = args
    try:
        sales_val = float(sales)
        gp_val = float(grossprofit)
    except (TypeError, ValueError):
        return {"valid": False, "description": "sales and grossprofit must be numeric"}
    if sales_val >= gp_val:
        return {"valid": True, "description": "sales are >= grossprofit"}
    else:
        return {"valid": False, "description": "sales are less than grossprofit"}
