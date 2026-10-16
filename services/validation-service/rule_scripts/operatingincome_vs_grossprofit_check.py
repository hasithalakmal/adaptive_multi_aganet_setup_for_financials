def process(*args):
    try:
        op, gp = args
        op_val = float(op)
        gp_val = float(gp)
        valid = op_val <= gp_val
        desc = "operatingincome <= grossprofit" if valid else "operatingincome exceeds grossprofit"
    except Exception:
        valid = False
        desc = "invalid numeric inputs"
    return {"valid": valid, "description": desc}
