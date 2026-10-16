def process(*args):
    lt, st, eq = args
    if any(v is None for v in (lt, st, eq)):
        return {"valid": False, "description": "Missing value(s)."}
    try:
        lt=float(lt); st=float(st); eq=float(eq)
    except ValueError:
        return {"valid": False, "description": "Non-numeric input."}
    if eq==0:
        return {"valid": False, "description": "Equity is zero."}
    ratio=(lt+st)/eq
    if ratio>5:
        return {"valid": False, "description": f"Debt-to-equity ratio {ratio:.2f} exceeds 5x."}
    return {"valid": True, "description": f"Debt-to-equity ratio {ratio:.2f} within acceptable limits."}
