def process(*args):
    profit_after_tax, profit_before_tax, tax_charge = args
    try:
        pa = float(profit_after_tax)
        pb = float(profit_before_tax)
        tc = float(tax_charge)
    except Exception:
        return {"valid": False, "description": "Non-numeric values"}
    if abs(pa - (pb - tc)) < 1e-6:
        return {"valid": True, "description": "Consistent"}
    return {"valid": False, "description": "Inconsistent: expected %.2f" % (pb - tc)}