def process(*args):
    sales, grossprofit = args
    if sales is None or grossprofit is None:
        return {"valid": False, "description": "Missing values"}
    try:
        sales_val=float(sales)
        gp_val=float(grossprofit)
    except Exception:
        return {"valid": False, "description": "Non-numeric values"}
    if sales_val>=gp_val:
        return {"valid": True, "description": "Validation passed"}
    return {"valid": False, "description": "Sales less than gross profit"}
