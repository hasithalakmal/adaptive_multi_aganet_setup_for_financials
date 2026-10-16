def process(*args):
    gp, sales = args[:2]
    try:
        gp_val = float(gp)
        sales_val = float(sales)
    except Exception:
        return {"valid":False,"description":"Non‑numeric input"}
    if gp_val < 0:
        return {"valid":False,"description":"Gross profit negative"}
    if gp_val > sales_val:
        return {"valid":False,"description":"Gross profit exceeds sales"}
    return {"valid":True,"description":"Valid"}