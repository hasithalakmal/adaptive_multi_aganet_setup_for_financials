def process(*args):
    tax_charge = args[0]
    try:
        val = float(tax_charge)
    except (TypeError, ValueError):
        return {"valid": False, "description": f"tax_charge is not a number: {tax_charge!r}"}
    if val < 0:
        return {"valid": False, "description": f"tax_charge is negative: {val}"}
    return {"valid": True, "description": f"tax_charge is non-negative: {val}"}