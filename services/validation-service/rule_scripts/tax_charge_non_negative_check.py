def process(*args):
    tax_charge=args[0]
    try:
        value=float(tax_charge)
        valid=value>=0
        desc="tax_charge non-negative" if valid else "tax_charge negative"
    except Exception:
        valid=False
        desc="invalid tax_charge"
    return {"valid":valid,"description":desc}}
